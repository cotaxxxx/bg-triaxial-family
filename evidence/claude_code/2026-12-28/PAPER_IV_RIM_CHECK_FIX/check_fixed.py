"""Independent checker of a finished run, corrected copy of check.py of the frozen bundle 7bfc506.
python3 -B check_fixed.py BUNDLE_DIR --full OUT   or   BUNDLE_DIR --zip DIR

BUNDLE_DIR is the frozen folder; gate, register and config are read from there and its FROZEN pin is still checked.
Only one test differs from the frozen file: a recorded lower bound of Re g may be equal to -1/2 (README, section 2).

It imports neither primary, compare, poly nor tickets.  It rebuilds the point product, the cell coverings, all remainders and
sums, the transform in the reverse order, and the sign of every leaf by re-expansion on the leaf (another method than the run).
It does not re-derive the certified bounds M: that is what the two separate routes, and replay.py, are for."""

import sys

sys.dont_write_bytecode = True
if __name__ == "__main__":
    sys.path.insert(0, sys.argv.pop(1))  # the frozen bundle
import argparse, hashlib, json, tempfile, zlib
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from flint import arb, arb_mat, fmpq, ctx
import gate, register
from config import BOXES, DEPTH, EPS, LINE, MAX_LEAVES, OFF, ORDER, PI2, QUAD, RADIUS, SIZE, UNIT, need

PISQ = F(986960440109, 10**11)  # pi^2 = 9.869604401089...
BITS = 256


def ticket(root, bundle, *key):
    raw = (root / "tickets" / ("_".join(map(str, key)) + ".bin")).read_bytes()
    head, body = raw.split(b"\n", 1)
    body = zlib.decompress(body)
    need(json.loads(head) == [bundle, list(key), hashlib.sha256(body).hexdigest()], "ticket header " + str(key))
    return json.loads(body)


# ------------------------------------------------------------------ one point
def covering(cells, n):
    """Names in depth-first order, lower child first: each split is followed by its two complete subtrees."""
    it, sizes = iter(cells), {}
    for root in range(n * n):
        want = ["%02d" % root]
        while want:
            name = want.pop()
            c = next(it, None)
            need(c is not None and c[0] == name, "covering at " + name)
            if len(c) == 2:
                need(isinstance(c[1], str), "split record")
                want += [name + "1", name + "0"]
            else:
                sizes[len(name) - 2] = sizes.get(len(name) - 2, 0) + 1
    need(next(it, None) is None and sum(F(v, 2**k) for k, v in sizes.items()) == n * n, "covering")
    need(sum(sizes.values()) <= MAX_LEAVES, "leaf limit")


SHIFT = 400


def scaled(d):
    """m 2^e as an integer over 2^SHIFT."""
    need(d[1] >= -SHIFT and all(type(v) is int for v in d), "dyadic")
    return d[0] << (d[1] + SHIFT)


def least_order(total):
    """Least m in ORDER with 4 PI2 total <= QUAD 4^m, where total is over 2^SHIFT; exact integers."""
    left, right = 4 * PI2.numerator * total * QUAD.denominator, (PI2.denominator * QUAD.numerator) << SHIFT
    return next((m for m in ORDER if left <= right << (2 * m)), None)


def point(r, p, n):
    need(r["point"] == list(p), "point " + str(p))
    if "open" in r:
        need(set(r) == {"point", "open"}, "open record")
        return None
    covering(r["cells"], n)
    lo = hi = 0
    rest = {}  # sum of M_psi + M_phi by (m, depth)
    low = -(1 << (SHIFT - 1))
    for c in r["cells"]:
        if len(c) == 2:
            continue
        name, m, M, cert, a, width = c
        need(len(M) == len(cert) == 2 and width >= 0, "leaf " + name)
        M = [scaled(v) for v in M]
        need(min(M) >= 0 and least_order(sum(M)) == m, "bound and order " + name)
        for A, B, g in cert:
            need(A[0] > 0 and B[0] > 0 and scaled(g) >= low, "certificate " + name)
        key = m, len(name) - 2
        rest[key] = rest.get(key, 0) + sum(M)
        lo, hi = lo + a, hi + a + width
    rest = sum(4 * PISQ * F(v, (n * n * 4**m) << (depth + SHIFT)) for (m, depth), v in rest.items())
    need(rest * UNIT <= r["err"] <= QUAD * UNIT, "remainder")
    need((r["lo"], r["hi"]) == (lo - r["err"], hi + r["err"]), "sum")
    need(max(r["hi"] - r["mid"], r["mid"] - r["lo"]) <= RADIUS * UNIT and r["lo"] <= r["hi"], "radius")
    need(r["prec"] in (128, 256), "precision")
    return r


