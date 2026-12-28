"""Path A.  Design (9): P = int_0^1 T^2 Q(HT) [4 lam^2 - 1 + 5 delta T] dv, T = (1-v^2)/2.

128 panels, 48-point Gauss-Legendre, outward ball arithmetic (Arb through python-flint, 192 bits).
Every number that leaves this file is an exact dyadic interval [[m,e],[m,e]] meaning m*2^e.
"""
from fractions import Fraction as Fr
from flint import arb, ctx, fmpq, fmpz_poly
import config as C


def legendre(n):
    """integer coefficients (constant term first) of 2^n P_n, with P_n(1) = 1"""
    a, b = [1], [0, 1]
    for k in range(1, n):
        c = [Fr(0)] * (k + 2)
        for i, x in enumerate(b):
            c[i + 1] += Fr((2 * k + 1) * x, k + 1)
        for i, x in enumerate(a):
            c[i] -= Fr(k * x, k + 1)
        a, b = b, c
    out = [Fr(x) * 2**n for x in b]
    assert all(x.denominator == 1 for x in out) and sum(out) == 2**n
    return [x.numerator for x in out]


def sign_at(coef, m, bits):
    """exact sign of the polynomial at m/2^bits"""
    v = 0
    for i, c in enumerate(reversed(coef)):
        v = v * m + (c << (bits * i))
    return (v > 0) - (v < 0)


def dyadic(x):
    m, e = x.man_exp()
    return [int(m), int(e)]


def interval(x):
    if not x.is_finite():
        raise ArithmeticError("non-finite enclosure")
    return [dyadic(x.lower()), dyadic(x.upper())]


def value(d):
    return Fr(d[0]) * Fr(2) ** d[1]


def ball(lo, hi):
    return arb(fmpq(lo.numerator, lo.denominator)).union(arb(fmpq(hi.numerator, hi.denominator)))


def table():
    """nodes: brackets with an exact sign change, disjoint, 48 of them; weights 2/((1-u^2)P'(u)^2)"""
    old, ctx.prec = ctx.prec, C.TABLE_PREC
    try:
        n, bits = C.NODES, C.BRACKET_BITS
        coef = legendre(n)
        nodes, weights = [], []
        dp = fmpz_poly(coef).derivative()
        for k in range(n):
            # only a guess: the exact sign change below is what counts
            guess = arb.legendre_p_root(n, n - 1 - k)
            c = int((guess * arb(2) ** bits).mid().floor().unique_fmpz())
            lo, hi = c - 1, c + 2
            if sign_at(coef, lo, bits) * sign_at(coef, hi, bits) != -1:
                raise ArithmeticError("no sign change")
            u = ball(Fr(lo, 2**bits), Fr(hi, 2**bits))
            d = dp(u) / arb(2) ** n
            nodes.append([[lo, -bits], [hi, -bits]])
            w = 2 / ((1 - u * u) * d * d)
            ctx.prec = C.PREC                     # stored with outward rounding to 192 bits
            weights.append(interval(w))
            ctx.prec = C.TABLE_PREC
        return nodes, weights
    finally:
        ctx.prec = old


def atan_ratio(w):
    """arctan(w)/w.  Around zero: alternating even series with the next term as the bound."""
    if w.lower() > 0:
        return w.atan() / w
    if not abs(w).upper() <= arb(1) / 2:
        raise ArithmeticError("argument straddles zero and is not small")
    y, s, p, k = w * w, arb(0), arb(1), 0
    while k < 110:                       # 4^-110 < 2^-219
        s += p / (2 * k + 1) * (-1) ** k
        p, k = p * y, k + 1
    top = (p / (2 * k + 1)).upper()
    return s + arb(0, top)


def integrand(v, H, alpha, beta):
    T = (1 - v * v) / 2
    w = H * T
    return T * T * atan_ratio(w) / (1 + w * w) * (alpha + beta * T)


def ellipse_bound(lam):
    """Exact upper bound of the integrand on every Bernstein ellipse (parameter 2) of the 128 panels.

    The design proves it for H < 128.  This version also covers the test shape 1/200, where H is
    about 200: it keeps |Im HT| < 1 as the condition and does not round 1.002 up to 2.
    """
    H = 1 / lam - lam
    r = Fr(1, 2 * C.PANELS)
    re, im = 1 + r / 4, r * 3 / 4
    imw = H * re * im
    if not imw < 1:
        raise ArithmeticError("no strip of analyticity")
    T = (1 + re * re + im * im) / 2
    q = 1 / (1 - imw * imw) ** 2
    return T * T * q * (abs(4 * lam * lam - 1) + 5 * (1 - lam * lam) * T)


def enclose(lam, tab=None):
    C.guard(lam)
    old, ctx.prec = ctx.prec, C.PREC
    try:
        nodes, weights = tab or table()
        M = ellipse_bound(lam)
        if M > C.ELLIPSE_BOUND:
            raise ArithmeticError("ellipse bound exceeds 128")
        U = [ball(value(a), value(b)) for a, b in nodes]
        W = [ball(value(a), value(b)) for a, b in weights]
        q = lambda x: arb(fmpq(x.numerator, x.denominator))
        H, alpha, beta = q(1 / lam - lam), q(4 * lam * lam - 1), q(5 * (1 - lam * lam))
        r = arb(1) / (2 * C.PANELS)
        panels = []
        for p in range(C.PANELS):
            c = arb(2 * p + 1) * r
            s = arb(0)
            for u, w in zip(U, W):
                s += w * integrand(c + r * u, H, alpha, beta)
            panels.append(interval(s * r))
        lo = sum(value(a) for a, _ in panels) - C.TRUNC
        hi = sum(value(b) for _, b in panels) + C.TRUNC
        return {
            "path": "A", "lambda": [lam.numerator, lam.denominator],
            "panels": panels, "trunc": [1, -86],
            "evaluations": C.PANELS * C.NODES,
            "total": [_out(lo), _out(hi)],
        }
    finally:
        ctx.prec = old


def _out(x):
    """exact dyadic Fraction -> [m, e]"""
    d = x.denominator
    assert d & (d - 1) == 0
    return [x.numerator, -(d.bit_length() - 1)]
