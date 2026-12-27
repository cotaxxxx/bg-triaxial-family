"""Gauss-Legendre の正の節点と重みの包み。GeoEnclosure の部品だけで作る（自分で書き足した部品）。

使うのは n が偶数のときだけ。零点の証明：P_n は n 次で偶関数。(0,1) に互いに交わらない m=n/2 個の
区間で両端の符号が反対なら、それぞれに零点がちょうど一つある。区間は 2^-FINE の格子上で確かめ、重みもそこで出し、
最後に両方を 2^-GRID の格子へ外向きに丸める。
近似値の出どころ（ニュートン法）は主張に使わない。"""
from fractions import Fraction
import math

from geoenclosure import enclose as en, poly
from geoenclosure.read import Sign, sign

BITS, FINE, GRID = 700, 400, 124


def legendre(n):
    """P_n の係数（低次から、厳密な有理数）。"""
    a, b = [Fraction(1)], [Fraction(0), Fraction(1)]
    for k in range(1, n):
        c = [Fraction(0)] + [Fraction(2 * k + 1, k + 1) * v for v in b]
        for i, v in enumerate(a):
            c[i] -= Fraction(k, k + 1) * v
        a, b = b, c
    return b


def nodes(n, backend):
    """[(x の包み, w の包み)]：Fraction の組。x は昇順。"""
    assert n % 2 == 0
    with en.precision(BITS, backend=backend):
        c = legendre(n)
        cp = [en.point(en.exact(v)) for v in c]
        cd = [en.point(en.exact(k * v)) for k, v in enumerate(c)][1:]
        out = []
        for i in range(n // 2, 0, -1):
            x = Fraction(math.cos(math.pi * (i - 0.25) / (n + 0.5)))
            for _ in range(8):
                X = en.point(en.exact(x))
                step = en.horner(cp, X) / en.horner(cd, X)
                x -= en.fraction(step.midpoint())
                x = en.fraction(en.dyadic(en.exact(x), FINE, "down"))
            lo, hi = x - Fraction(1, 2 ** FINE), x + Fraction(1, 2 ** FINE)
            s = [sign(en.horner(cp, en.point(en.exact(v)))) for v in (lo, hi)]
            if set(s) != {Sign.POS, Sign.NEG}:
                raise ValueError(f"node {i}: no strict sign change")
            X = en.interval(en.exact(lo), en.exact(hi))
            d = poly.enclose(cd, X)      # horner だけだと係数の桁落ちで幅が 2^-20 まで広がる
            w = en.point(2) / ((en.point(1) - en.sq(X)) * en.sq(d))
            out.append(tuple((en.fraction(en.dyadic(v.bounds()[0], GRID, "down")),
                              en.fraction(en.dyadic(v.bounds()[1], GRID, "up"))) for v in (X, w)))
    xs = [x for x, _ in out]
    assert len(xs) == n // 2 and xs[0][0] > 0 and xs[-1][1] < 1
    assert all(a[1] <= b[0] for a, b in zip(xs, xs[1:]))
    assert all(Fraction(0) < w[0] <= w[1] and w[1] - w[0] < Fraction(1, 2 ** 90) for _, w in out)
    assert sum(w[0] for _, w in out) <= 1 <= sum(w[1] for _, w in out)
    return out
