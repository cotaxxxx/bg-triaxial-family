"""Independent coefficient arithmetic. No imports of issuer or its polynomials."""

from plan import F, require, dims, shape, tables
from math import comb, prod
from functools import lru_cache
from itertools import product
from decimal import Decimal
import json

D = 2**128


# Machin identity with alternating rational remainders.
def atan_pair(k, n):
    v = sum(F((-1) ** j, k ** (2 * j + 1) * (2 * j + 1)) for j in range(n))
    return sorted((v, v + F((-1) ** n, k ** (2 * n + 1) * (2 * n + 1))))


a, b = atan_pair(5, 62)
c, d = atan_pair(239, 20)
P0, P1 = 16 * a - 4 * d, 16 * b - 4 * c


@lru_cache(None)
def cosine(n, m):
    # cos(pi*m/(2n)). Integer directed Taylor bounds, independent of MPFR.
    if m == 0:
        return F(1), F(1)
    if m == n:
        return F(0), F(0)
    if 3 * m == 2 * n:
        return F(1, 2), F(1, 2)
    require(0 < m < n, "angle")
    B = 1 << 230
    u = P0 * m * B // (2 * n)
    v = -((-P1 * m * B) // (2 * n))
    l = h = low = high = B
    for j in range(1, 41):
        den = (2 * j) * (2 * j - 1) * B * B
        l = l * u * u // den
        h = -((-h * v * v) // den)
        if j % 2:
            low -= h
            high -= l
        else:
            low += l
            high += h
    # Even partial sum bounds from above, previous odd one from below.
    return F(low - h, B), F(high, B)


def exact_grid(n, m):
    m %= 4 * n
    if m > 2 * n:
        m = 4 * n - m
    if m > n:
        l, h = cosine(n, 2 * n - m)
        return -h, -l
    return cosine(n, m)


def bracket(a):
    return (a * D // 1, -((-a * D) // 1))


@lru_cache(None)
def projection(n):
    # Columns at ascending nodes from T_m(-cos(theta))=(-1)^m cos(m theta).
    matrix = []
    for j in range(n):
        col = []
        for m in range(n):
            lo, hi = exact_grid(n, (2 * j + 1) * m)
            require(bracket(lo) == bracket(hi), "cosine cell indeterminate")
            l, h = bracket(lo)
            if m % 2:
                l, h = -h, -l
            fac = 2 if m else 1
            col.append((fac * l, fac * h))
        matrix.append(col)
    return matrix


def T(m, z):
    # Closed formula, independent of issuer recurrence.
    if m == 0:
        return F(1)
    return sum(
        F(m * (-1) ** h * comb(m - h, h), 2 * (m - h)) * (2 * z) ** (m - 2 * h)
        for h in range(m // 2 + 1)
    )


def power(j):
    # z^j to Chebyshev coefficients by binomial expansion of cos(theta)^j.
    for h in range(j // 2 + 1):
        k = j - 2 * h
        yield k, F((2 if k else 1) * comb(j, h), 2**j)


@lru_cache(None)
def affine(n, sign):
    # Images of the original T_j under the two shape maps, or the U operator.
    columns = []
    for j in range(n):
        out = [F(0)] * n
        for h in range(j // 2 + 1):
            k = j - 2 * h
            coef = F(j * (-1) ** h * comb(j - h, h), 2 * (j - h)) if j else F(1)
            if not sign:
                coef *= F(1, 2) * (F(1, k + 1) - F(1, k + 3)) / 2
            for r in range(k + 1):
                v = coef * comb(k, r) * (sign or 1) ** (k - r)
                for m, w in power(r):
                    out[m] += v * w
        # Verify independent columns at n distinct rational points.
        if sign:
            for a in range(n):
                z = F(2 * a, n - 1) - 1
                require(
                    sum(u * T(m, z) for m, u in enumerate(out) if u)
                    == T(j, (z + sign) / 2),
                    "affine identity",
                )
        columns.append(list(map(bracket, out)))
    return columns


def transform(src, sz, axis, columns, divisor=1):
    # Scatter each source mode into a strided array. All four endpoint products.
    stride = prod(sz[axis + 1 :])
    size = len(src)
    low = [0] * size
    high = [0] * size
    den = D * divisor
    for pos, (a, b) in enumerate(src):
        if a == b == 0:
            continue
        j = pos // stride % sz[axis]
        base = pos - j * stride
        for h, (c, d) in enumerate(columns[j]):
            if c == d == 0:
                continue
            terms = a * c, a * d, b * c, b * d
            low[base + h * stride] += min(terms)
            high[base + h * stride] += max(terms)
    return [(l // den, -((-h) // den)) for l, h in zip(low, high)]


def interval(v):
    l, h = map(F, v)
    require(l <= h, "reversed")
    return l, h


def check_node(x, row, expected):
    require(
        row["index"] == list(expected) and row["complete"] is True and row["q"] == 16,
        "ticket",
    )
    b = shape(x)
    for dim, (n, j, name) in enumerate(zip(dims(x), expected, ["s", "t", "radius"])):
        lo, hi = interval(row[name])
        start, stop = b[2 * dim : 2 * dim + 2]
        if dim == 2:
            j += n // 2
            start = -stop
            require(lo > 0, "expanded radius")
        cl, ch = exact_grid(n, 2 * j + 1)
        require(
            lo
            <= (start + stop - (stop - start) * ch) / 2
            <= (start + stop - (stop - start) * cl) / 2
            <= hi
            and hi - lo <= F(1, 2**119),
            "node coordinate",
        )
    require(
        0 <= row["fallback_panels"] <= row["panels"]
        and row["panels"] > 0
        and row["nodes"] == 256 * (row["panels"] - row["fallback_panels"]),
        "panel totals",
    )
    v, w = interval(row["value"])
    parts = {k: F(a) for k, a in row["half"].items()}
    require(
        set(parts) == {"angle", "node_round", "fallback", "assembly_round"}
        and sum(parts.values()) == F(row["delta"]) == (w - v) / 2
        and min(parts["angle"], parts["node_round"], parts["fallback"]) >= 0
        and abs(parts["assembly_round"]) <= max(abs(v), abs(w), 1) * F(1, 2**112)
        and (row["fallback_panels"] > 0 or parts["fallback"] == 0),
        "width balance",
    )
    require(row["cpu"] >= 0, "time")
    return bracket((w + v) / 2)


def order(x):
    a, b, c = dims(x)
    for r, s, t in product(range(c // 2), range(a), range(b)):
        yield s, t, r


def reconstruct(x, rows):
    ns, nt, nr = sz = dims(x)
    raw = [None] * prod(sz)
    delta = F(0)
    for idx, row in zip(order(x), rows, strict=True):
        v = check_node(x, row, idx)
        s, t, r = idx
        for j in (nr // 2 - 1 - r, nr // 2 + r):
            raw[(s * nt + t) * nr + j] = v
        delta = max(delta, F(row["delta"]))
    for i, n in enumerate(sz):
        raw = transform(raw, sz, i, projection(n), n)
    for j in range(1, len(raw), 2):
        require(raw[j][0] <= 0 <= raw[j][1], "odd coefficient")
        raw[j] = (0, 0)
    eps = F(0)
    for index, (rho, n) in enumerate(tables(x)):
        eps += (F(7, 2) ** [1, 2, 0][index]) * 2**30 / (F(rho) ** n * (1 - 1 / F(rho)))
    return raw, transform(raw, sz, 2, affine(nr, 0)), eps + F(343, 8) * delta, delta


def bound(p, eps, old=None):
    r = sum(max(-a, b) for a, b in p[1:])
    a, b = p[0]
    v, w = F(a - r, D) - eps / 6, F(b + r, D) + eps / 6
    if old:
        v, w = max(v, old[0]), min(w, old[1])
    require(v <= w, "empty")
    return (v, w), F(r, D)


def read_ledger(file, x, identity):
    with open(file) as fp:
        it = map(json.loads, fp)
        sz = dims(x)

        def domain(b):
            return list(map(str, b))

        begin = next(it)
        require(
            begin
            == dict(
                type="begin",
                shape=list(x),
                identity=identity,
                box=domain(shape(x)),
                dims=list(sz),
                scale=D,
                grade="DIAGNOSTIC_ONLY",
            ),
            "header",
        )
        rows = []
        expected = order(x)
        flags = []
        stack = [("", shape(x), None, None)]
        counts = dict(SPLIT=0, COVERED=0, UNRESOLVED=0, COUNTEREXAMPLE_CANDIDATE=0)
        state = "integrals"
        for r in it:
            typ = r["type"]
            if typ == "end":
                break
            require(not flags, "continued after fourth candidate")
            if typ == "node":
                require(state == "integrals" and r["shape"] == list(x), "node phase")
                idx = next(expected)
                check_node(x, r["row"], idx)
                rows.append(r["row"])
                if F(rows[-1]["value"][0]) >= 0:
                    flags.append(list(idx))
            elif typ == "coefficients":
                require(
                    state == "integrals"
                    and r["shape"] == list(x)
                    and next(expected, None) is None,
                    "node inventory",
                )
                poly, U, eps, delta = reconstruct(x, rows)
                require(
                    poly == list(map(tuple, r["values"]))
                    and len(r["values"]) == prod(sz),
                    "interpolation coefficients",
                )
                require(eps == F(r["epsilon"]) and delta == F(r["delta"]), "error term")
                for term, (rho, n), power_ in zip(
                    r["errors"], tables(x), (1, 2, 0), strict=True
                ):
                    require(
                        F(term)
                        == F(7, 2) ** power_ * 2**30 / (F(rho) ** n * (1 - 1 / F(rho))),
                        "ellipse error",
                    )
                state = "U"
            elif typ == "U":
                require(
                    state == "U"
                    and r["shape"] == list(x)
                    and U == list(map(tuple, r["values"])),
                    "U conversion",
                )
                state = "tree"
            else:
                require(
                    typ == "box"
                    and state == "tree"
                    and stack
                    and not counts["COUNTEREXAMPLE_CANDIDATE"],
                    "unexpected box",
                )
                path, box, old, previous = stack.pop()
                require(
                    r["path"] == path
                    and r["box"] == domain(box)
                    and r["source"] == (path[:-1] if path else "U"),
                    "coverage/source",
                )
                if path:
                    axis = (len(path) - 1) % 2
                    vals = transform(
                        old, sz, axis, affine(sz[axis], 2 * int(path[-1]) - 1)
                    )
                    require(vals == list(map(tuple, r["values"])), "child transfer")
                else:
                    vals = U
                    require(r["values"] is None, "root")
                u, tail = bound(vals, eps, previous)
                require(
                    u == interval(r["U"]) and tail == F(r["tail"]), "upper/lower bound"
                )
                status = (
                    "COVERED"
                    if u[1] < 0
                    else (
                        "COUNTEREXAMPLE_CANDIDATE"
                        if u[0] >= 0
                        else "SPLIT" if len(path) < 11 else "UNRESOLVED"
                    )
                )
                require(status == r["status"], "leaf inequality")
                counts[status] += 1
                if status == "SPLIT":
                    i = (
                        0
                        if (box[1] - box[0]) * F(20, 11) >= (box[3] - box[2]) * F(8, 5)
                        else 2
                    )
                    m = (box[i] + box[i + 1]) / 2
                    stack.append((path + "1", box[:i] + (m,) + box[i + 1 :], vals, u))
                    stack.append(
                        (path + "0", box[: i + 1] + (m,) + box[i + 2 :], vals, u)
                    )
        require(
            r["type"] == "end" and next(it, None) is None, "missing end or extra record"
        )
        require(
            r["shape"] == list(x)
            and r["counts"] == counts
            and sum(counts.values()) <= 4095,
            "tree summary",
        )
        require(r["frontier"] == [z[0] for z in reversed(stack)], "unvisited frontier")
        require(
            r["nodes"] == len(rows)
            and r["fourth_candidates"] == flags
            and r["fallback_panels"] == sum(v["fallback_panels"] for v in rows)
            and F(r["delta_max"]) == max((F(v["delta"]) for v in rows), default=F(0)),
            "receipt summary",
        )
        if flags or counts["COUNTEREXAMPLE_CANDIDATE"]:
            require(r["state"] == "COUNTEREXAMPLE_CANDIDATE", "counterexample")
        elif r["state"] == "BUDGET":
            require(not r["parents"], "budget credit")
        else:
            require(
                not stack
                and state == "tree"
                and r["state"] == ("UNRESOLVED" if counts["UNRESOLVED"] else "COVERED"),
                "unfinished shape",
            )
        require(
            r["parents"]
            == ([[*x, k] for k in range(4)] if r["state"] == "COVERED" else []),
            "parent credit",
        )
        return r
