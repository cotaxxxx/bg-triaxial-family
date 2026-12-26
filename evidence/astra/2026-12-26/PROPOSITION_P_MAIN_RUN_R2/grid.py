import json, itertools, hashlib, math, time
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import cover
from angular import A, pi


def span(x):
    return tuple(x)


def point(x):
    return x, x


def mid(x):
    return sum(x) / 2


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


def dump(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False)


def sha(x):
    return hashlib.sha256(dump(x).encode()).hexdigest()


def a(x):
    return A(str(x))


def tables(mock):
    if mock:
        return [
            dict(
                j=j,
                ns=3,
                nt=3,
                rows=[
                    [0, (1 if j >= 3 else 4 + 2 * (i == 0)), 0, 3 + i, 0]
                    for i in range(3)
                ],
            )
            for j in range(5)
        ]
    data = json.loads(Path("cover.json").read_text())["rows"]
    assert data == json.loads(dump(sorted(cover.design(), key=lambda x: x["j"])))
    assert [d["N"] for d in data] == [39040, 93328, 149745, 2408, 2408]
    for d in data:
        j = d["j"]
        assert d["ns"] == len(d["rows"])
        for _, e, _, z, p in d["rows"]:
            assert j or not e % 2
            L = A(1)
            for n in [d["nt"], d["ns"], e, z]:
                L *= 1 + 2 * A(n).log() / pi
            assert L <= p <= (40 if j >= 3 else 100)
        assert (
            sum((e if j else e // 2) * z * d["nt"] for _, e, _, z, _ in d["rows"])
            == d["N"]
        )
    return data


def keys(d):
    j = d["j"]
    for i, (_, e, _, z, _) in enumerate(d["rows"]):
        for k, h, l in itertools.product(
            range(d["nt"]), range(e if j else e // 2), range(z)
        ):
            yield j, i, k, h, l


def theta(n, i):
    return pi * (2 * i + 1) / (2 * n)


def node(d, key):
    j, i, k, h, l = key
    _, ne, _, nz, _ = d["rows"][i]
    x, y, u = [theta(n, v).cos() for n, v in [(d["ns"], i), (d["nt"], k), (ne, h)]]
    b = theta(nz, l) / 2
    s, t = [((1 + p) * a(m).log() / 2).exp() for p, m in [(x, S[-1]), (y, 6)]]
    if j < 3:
        L, H = cover.eta(j)
        r = ((L + H + (H - L) * u) / 2).tanh()
    else:
        r = A(1) if j == 3 else A(255) / 256
    # None of the reserved s coordinates is a grid node
    assert all(s != a(v) and (s < a(v) or s > a(v)) for v in [1, F(16, 5), F(51, 40)])
    return s, t, r, b


def fake(s, t, r, b):
    x = 2 * s.log() / a(S[-1]).log() - 1
    y = 2 * t.log() / A(6).log() - 1
    z = (2 * b).cos()
    return 1 + (x + 2 * y + 3 * z + 4 * x * y * z + z * z) / 64


def probes(first, mock):
    s, t = F(12, 5), F(24, 5)
    for j, r in (
        [(3, F(1)), (4, F(255, 256))]
        if first
        else [
            (0, F(1, 8)),
            (1, F(1, 2)),
            (2, F(31, 32)),
            (5, F(509, 512)),
            (5, F(255, 256)),
        ]
    ):
        yield [j], s, t, r, 1, F(2, 5)
    if first:
        for i in (1, 2):
            yield [3], s, t, F(1), i, F(0)
    else:
        for j, r in enumerate([F(1, 4), F(3, 4), F(127, 128)]):
            yield [j, j + 1] if j < 2 else [2, 5], s, t, r, 1, F(1, 3)
        if not mock:
            for key, x in jobs(1):
                s, t, r, w = [u for u, v in x]
                yield [3 if r == 1 else 0 if r < F(1, 4) else 1], s, t, r, key[2], w
