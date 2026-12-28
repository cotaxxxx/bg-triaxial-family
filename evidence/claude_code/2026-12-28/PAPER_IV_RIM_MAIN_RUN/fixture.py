"""Synthetic point records for the tests of the machinery.  Reached only when a disposable copy changes PROFILE in gate.py."""

import math
from config import F, PI2, SIZE, UNIT, Undecided


def shape(p):
    x = lambda n, m: math.cos((2 * m + 1) * math.pi / (2 * n))
    if p[0] == "node":
        return [x(n, m) for n, m in zip(SIZE, p[1:])]
    return [float(p[3]), -2 * math.log(F(p[1])) / math.log(3.2) - 1, 2 * math.log(p[2]) / math.log(6) - 1]


def route(name, profile):
    n = 8 if name == "main" else 9

    def point(p):
        c, s, t = shape(p)
        v = -0.35 + 0.12 * math.sin(0.9 * s + 0.4 * t) + 0.03 * (1 + s) * c * math.cos(t)  # no c-dependence at y = 1
        if profile == "open" and tuple(p) == ("node", 3, 2, 1) and name == "comp":
            raise Undecided("leaf limit")
        if profile == "above":
            v += 0.65
        if profile == "mismatch" and name == "comp" and tuple(p) == ("node", 3, 2, 1):
            v += 1e-4
        a = math.floor(F(v) * UNIT / n**2)
        e = 4 * PI2 * F(1, n * n) * 2 * UNIT / 4**12
        cells = [["%02d" % i, 12, [[1, 0], [1, 0]], [[[1, 0], [1, 0], [0, 0]]] * 2, a, 1] for i in range(n * n)]
        err = n * n * math.ceil(e)
        lo, hi = n * n * a - err, n * n * (a + 1) + err
        return dict(point=list(p), prec=128, cells=cells, err=err, lo=lo, hi=hi, mid=(lo + hi) // 2)

    return point
