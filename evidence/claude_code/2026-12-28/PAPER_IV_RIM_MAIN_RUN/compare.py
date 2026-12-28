"""Comparison route.  Formula (8) inside, (7) with explicit second derivatives on the axes.

Own coordinates, own certification (Arb balls, reciprocal square roots), own subdivision driver from 9 x 9,
own Gauss rule (isolated roots of the Legendre polynomial).  Shares only config.py with the main route.
"""

from fractions import Fraction
from flint import arb, acb, arb_poly, fmpq, fmpq_poly, ctx
import config
from config import Undecided, need

START = 9
_rules, _taylor = {}, {}


def ball(x):
    x = Fraction(x)
    return arb(fmpq(x.numerator, x.denominator))


class Shape:
    """Constants of one point at the current precision; the unit vector q comes from c by half-angle formulas."""

    def __init__(s, p):
        if p[0] == "node":
            i, j, k = p[1:]
            n1, n2, n3 = config.SIZE
            s.c = arb.cos_pi_fmpq(fmpq(2 * i + 1, 2 * n1))
            s.h = arb.sin_pi_fmpq(fmpq(2 * i + 1, 2 * n1))
            half = lambda n, m: arb.cos_pi_fmpq(fmpq(2 * m + 1, 4 * n)) ** 2  # (1 + cos)/2
            s.y2 = (-2 * half(n2, j) * (arb(16) / 5).log()).exp()
            s.z2 = (2 * half(n3, k) * arb(6).log()).exp()
        else:
            s.c, s.y2, s.z2 = ball(p[3]), ball(p[1]) ** 2, ball(p[2]) ** 2
            s.h = (1 - s.c * s.c).sqrt() if p[0] == "mid" else arb(0)
        s.axis = p[0] == "axis"
        s.q1, s.q2 = ((1 + s.c) / 2).sqrt(), ((1 - s.c) / 2).sqrt()
        s.d = 1 / s.y2 - 1


def sq(x):
    """Square without the dependency loss of x * x (complex: no conjugate)."""
    if isinstance(x, acb):
        return acb(sq(x.real) - sq(x.imag), 2 * x.real * x.imag)
    a, b = x.abs_lower(), x.abs_upper()
    return (a * a).union(b * b)


def directions(S, xi, nu):
    """-2 Dc and Dw of (6)-(8) in the rotating frame, xi = (u0, u1), nu = (v0, v1)."""
    (u0, u1), (v0, v1) = xi, nu
    dc = S.y2 * (sq(v1) - sq(v0)), sq(u0) - sq(u1), u0
    dw = -S.y2 * v0 * v1, u0 * u1, u1 / 2
    return dc, dw


def abm(S, xi, nu, u2, v2):
    """Sums of squares after rotating back to the body axes."""
    (u0, u1), (v0, v1) = xi, nu
    X, Y = S.q1 * u0 - S.q2 * u1, S.q2 * u0 + S.q1 * u1
    V, W = S.q1 * v0 - S.q2 * v1, S.q2 * v0 + S.q1 * v1
    return sq(V) + S.y2 * sq(W) + S.z2 * sq(v2), sq(X) + sq(Y) / S.y2 + sq(u2) / S.z2, S.q1 * X + S.q2 * Y / S.y2


def majorant(S, psi, phi):
    """Upper bound of the weighted integrand on a complex box, with the certified lower bounds of Re A, Re B, Re g."""
    sn, cs, s2, c2, sf, cf = psi.sin(), psi.cos(), (2 * psi).sin(), (2 * psi).cos(), phi.sin(), phi.cos()
    xi, nu = (c2, s2 * cf), (-sn, cs * cf)
    A, B, M = abm(S, xi, nu, s2 * sf, cs * sf)
    if not (A.real > 0 and B.real > 0):
        return "AB"
    A, B = acb(A), acb(B)
    g = sn * A.rsqrt() * B.rsqrt()
    if not (g.is_finite() and g.real > -arb(1) / 2):
        return "g"
    pi, up = arb.pi(), lambda v: abs(v).upper()
    gm, Mm, Pm, ia, ib = up(g), up(M), up(sq(sn) / A), 1 / A, 1 / B
    f1, f2, f3 = 2 * pi, 4 * pi, 16 * pi
    f = pi * pi / 4 + f1 * gm
    G0, G1, G2 = f1 * gm, 4 * pi, 2 * f2 + gm * f3  # G = -g f', |G'| <= 4 pi, G'' = -2 f'' - g f'''
    H0, H1, H2 = G0 + f, G1 + f1, G2 + f2
    dc, dw = directions(S, xi, nu)
    if S.axis:
        first, extra = dc, 2 * up(S.c * S.d)
    else:
        first, extra = [a + 2 * S.c / S.h * b for a, b in zip(dc, dw)], 0
    a, b = first[0] * ia, first[1] * ib
    e = up(g * (a + b)) / 2
    total = up(first[2]) * H0 + Mm * H1 * e + Pm * (up(a) * G0 + G1 * e)
    if S.axis and not S.d.is_zero():
        a, b, m = dw[0] * ia, dw[1] * ib, up(dw[2])
        e, ee = up(g * (a + b)) / 2, up(g * (3 * a * a + 2 * a * b + 3 * b * b)) / 4
        a = up(a)
        total += extra * (
            2 * m * H1 * e + Mm * (H2 * e * e + H1 * ee) + Pm * (2 * a * a * G0 + 2 * a * G1 * e + G2 * e * e + G1 * ee)
        )
    return (total * up(s2) / pi).upper(), (A.real.lower(), B.real.lower(), g.real.lower())