# ------------------------------------------------------------------ polynomial
def ball(x):
    x = F(x)
    return arb(fmpq(x.numerator, x.denominator))


def flat(M):
    return [v for r in M.tolist() for v in r]


def grid(v, rows):
    n = len(v) // rows
    return arb_mat([v[n * i : n * i + n] for i in range(rows)])


def turned(v, n):
    """Apply nothing, move the first axis (length n) to the end."""
    return flat(grid(v, n).transpose())


def analysis(n):
    x = [arb.cos_pi_fmpq(fmpq(2 * i + 1, 2 * n)) for i in range(n)]
    return arb_mat([[v.chebyshev_t(k) * (2 if k else 1) / n for v in x] for k in range(n)])


def transform(mids):
    """Order c, s, t."""
    v = [arb(x) for x in mids]
    for n in SIZE:
        v = turned(flat(analysis(n) * grid(v, n)), n)
    return v


@lru_cache(None)
def restriction(n, lo, hi):
    """Rows j, columns k: T_k(m + h u) = sum_j R[j][k] T_j(u), from T_(k+1) = 2 x T_k - T_(k-1)."""
    m, h = ball((lo + hi) / 2), ball((hi - lo) / 2)
    cols = [[arb(1)] + [arb(0)] * (n - 1), [m, h] + [arb(0)] * (n - 2)]
    for _ in range(2, n):
        a, b = cols[-1], cols[-2]
        u = [arb(0)] * (n + 1)
        for j, v in enumerate(a):
            u[abs(j - 1)] += v / 2
            u[j + 1] += v / 2
        cols.append([2 * m * a[j] + 2 * h * u[j] - b[j] for j in range(n)])
    return arb_mat(cols).transpose()


class Table:
    def __init__(s, t):
        need(t["size"] == list(SIZE) and len(t["coef"]) == SIZE[0] * SIZE[1] * SIZE[2], "table size")
        s.coef, s.loss = [arb(v) for v in t["coef"]], t["loss"]
        s.one = lru_cache(64)(lambda x: turned(flat(restriction(SIZE[0], *x) * grid(s.coef, SIZE[0])), SIZE[0]))
        s.two = lru_cache(64)(lambda x, y: turned(flat(restriction(SIZE[1], *y) * grid(s.one(x), SIZE[1])), SIZE[1]))

    def bounds(s, box):
        """Constant term of the re-expansion minus / plus the absolute sum of the others."""
        x, y, z = box
        v = flat(restriction(SIZE[2], *z) * grid(s.two(x, y), SIZE[2]))
        r = sum(abs(a) for a in v[1:]) + s.loss
        return v[0] - r, v[0] + r

    def value(s, xs):
        v = s.coef
        for n, x in zip(SIZE, xs):
            v = flat(arb_mat([[x.chebyshev_t(k) for k in range(n)]]) * grid(v, n))
        return v[0]


def half(box, d):
    m = (box[d][0] + box[d][1]) / 2
    return [box[:d] + (e,) + box[d + 1 :] for e in ((box[d][0], m), (m, box[d][1]))]


def signed(table, box, test, depth, extra=8):
    """The sign on a leaf, if necessary with a few further halvings of our own."""
    if test(*table.bounds(box)):
        return True
    return extra > 0 and all(signed(table, b, test, depth + 1, extra - 1) for b in half(box, depth % 3))


def leaves(table, rows, cap=BOXES):
    line, eps = ball(LINE) * UNIT, ball(EPS) * UNIT
    it, made, count = iter(rows), 1, {}
    todo = [("", ((F(-1), F(1)),) * 3)]
    volume = F(0)
    while todo:
        name, box = todo.pop()
        row = next(it, None)
        need(row is not None and row[0] == name and row[1] <= row[2], "tree at " + name)
        lo, hi, state = row[1:]
        mid = table.value([ball((a + b) / 2) for a, b in box])
        need(not (mid + table.loss < lo or mid - table.loss > hi), "range at " + name)
        count[state] = count.get(state, 0) + 1
        need((hi < LINE * UNIT) == (state == "PASS"), "pass line at " + name)
        if state == "SPLIT":
            made += 2
            need(len(name) < DEPTH and made <= cap, "tree limits")
            a, b = half(box, len(name) % 3)
            todo += [(name + "1", b), (name + "0", a)]
            continue
        volume += F(1, 2 ** len(name))
        if state == "PASS":
            need(signed(table, box, lambda a, b: b < line, len(name)), "leaf " + name)
        elif state == "ABOVE":
            need(signed(table, box, lambda a, b: a - eps >= 0, len(name)), "leaf " + name)
        else:
            need(state == "OPEN" and (len(name) == DEPTH or made + 2 > cap), "open leaf " + name)
    need(next(it, None) is None and volume == 1, "tree covering")
    return count


