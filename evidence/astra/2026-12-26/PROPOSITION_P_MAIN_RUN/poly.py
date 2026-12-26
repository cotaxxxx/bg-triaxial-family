from grid import *
from flint import arb_mat
import numpy as np

D = 1 << 64
H = 1 << 48


def receipt(key, row):
    lo, hi = [
        F.from_float(math.nextafter(row[k], end))
        for k, end in [("lo", -math.inf), ("hi", math.inf)]
    ]
    b = dict(
        key=list(key),
        raw=[row["lo"], row["hi"]],
        lo=math.floor(D * lo),
        hi=math.ceil(D * hi),
        panels=row["panels"],
        ns=row["ns"],
    )
    b["half"] = str(F(b["hi"] - b["lo"], 2 * D))
    return b


def readrow(k, b):
    assert b["key"] == list(k)
    u, v = map(F, b["raw"])
    assert (
        b["lo"]
        == math.floor(D * F(math.nextafter(float(u), -math.inf)))
        < D * u
        <= D * v
        < math.ceil(D * F(math.nextafter(float(v), math.inf)))
        == b["hi"]
    )
    assert F(b["half"]) == F(b["hi"] - b["lo"], 2 * D) <= F(1, 65536)
    assert (
        b["panels"]
        and b["ns"] >= 0
        and all(
            type(x) == int and x > 0
            for x in (b["panels"] if type(b["panels"]) == list else [b["panels"]])
        )
    )
    return A(b["lo"] + b["hi"]) / (2 * D)


@lru_cache(None)
def matrix(n, check):
    xs = [theta(n, i).cos() for i in range(n)]
    return arb_mat(
        [
            [
                (x.chebyshev_t(k) if check else (theta(n, i) * k).cos())
                * (2 if k else 1)
                / n
                for i, x in enumerate(xs)
            ]
            for k in range(n)
        ]
    )


def transform(X, axis, check):
    B = np.moveaxis(X, axis, 0)
    n = B.shape[0]
    Y = matrix(n, check) * arb_mat(B.reshape(n, -1).tolist())
    return np.moveaxis(np.array(Y.tolist(), dtype=object).reshape(B.shape), 0, axis)


def coeff(d, rows, check=False):
    j = d["j"]
    nt = d["nt"]
    E = max(r[1] for r in d["rows"])
    Z = max(r[3] for r in d["rows"])
    X = np.full((d["ns"], nt, E, Z), A(0), dtype=object)
    for i, (_, e, _, z, _) in enumerate(d["rows"]):
        Y = X[i, :, :e, :z]
        for k, h, l in itertools.product(range(nt), range(e), range(z)):
            idx = (j, i, k, min(h, e - 1 - h) if not j else h, l)
            Y[k, h, l] = readrow(idx, rows[idx])
        for axis in ([1, 2, 0] if check else [0, 2, 1]):
            Y = transform(Y, axis, check)
        if not j:
            assert all(v.contains(0) for v in Y[:, 1::2, :].flat)
            Y[:, 1::2, :] = A(0)
        X[i, :, :e, :z] = Y
    X = transform(X, 0, check)
    C = []
    for v in X.flat:
        t = v * D
        n = int(t.mid().floor().unique_fmpz())
        if not abs(t - n) < 1:
            n += 1
        assert abs(t - n) < 1
        C.append(n)
    return [list(X.shape), C]


def certify(d, rows, saved):
    shape, c = coeff(d, rows, True)
    assert shape == saved[0] and len(c) == len(saved[1])
    assert all(type(y) == int and abs(x - y) <= 1 for x, y in zip(c, saved[1]))


# Exact integer endpoint hull, rounded only once after the 4 products.
def mul(x, y):
    l, h = x
    u, v = y
    p = (l * u, l * v, h * u, h * v)
    return min(p), max(p)


@lru_cache(8192)
def basis(n, lo, hi, check):
    # dyadic outer image in [-1,1]
    x, y = A(lo) / H, A(hi) / H
    out = [(H, H)]
    for k in range(1, n):
        vals = [v.chebyshev_t(k) if check else (k * v.acos()).cos() for v in (x, y)]
        u = min(math.floor(float(v.lower()) * H) - (1 if check else 4) for v in vals)
        v = max(math.ceil(float(v.upper()) * H) + (1 if check else 4) for v in vals)
        # include every possible stationary point (also if numerical tie)
        for m in range(1, k):
            c = (pi * m / k).cos()
            if not (c < x or c > y):
                if m % 2:
                    u = -H
                else:
                    v = H
        out.append((max(-H, u), min(H, v)))
    return out


def image(j, B, sector, check):
    s, t, r, w = B

    def f(i, x):
        v = a(x)
        if i < 2:
            L = a(S[-1] if not i else 6).log()
            return (2 * v.log() - L) / L if check else 2 * v.log() / L - 1
        if i == 2:
            if j >= 3:
                return A(0)
            l, h = cover.eta(j)
            return (
                (((1 + v) / (1 - v)).log() - h - l) / (h - l)
                if check
                else (v.atanh() - l) * 2 / (h - l) - 1
            )
        return (3 - 2 * sector) * (
            (2 / (1 + v * v) - 1) if check else (1 - v * v) / (1 + v * v)
        )

    def ends(i, p):
        vals = [f(i, x) for x in p]
        return max(
            -H,
            min(math.floor(float(v.lower()) * H) - (1 if check else 4) for v in vals),
        ), min(
            H, max(math.ceil(float(v.upper()) * H) + (1 if check else 4) for v in vals)
        )

    return [ends(i, p) for i, p in enumerate(B)]


class Poly:
    def __init__(self, j, saved, check):
        self.j = j
        self.check = check
        self.shape, C = saved
        self.tail = 2 * len(C)
        self.terms = []
        for idx, c in zip(np.ndindex(*self.shape), C, strict=True):
            if abs(c) * 10**9 < D:
                self.tail += abs(c)
            else:
                self.terms.append((*idx, c))

    def __call__(self, B, sector):
        factors = [
            basis(n, l, h, self.check)
            for n, (l, h) in zip(self.shape, image(self.j, B, sector, self.check))
        ]
        x, y, u, z = factors
        lo = hi = 0
        for i, k, h, l, c in self.terms:
            if self.check:
                p, q = mul(mul(x[i], u[h]), mul(y[k], z[l]))
            else:
                p, q = mul(mul(x[i], y[k]), mul(u[h], z[l]))
            lo += c * (p if c > 0 else q)
            hi += c * (q if c > 0 else p)
        return F(lo, D * H**4) - F(self.tail, D), F(hi, D * H**4) + F(self.tail, D)