def compact(x, sign):
    """Dyadic with 16 bits, not below (sign = 1) or not above (sign = -1) the exact ball x."""
    m, e = map(int, x.man_exp())
    k = abs(m).bit_length() - 16
    if k > 0:
        m, e = sign * -((-sign * m) // 2**k), e + k
    return [m, e if m else 0]


def exact(d):
    return Fraction(d[0] * 2 ** max(d[1], 0), 2 ** max(-d[1], 0))


class Cell:
    """Centre and half-widths in units of pi/2 (psi) and pi (phi)."""

    def __init__(s, name, x, w, y, h):
        s.name, s.x, s.w, s.y, s.h = name, x, w, y, h

    def children(s):
        if s.w >= s.h:
            k = s.w / 2
            return Cell(s.name + "0", s.x - k, k, s.y, s.h), Cell(s.name + "1", s.x + k, k, s.y, s.h)
        k = s.h / 2
        return Cell(s.name + "0", s.x, s.w, s.y - k, k), Cell(s.name + "1", s.x, s.w, s.y + k, k)

    def area(s):
        return 4 * s.w * s.h

    def complex(s, direction):
        pi, spread = arb.pi(), lambda r: arb(0, ball(r).upper())
        psi = (ball(s.x) + spread(s.w * Fraction(5 - direction, 4))) * pi / 2
        phi = (ball(s.y) + spread(s.h * Fraction(4 + direction, 4))) * pi
        if direction:
            return psi, acb(phi, spread(s.h * Fraction(3, 4)) * pi)
        return acb(psi, spread(s.w * Fraction(3, 4)) * pi / 2), phi


def subdivide(p, tick):
    ctx.prec = 80
    S, half = Shape(p), Fraction(1, 2 * START)
    room = config.MAX_LEAVES - START**2  # each split adds one leaf
    out = []

    def visit(cell):
        nonlocal room
        tick()
        r = [majorant(S, *cell.complex(d)) for d in (0, 1)]
        reason = "/".join("ok" if isinstance(v, tuple) else v for v in r)
        if reason == "ok/ok":
            M = [compact(v[0], 1) for v in r]
            for m in config.ORDER:
                if 4 * config.PI2 * sum(map(exact, M)) / 4**m <= config.QUAD:
                    out.append((cell, m, M, [[compact(v, -1) for v in x[1]] for x in r]))
                    return
            reason = "order"
        room -= 1
        if room < 0:
            raise Undecided("leaf limit")
        out.append((cell, reason))
        for child in cell.children():
            visit(child)

    for i in range(START):
        for j in range(START):
            visit(Cell("%02d" % (START * i + j), (2 * i + 1) * half, half, (2 * j + 1) * half, half))
    return out


def rule(m):
    """Nodes: isolated real roots of P_m; weights 2/((1 - x^2) P_m'(x)^2)."""
    key = m, ctx.prec
    if key not in _rules:
        x, old, new = fmpq_poly([0, 1]), fmpq_poly([1]), fmpq_poly([0, 1])
        for n in range(1, m):
            old, new = new, (x * new * (2 * n + 1) - old * n) / (n + 1)
        keep = ctx.prec
        ctx.prec = 2 * keep + 64
        roots = [r.real for r, _ in new.complex_roots()]
        need(len(roots) == m and all(abs(r) < 1 for r in roots), "Legendre roots")
        roots.sort(key=lambda r: float(r))
        need(all(a < b for a, b in zip(roots, roots[1:])), "root order")
        d = new.derivative()
        d = arb_poly([d[i] for i in range(m)])
        pairs = [(r, 2 / ((1 - r * r) * d(r) ** 2)) for r in roots]
        ctx.prec = keep
        need((sum(w for _, w in pairs) - 2).contains(0), "weights")
        _rules[key] = [(+r, +w) for r, w in pairs]
    return _rules[key]


def scalar_functions():
    """f, f', f'', f''' as polynomials in 1 - g from f = sum 2^(n+1) u^n/(n^2 C(2n,n)), with error balls."""
    if ctx.prec not in _taylor:
        n, term, coeffs = 56 if ctx.prec == 128 else 110, Fraction(2), [Fraction(0)]
        for k in range(1, n + 1):
            coeffs.append(term)
            term = term * k * k / ((k + 1) * (2 * k + 1))
        # a_k <= 2^(2-k): the j-th derivative of the rest at 0 <= u <= 1 is at most the sum over k > n of
        # k(k-1)...(k-j+1) 2^(2-k); successive terms have ratio <= 3/4 for k > n, hence 4 times the first one
        out, poly = [], arb_poly([fmpq(a.numerator, a.denominator) for a in coeffs])
        for j in range(4):
            first = Fraction(1, 2 ** (n - 1))
            for i in range(j):
                first *= n + 1 - i
            need(Fraction(n + 2, n + 2 - j) <= Fraction(3, 2), "ratio")
            out.append((poly, arb(0, ball(4 * first).upper())))
            poly = -poly.derivative()  # derivative with respect to g
        _taylor[ctx.prec] = out
    return _taylor[ctx.prec]


def cell_integral(S, cell, m):
    pi, R = arb.pi(), rule(m)
    f0, f1, f2, f3 = scalar_functions()
    y2, z2, q1, q2 = S.y2, S.z2, S.q1, S.q2
    iy, iz, seg = 1 / y2, 1 / z2, arb(0).union(arb(1))
    phis = [((ball(cell.y) + ball(cell.h) * x) * pi, w) for x, w in R]
    phis = [(t.cos(), t.sin() ** 2, w) for t, w in phis]
    lam = 2 * S.c * S.d if S.axis else S.c / S.h  # J coefficient on the axes, 2c/h (halved below) inside
    second = S.axis and not S.d.is_zero()
    total = arb(0)
    for x, w in R:
        psi = (ball(cell.x) + ball(cell.w) * x) * pi / 2
        sn, cs, s2, c2 = psi.sin(), psi.cos(), (2 * psi).sin(), (2 * psi).cos()
        P0, zv, zu, uu = sn * sn, z2 * cs * cs, iz * s2 * s2, c2 * c2
        line = arb(0)
        for cf, f22, wf in phis:
            u1, v1 = s2 * cf, cs * cf
            uv, vv, u11, v11 = c2 * u1, sn * v1, u1 * u1, v1 * v1  # v0 = -sn, hence v0 v1 = -vv
            X, Y, V, W = q1 * c2 - q2 * u1, q2 * c2 + q1 * u1, q1 * sn + q2 * v1, q1 * v1 - q2 * sn
            iA = 1 / (V * V + y2 * W * W + zv * f22)
            iB = 1 / (X * X + iy * Y * Y + zu * f22)
            M, P = q1 * X + iy * q2 * Y, P0 * iA
            g = seg.intersection((P * iB).sqrt())
            u = 1 - g
            F0, F1, F2 = f0[0](u) + f0[1], f1[0](u) + f1[1], f2[0](u) + f2[1]
            G, G1 = -g * F1, -F1 - g * F2
            H, H1 = G - F0, G1 - F1
            a, b, k = y2 * (v11 - P0), uu - u11, c2
            if not S.axis:
                a, b, k = a + 2 * lam * y2 * vv, b + 2 * lam * uv, k + lam * u1
            a, b = a * iA, b * iB
            e = -g * (a + b) / 2
            v = k * H + M * H1 * e + P * (G1 * e - a * G)
            if second:
                F3 = f3[0](u) + f3[1]
                G2 = -2 * F2 - g * F3
                a, b = y2 * vv * iA, uv * iB
                e, ee = -g * (a + b) / 2, g * (3 * a * a + 2 * a * b + 3 * b * b) / 4
                v += lam * (
                    u1 * H1 * e
                    + M * ((G2 - F2) * e * e + H1 * ee)
                    + P * (2 * a * a * G - 2 * a * G1 * e + G2 * e * e + G1 * ee)
                )
            line += wf * v
        total += w * s2 * line
    return total * ball(cell.w * cell.h) * pi / 2


def point(p, tick=lambda: None):
    """Same record layout as the main route; the numbers come from this module alone."""
    plan = subdivide(p, tick)
    for prec in (128, 256):
        ctx.prec = prec
        S, cells, low, high, rest = Shape(p), [], 0, 0, 0
        for item in plan:
            if len(item) == 2:
                cells.append([item[0].name, item[1]])
                continue
            cell, m, M, cert = item
            tick()
            v = cell_integral(S, cell, m) * config.UNIT
            need(v.is_finite(), "non-finite value")
            a, b = int(v.lower().floor().unique_fmpz()), int(v.upper().ceil().unique_fmpz())
            e = 4 * config.PI2 * cell.area() * sum(map(exact, M)) * config.UNIT / 4**m
            rest += e.numerator // e.denominator + 1
            low, high = low + a, high + b
            cells.append([cell.name, m, M, cert, a, b - a])
        low, high = low - rest, high + rest
        centre = (low + high) // 2
        if max(high - centre, centre - low) <= config.RADIUS * config.UNIT:
            need(rest <= config.QUAD * config.UNIT, "angular remainder")
            return dict(point=list(p), prec=prec, cells=cells, err=rest, lo=low, hi=high, mid=centre)
    raise Undecided("radius at 256 bit")