def outside(table, rows, off):
    need(len(rows) == len(off) == len(OFF), "outside points")
    for p, row, rec in zip(OFF, rows, off):
        need(row[0] == list(p) and row[3] is True, "outside point " + str(p))
        x = ball(p[3]), -1 - 2 * ball(p[1]).log() / ball(F(16, 5)).log(), -1 + 2 * ball(p[2]).log() / arb(6).log()
        v, e = table.value(x), ball(EPS) * UNIT + table.loss
        for r in rec:
            need(v - e <= r["hi"] and v + e >= r["lo"], "outside value " + str(p))


# ------------------------------------------------------------------ the run
def verify(root):
    ctx.prec = BITS
    need(not any((root / n).exists() for n in ("STOP", "EXHAUSTED")), "failed run")
    seal = json.loads((root / "FINISHED").read_text())
    names = "identity.json environment.json approval.json metrics.jsonl entry.json summary.json inventory.json".split()
    need(set(seal) == set(names) and all(gate.sha(root / n) == h for n, h in seal.items()), "seal")
    who = json.loads((root / "identity.json").read_text())
    gate.freeze(who["frozen"])
    need(who["profile"] == gate.PROFILE and who["limit"] == gate.LIMIT, "profile")
    gate.approved(json.loads((root / "approval.json").read_text()), who["bundle"], who["frozen"])
    inv = json.loads((root / "inventory.json").read_text())
    have = {p.name for p in (root / "tickets").iterdir() if p.suffix == ".bin"}
    need(have == set(inv) and all(gate.sha(root / "tickets" / n) == h for n, h in inv.items()), "inventory")
    a, b, c = SIZE
    names = {"%s_%d_%d.bin" % (r, j, k) for r in ("main", "comp") for j in range(b) for k in range(c)}
    names |= {"%s_%d.bin" % (r, n) for r in ("offm", "offc") for n in range(len(OFF))}
    mids, opened, above, off = [0] * (a * b * c), [], [], []

    def pair(x, y, p):
        x, y = point(x, p, 8), point(y, p, 9)
        if x is None or y is None:
            opened.append(p)
            return None
        need(max(x["lo"], y["lo"]) <= min(x["hi"], y["hi"]), "routes at " + str(p))
        if min(x["lo"], y["lo"]) >= 0:
            above.append(p)
        return x, y

    for j in range(b):
        for k in range(c):
            x, y = (ticket(root, who["bundle"], r, j, k) for r in ("main", "comp"))
            need(len(x) == len(y) == a, "row length")
            for i in range(a):
                got = pair(x[i], y[i], ("node", i, j, k))
                if got:
                    mids[(i * b + j) * c + k] = got[0]["mid"]
    for n, p in enumerate(OFF):
        x, y = (ticket(root, who["bundle"], r, n) for r in ("offm", "offc"))
        need(len(x) == len(y) == 1, "outside record")
        off.append(pair(x[0], y[0], p))
    same = {}
    for p, r in zip(OFF, off):  # at y = 1 the value does not depend on the angle
        if p[1] == "1" and r:
            lo, hi = max(v["lo"] for v in r), min(v["hi"] for v in r)
            u = same.setdefault(p[2], [lo, hi])
            u[0], u[1] = max(u[0], lo), min(u[1], hi)
            need(u[0] <= u[1], "y = 1")
    count = {}
    if not opened:
        names |= {"coef.bin", "tree.bin"}
        t = ticket(root, who["bundle"], "coef")
        table = Table(t)
        gap = sum(abs(u - v).upper() for u, v in zip(transform(mids), table.coef))
        need(gap <= t["loss"] <= a * b * c, "coefficients")
        r = ticket(root, who["bundle"], "tree")
        count = leaves(table, r["tree"])
        outside(table, r["off"], off)
    need(names == set(inv), "ticket product")
    status = "ABOVE" if above or count.get("ABOVE") else "UNDECIDED" if opened or count.get("OPEN") else "PASS"
    s = json.loads((root / "summary.json").read_text())
    need(s["status"] == status and s["points"] == a * b * c + len(OFF) and s.get("leaves", {}) == count, "summary")
    print("CHECK", status, "points", s["points"], "open", len(opened), "tree", count)
    return 0 if status == "PASS" else 2


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--full", type=Path)
    g.add_argument("--zip", type=Path)
    a = ap.parse_args()
    if a.full:
        return verify(a.full.resolve())
    with tempfile.TemporaryDirectory() as d:
        register.unpack(a.zip.resolve(), Path(d))
        return verify(Path(d))


if __name__ == "__main__":
    sys.exit(main())
