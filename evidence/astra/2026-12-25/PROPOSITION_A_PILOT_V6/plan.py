"""Frozen tables, geometry and entrance conditions, no physical evaluations."""

import itertools, json, hashlib, subprocess
from pathlib import Path
from fractions import Fraction as F

HOME = Path(__file__).resolve().parent
S = [(7, 14), (10, 12), (13, 11), (16, 10)]
T = list(zip(range(6, 28, 3), [16, 13, 12, 11, 10, 10, 9, 9]))
R = [(F(29, 10), 24), (F(28, 10), 26), (F(24, 10), 30), (F(21, 10), 36)]
L = F(7, 2)
DEV = [(1, 2, 7), (2, 3, 4)]
ALL = list(itertools.product([1, 2], range(4), range(8)))


def require(c, msg):
    if not c:
        raise ValueError(msg)


def shape(x):
    _, j, l = x
    return (
        1 + F(11 * j, 20),
        1 + F(11 * (j + 1), 20),
        1 + F(5 * l, 8),
        1 + F(5 * (l + 1), 8),
        F(0),
        F(1, 4),
    )


def tables(x):
    i, j, l = x
    return S[j], T[l], R[0 if i == 1 else j]


def dims(x):
    return tuple(n for r, n in tables(x))


def errors(x):
    return tuple(
        L**p * 4 * 2**28 / (F(r) ** (n - 1) * (r - 1))
        for (r, n), p in zip(tables(x), (1, 2, 0))
    )


def indices(x):
    s, t, r = dims(x)
    for k in range(r // 2):
        for a, b in itertools.product(range(s), range(t)):
            yield (a, b, k)


def sample():
    prior = {
        tuple(y["root"][:3])
        for file in ["v3", "v4", "v5"]
        for y in json.loads((HOME / "inputs" / (file + ".json")).read_text())
        if y["root"][3] < 4
    }
    corners = [(1, 3, 7), (2, 3, 7)]
    failed = {
        tuple(map(int, n.split("_")[:3]))
        for n, st in json.loads((HOME / "inputs/status.json").read_text()).items()
        if not set(st) <= {"COVERED", "INHERITED"}
    }
    retry = sorted(failed - set(corners))
    excluded = (
        prior
        | set(corners + DEV)
        | {(1, 0, 2), (2, 0, 5), (1, 1, 2), (2, 1, 2), (1, 2, 4), (2, 2, 5), (2, 3, 7)}
    )

    def rank(x):
        return (
            hashlib.sha256(("A20261208|" + "|".join(map(str, x))).encode()).digest(),
            x,
        )

    fresh = [
        min((x for x in ALL if x[:2] == ij and x not in excluded), key=rank)
        for ij in itertools.product((1, 2), range(4))
    ]
    groups = [corners, retry, fresh]
    ids = [" ".join("".join(map(str, x)) for x in g) for g in groups]
    require(
        ids
        == [
            "137 237",
            "101 103 111 112 120 204 207 215 217 226 227 235 236",
            "105 115 121 135 203 214 220 232",
        ],
        "sample",
    )
    require(
        not set(DEV) & (prior | set(corners + retry + fresh)), "development overlap"
    )
    return corners + retry + fresh


def gate():
    result = subprocess.check_output([HOME / "build/gate"], text=True, timeout=90)
    peaks = {int(k): int(v) for k, v in (line.split() for line in result.splitlines())}
    require(set(peaks) == {n for x in ALL for n in dims(x)}, "lambda inventory")
    bounds = {n: F(v * 65536, 2**48 * (65536 - (n - 1) ** 2)) for n, v in peaks.items()}
    require(all(1 <= a <= L for a in bounds.values()), "lambda")
    for x in ALL:
        b = shape(x)
        for u, (rho, n) in enumerate(tables(x)[:2]):
            lo, hi = b[2 * u : 2 * u + 2]
            require(
                (hi - lo) * (rho + 1 / F(rho)) / 4 <= F(4, 5) * (lo + hi) / 2,
                "shape ellipse",
            )
        rho, n = tables(x)[2]
        K = 2 if x[0] == 1 else max(2, b[1])
        require(n % 2 == 0 and (rho - 1 / rho) / 8 <= F(66, 100) / K, "radial ellipse")
        require(max(errors(x)) <= F(1, 64), "tail")
    require(len(sample()) == 23, "manifest")
    return dict(
        lambda_upper={str(k): str(v) for k, v in bounds.items()},
        ellipses=len(ALL),
        ok=True,
    )


if __name__ == "__main__":
    print(json.dumps(gate(), sort_keys=True))
