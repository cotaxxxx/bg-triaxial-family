"""Exact replay of quadrature receipts, auxiliary midpoint corrections and physical boxes."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import isqrt
import json, hashlib

HOME = Path(__file__).resolve().parent
PLAN = "a93ddd08cc080ad3c3e1e9f7f1ea75b05af9add69023b6104d207e3518e3ee82"
SCOPE = "baf28babee12d3b10d635490b9ea38e9c46d9b6f"
PARENT = "24f045c614ad5a60e1ce9655e596aeb04b85a600"


def need(b, why):
    if not b:
        raise ValueError(why)


def dump(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def manifest():
    return "".join(
        digest(p) + "  " + str(p.relative_to(HOME)) + "\n"
        for p in sorted(HOME.rglob("*"))
        if p.is_file()
        and p != HOME / "FROZEN.sha256"
        and p.relative_to(HOME).parts[0] not in ("build", "__pycache__")
    )


def freeze(pin):
    f = HOME / "FROZEN.sha256"
    need(
        digest(f) == pin
        and f.read_text() == manifest()
        and digest(HOME / "PLAN.md") == PLAN,
        "frozen files",
    )


def span(a):
    x, y = map(F, a)
    need(x <= y, "interval")
    return x, y


def wid(a):
    return a[1] - a[0]


def mid(a):
    return (a[1] + a[0]) / 2


def point(x):
    return F(x), F(x)


def sym(x):
    return -x, x


def add(*vs):
    return tuple(map(sum, zip(*vs)))


def scale(v, c):
    return v[0] * c, v[1] * c


def meet(a, b):
    if a is None:
        return b
    return span((max(a[0], b[0]), min(a[1], b[1])))


def strict(v):
    return v[0] > 0 or v[1] < 0


def fmt(v):
    return list(map(str, v))


def encode(X):
    return [fmt(v) for v in X]


def maxabs(v):
    return max(map(abs, v))


Z = point(0)
S = [1 + F(11 * j, 20) for j in range(5)]
T = [1 + F(5 * j, 8) for j in range(9)]
R = list(map(F, ["0", "1/1048576", "1/4", "1/2", "3/4", "15/16", "1"]))
W = list(map(F, ["0", "1/16", "1/4", "1/2", "3/4", "1"]))
ROWS = [
    (3, 7, 5, 0, "+++-"),
    (3, 7, 5, 3, "+++m"),
    (3, 7, 3, 2, "++mm"),
    (0, 1, 5, 0, "-m+-"),
    (0, 5, 1, 0, "-mmm"),
    (0, 0, 3, 0, "m-mm"),
]


def jobs(phase):
    for j, l, k, m, pos in ROWS:
        box = [span(v[n : n + 2]) for n, v in zip((j, l, k, m), (S, T, R, W))]
        for i in (1, 2):
            X = (
                box
                if phase == 2
                else [
                    point({"+": a[1], "-": a[0], "m": mid(a)}[u])
                    for u, a in zip(pos, box)
                ]
            )
            yield [j, l, i, k, m], X


def outside(X):
    for key, Y in jobs(2):
        need(
            any(b < c or d < a for (a, b), (c, d) in zip(X[:2], Y[:2])),
            ("sample overlap", key),
        )


def split(X, origin):
    j = max(range(4), key=lambda n: wid(X[n]) / wid(origin[n]))
    m = mid(X[j])
    return [X[:j] + [a] + X[j + 1 :] for a in [(X[j][0], m), (m, X[j][1])]]


def inherit(X):
    s, t, r, w = X
    return (
        r[1] <= R[1]
        or (s[1] <= 1 + F(1, 2**39) and t[0] >= 2 and t[1] <= 5)
        or s[1] * t[1] <= 1 + F(1, 100000)
    )


def rootup(v):
    # nonnegative rational, dyadic ceiling
    n = isqrt((v.numerator << 128) // v.denominator)
    return F(n + 1, 2**64)


def cap(X, key, label):
    if key[3] != 5:
        return F(0)
    s, t, r, w = X
    pi = F(355, 113)
    K = s[1] * t[1]
    eta = F(1, 64)
    H = rootup((1 - r[0]) ** 2 + eta**2)
    C = (1 + w[1] ** 2) / r[0] ** 2 * H
    C *= (4 * pi + 4) * K if key[4] == 0 else pi / w[0]
    radial = (pi * pi / 4 + pi * K) / r[0]
    return (C * (label != "R") + radial * (label != "C")) * eta**2 / 4


def route(key):
    return 2 if key[3] == 1 else int(key[4] == 0)


def method(X, key):
    kind = route(key)
    if X[3][0] > 0 and kind:
        return 5 - kind
    return kind


# Fixed before the pilot, in CPU / elapsed seconds.
PHASE_LIMITS = ((2400, 6000), (12000, 30000))
POINT_LIMIT = (190, 475)
POINT_STAGE = 46
PARENT_LIMIT = (980, 2450)
BOX_STAGES = ((False, 10, 60), (True, 10, 240), (True, 14, 360))


def tasks(X, key, label, c1):
    # component, weight, auxiliary derivative direction, parameter rectangle
    kind = method(X, key)
    for p in ([-1, 0, 1, 2, 3] if c1 else [-1]):
        A = [point(mid(x)) for x in X] if c1 and p == -1 else X
        dims = kind if label != "R" and kind in (1, 2) else 0
        if dims == 1 and A[3] == Z and p != 3:
            dims = 0
        # One full cell in each active direction, with unit weight.
        ab = [(F(0), F(1))] * dims
        for d in range(-1, dims):
            vals = [point(mid(u)) if d < 0 or j > d else u for j, u in enumerate(ab)]
            yield p, F(1), d + 4 if d >= 0 else -1, A + vals + [Z] * (2 - dims)


def assemble(X, key, label, q, c1, rows):
    it = iter(rows)
    components = {}
    for p, weight, d, A in tasks(X, key, label, c1):
        r = next(it)
        need(r["args"] == [p, d, encode(A)], "component coordinates")
        v = components.setdefault(p, dict(sum=Z, gauss=F(0), fb=Z, aux=F(0)))
        y = r["raw"]
        need(0 <= y["fallback"] <= y["panels"] and y["panels"] >= 64, "panels")
        a, b, x, z = [span(y[t]) for t in ("sum", "fb", "mx", "my")]
        need(min(x[0], z[0]) >= 0 and (y["fallback"] or b == Z), "majorants")
        err = (x[1] + z[1]) * F(8, 4**q)
        if d < 0:
            v["sum"] = add(v["sum"], scale(a, weight))
            v["fb"] = add(v["fb"], scale(b, weight))
            v["gauss"] += weight * err
        else:
            v["aux"] += weight * wid(A[d]) * (wid(a) + wid(b) + 2 * err) / 8
    need(next(it, None) is None, "extra component")
    total = Z
    receipt = {}
    for p, v in components.items():
        f = add(v["sum"], v["fb"], sym(v["gauss"] + v["aux"]))
        rec = dict(
            nodes=fmt(v["sum"]),
            fallback=fmt(v["fb"]),
            angular=str(v["gauss"]),
            auxiliary=str(v["aux"]),
            value=fmt(f),
        )
        if p >= 0:
            f = sym(maxabs(f) * wid(X[p]) / 2)
        total = add(total, f)
        receipt[str(p)] = rec
    epsilon = cap(X, key, label)
    out = add(total, sym(epsilon))
    return dict(
        components=receipt, cap=str(epsilon), interval=fmt(out), width=str(wid(out))
    )
