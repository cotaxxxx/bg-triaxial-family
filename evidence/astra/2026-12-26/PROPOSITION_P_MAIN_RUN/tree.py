from poly import *

EDGE = F(127, 128)


def extrema(c, b, a, l, h):
    pts = [l, h]
    if a and l < -b / (2 * a) < h:
        pts.append(-b / (2 * a))
    return [c + x * (b + x * a) for x in pts]


def errors(check):
    u = F(4, 768) + F(100, 65536)
    v = F(3, 768) + F(40, 65536)
    if check:
        m = max(extrema(u, 5 * v - 3 * u, 2 * u - 6 * v, F(0), F(1, 2)))
    else:
        m = u + (5 * v - 3 * u) ** 2 / (4 * (6 * v - 2 * u))
    assert m < F(684, 100000) and A(153000) / (128**3 * 72 * A(3).sqrt()) < a(
        F(59, 100000)
    )
    assert m + F(59, 100000) < F(1, 128)
    return [u, u, u, v, v, m + F(59, 100000)]


def radius(B, l, h):
    return B[:2] + [(l, h)] + B[3:]


def cap(P, B, i, check):
    L, H = [128 * x - 127 for x in B[2]]
    assert 0 <= L <= H <= 1
    G = P[2](radius(B, EDGE, EDGE), i)
    M = P[4](B, i)
    E = P[3](B, i)
    out = []
    for l, h, neg in [(L, min(H, F(1, 2)), 2), (max(L, F(1, 2)), H, 0)]:
        if l > h:
            continue
        for k in (0, 1):
            u, v, w = [pair[k ^ (n == neg)] for n, pair in enumerate([G, M, E])]
            if check:
                # Newton divided differences
                b = 2 * (v - u)
                c = 2 * (w - 2 * v + u)
                out.extend(extrema(u, b - c / 2, c, l, h))
            else:
                out.extend(extrema(u, 4 * v - 3 * u - w, 2 * u - 4 * v + 2 * w, l, h))
    return min(out), max(out)


def interval(P, B, i, j, check):
    return cap(P, B, i, check) if j == 5 else P[j](B, i)


def parents(first):
    for p, q, i, k, m in itertools.product(
        range(4), range(8), (1, 2), [5] if first else range(6), range(5)
    ):
        B = [tuple(g[h : h + 2]) for g, h in zip([S, T, R, W], [p, q, k, m])]
        yield (p, q, i, k, m), B


def parts(B, first):
    l, h = B[2]
    if first:
        return [(3, radius(B, F(1), F(1))), (4, radius(B, F(255, 256), F(255, 256)))]
    return [
        (j, radius(B, max(l, x), min(h, y)))
        for j, x, y in [(0, 0, R[2]), (1, R[2], R[4]), (2, R[4], EDGE), (5, EDGE, 1)]
        if l < y and x < h
    ]


def split(B, d):
    k = d % 4
    x, y = B[k]
    m = (x + y) / 2
    return [B[:k] + [p] + B[k + 1 :] for p in [(x, m), (m, y)]]


def bound(P, B, i, first, check):
    if check:
        if first:
            vals = [P[4](B, i), P[3](B, i)]
        else:
            l, h = B[2]
            vals = []
            edges = [F(0), F(1, 4), F(3, 4), F(127, 128), F(1)]
            length = 0
            for idx, j in enumerate([0, 1, 2, 5]):
                x = max(edges[idx], l)
                y = min(edges[idx + 1], h)
                if x >= y:
                    continue
                length += y - x
                sub = [B[0], B[1], (x, y), B[3]]
                vals.append(interval(P, sub, i, j, True))
            assert length == h - l
    else:
        vals = []
        for j, b in parts(B, first):
            value = interval(P, b, i, j, False)
            if value[1] + F(1, 128) <= 0:
                return value
            vals.append(value)
    return min(x for x, y in vals), max(y for x, y in vals)


MAX_DEPTH = 28
MAX_BOXES = 65535


def tree(P, first, tick):
    errors(False)
    for key, B in parents(first):
        stack = [("", B)]
        allocated = 1
        while stack:
            tick()
            path, b = stack.pop()
            if allocated == MAX_BOXES:
                yield [list(key), path, None, None, "UNRESOLVED"]
                continue
            l, h = bound(P, b, key[2], first, False)
            status = (
                "COVERED"
                if l > F(1, 128)
                else (
                    "RETURN"
                    if h + F(1, 128) <= 0
                    else "UNRESOLVED" if len(path) == MAX_DEPTH else "SPLIT"
                )
            )
            yield [list(key), path, str(l), str(h), status]
            if status == "RETURN":
                raise ValueError(("return to Judge", key, path))
            if status == "SPLIT":
                allocated += 2
                assert allocated <= MAX_BOXES
                x, y = split(b, len(path))
                stack.extend([(path + "1", y), (path + "0", x)])


def audit_tree(P, first, rows, tick):
    errors(True)
    it = iter(rows)
    count = 0
    unresolved = []
    for key, B in parents(first):
        p, q, i, k, m = key
        assert B == [
            (1 + F(11 * p, 20), 1 + F(11 * (p + 1), 20)),
            (1 + F(5 * q, 8), 1 + F(5 * (q + 1), 8)),
            (R[k], R[k + 1]),
            (W[m], W[m + 1]),
        ]
        count += 1

        visited = splits = 0

        def walk(b, path):
            nonlocal visited, splits
            tick()
            id_, code, l, h, status = next(it)
            visited += 1
            assert id_ == list(key) and code == path and len(code) <= MAX_DEPTH
            assert visited <= MAX_BOXES
            if 1 + 2 * splits == MAX_BOXES:
                assert status == "UNRESOLVED" and l is None and h is None
                unresolved.append([id_, path])
                return
            assert l is not None and h is not None
            L, H = bound(P, b, key[2], first, True)
            assert F(l) <= L <= H <= F(h)
            if status == "SPLIT":
                splits += 1
                assert 1 + 2 * splits <= MAX_BOXES
                assert len(path) < MAX_DEPTH and F(l) <= F(1, 128) and F(h) > -F(1, 128)
                k = len(path) % 4
                for digit in range(2):
                    sub = b.copy()
                    ends = list(b[k])
                    ends[1 - digit] = mid(b[k])
                    sub[k] = tuple(ends)
                    walk(sub, path + str(digit))
            elif status == "COVERED":
                assert F(l) * 128 > 1
            else:
                assert (
                    status == "UNRESOLVED"
                    and len(path) == MAX_DEPTH
                    and F(l) * 128 <= 1
                    and F(h) * 128 > -1
                )
                unresolved.append([id_, path])

        walk(B, "")
        assert visited == 1 + 2 * splits <= MAX_BOXES
    assert count == (320 if first else 1920) and next(it, None) == None
    return unresolved


def probe_check(P, b, first, mock, check):
    err = errors(check)
    tests = list(probes(first, mock))
    assert len(tests) == len(b)
    for n, ((js, s, t, r, i, w), row) in enumerate(zip(tests, b)):
        readrow([-1, int(first), n], row)
        B = [point(x) for x in [s, t, r, w]]
        intervals = [(F(row["lo"], D), F(row["hi"], D))]
        for j in js:
            l, h = interval(P, B, i, j, check)
            intervals.append((l - err[j], h + err[j]))
        assert max(x for x, y in intervals) <= min(y for x, y in intervals), (
            "probe",
            n,
        )
