"""Issuer. Every interval pair contains integer multiples of 2**-128."""

from functools import lru_cache
from math import prod
from plan import HOME, F, require, dims, errors, L, indices, shape, subprocess

UNIT = 1 << 128


def cell(x):
    v = F(x) * UNIT
    return (v.numerator // v.denominator, -((-v.numerator) // v.denominator))


@lru_cache(None)
def cosine_table():
    lines = subprocess.check_output(
        [HOME / "build/cosine"], text=True, timeout=10
    ).splitlines()
    return {(n, k): v for n, k, v in (map(int, l.split()) for l in lines)}


def cos(n, k):
    k %= 4 * n
    if k > 2 * n:
        k = 4 * n - k
    if k > n:
        a, b = cos(n, 2 * n - k)
        return (-b, -a)
    if k == 0:
        return UNIT, UNIT
    if k == n:
        return 0, 0
    if 3 * k == 2 * n:
        return UNIT // 2, UNIT // 2
    a = cosine_table()[n, k]
    return a, a + 1


@lru_cache(None)
def dct(n):
    # Input stored in ascending root order.
    return [[cos(n, m * (2 * (n - 1 - h) + 1)) for h in range(n)] for m in range(n)]


def apply(arr, sz, dim, mat, spectral=False, watch=lambda: None):
    n = sz[dim]
    step = prod(sz[dim + 1 :])
    out = [None] * len(arr)
    for i, row in enumerate(mat):
        watch()
        terms = [(j * step, l, h) for j, (l, h) in enumerate(row) if l or h]
        den = UNIT * n if spectral else UNIT
        factor = 2 if spectral and i else 1
        for b in range(0, len(arr), n * step):
            for a in range(b, b + step):
                low = high = 0
                for offset, x, y in terms:
                    c, d = arr[a + offset]
                    if x >= 0:
                        low += c * (x if c >= 0 else y)
                        high += d * (y if d >= 0 else x)
                    elif y <= 0:
                        low += d * (x if d >= 0 else y)
                        high += c * (y if c >= 0 else x)
                    else:
                        low += min(x * d, y * c)
                        high += max(x * c, y * d)
                out[a + i * step] = (low * factor // den, -((-high * factor) // den))
    return out


def spectral(data, sz, watch=lambda: None):
    nr = sz[-1]
    for ax, n in enumerate(sz):
        data = apply(data, sz, ax, dct(n), True, watch)
        if ax == len(sz) - 1:
            for k in range(1, len(data), 2):
                require(data[k][0] <= 0 <= data[k][1], "odd mode")
                data[k] = (0, 0)
    return data


def interpolate(x, rows, watch=lambda: None):
    sz = dims(x)
    data = [None] * prod(sz)
    delta = F(0)
    for (a, b, c), row in zip(indices(x), rows, strict=True):
        require(row["complete"] and row["index"] == [a, b, c], "order")
        lo, hi = map(F, row["value"])
        require(hi >= lo and (hi - lo) / 2 == F(row["delta"]), "node")
        delta = max(delta, (hi - lo) / 2)
        j = (a * sz[1] + b) * sz[2] + sz[2] // 2
        data[j + c] = data[j - 1 - c] = cell((lo + hi) / 2)
    eps = sum(errors(x)) + L**3 * delta
    return spectral(data, sz, watch), eps, delta


def basis(n, offset, slope):
    # Columns T_m(offset+slope*z) in ascending monomials.
    p = [[F(1)] + [F(0)] * (n - 1), [offset, slope] + [F(0)] * (n - 2)]
    while len(p) < n:
        a, b = p[-2:]
        p.append(
            [
                2 * offset * b[j] + (2 * slope * b[j - 1] if j else 0) - a[j]
                for j in range(n)
            ]
        )
    return p


@lru_cache(None)
def matrix(n, mode):
    T = basis(n, F(0), F(1))
    cols = []
    if mode == "U":
        # First integrate in z, then re-expand z=(1+y)/2.
        from math import comb

        for p in T:
            v = [a / (2 * (j + 1) * (j + 3) * 2**j) for j, a in enumerate(p)]
            cols.append([sum(v[j] * comb(j, h) for j in range(h, n)) for h in range(n)])
    else:
        cols = basis(n, F(mode, 2), F(1, 2))
    rows = [[(0, 0)] * n for _ in range(n)]
    for j, col in enumerate(cols):
        for i in reversed(range(n)):
            a = col[i] / T[i][i]
            rows[i][j] = cell(a)
            for h in range(i + 1):
                col[h] -= a * T[i][h]
        require(not any(col), "basis elimination")
    return rows


def convert(p, sz, watch=lambda: None):
    return apply(p, sz, 2, matrix(sz[2], "U"), False, watch)


def restrict(p, sz, ax, side, watch=lambda: None):
    return apply(p, sz, ax, matrix(sz[ax], side), False, watch)


def enclosure(p, eps, previous=None):
    d = F(sum(max(abs(a), abs(b)) for a, b in p[1:]), UNIT)
    lo = F(p[0][0], UNIT) - d - eps / 6
    hi = F(p[0][1], UNIT) + d + eps / 6
    if previous:
        lo = max(lo, previous[0])
        hi = min(hi, previous[1])
    require(lo <= hi, "empty intersection")
    return (lo, hi), d


def classify(bounds, depth):
    if bounds[1] < 0:
        return "COVERED"
    if bounds[0] >= 0:
        return "COUNTEREXAMPLE_CANDIDATE"
    return "UNRESOLVED" if depth == 11 else "SPLIT"


def split(b, ax, side):
    child = list(b)
    k = 2 * ax
    child[k + (side == -1)] = (b[k] + b[k + 1]) / 2
    return tuple(child)


def evaluate(p, sz, point):
    for n, y in reversed(list(zip(sz, point, strict=True))):
        a = [F(1), y]
        while len(a) < n:
            a.append(2 * y * a[-1] - a[-2])
        out = []
        for base in range(0, len(p), n):
            v = w = F(0)
            for t, (l, h) in zip(a, p[base : base + n]):
                v += t * (l if t >= 0 else h)
                w += t * (h if t >= 0 else l)
            out.append((v, w))
        p = out
    return tuple(F(v, UNIT) for v in p[0])
