"""Main route.  Formula (A)/h inside, a truncated power series form of (7) on the axes.

Certification: endpoint intervals; Re g is enclosed by angle and modulus (METHOD, section 2), never by a division of balls.
Nothing here is imported by compare.py or check.py.
"""

from functools import lru_cache
from flint import arb, arb_poly, fmpq, ctx
from config import F, SIZE, ORDER, MAX_LEAVES, QUAD, RADIUS, UNIT, PI2, Undecided, need

ZERO, ONE = arb(0), arb(1)
CERT, REAL = 64, (128, 256)
TERMS = {128: 48, 256: 100}


def q(x):
    x = F(x)
    return arb(x.numerator) / x.denominator


# ---------------------------------------------------------------- points
def locate(p):
    """(c, qx, qy, y, z) as Arb balls at the current precision."""
    if p[0] == "node":
        i, j, k = p[1:]
        beta = arb.pi() * (2 * i + 1) / (4 * SIZE[0])
        x = lambda n, m: (arb.pi() * (2 * m + 1) / (2 * n)).cos()
        y = (-(1 + x(SIZE[1], j)) * q(F(16, 5)).log() / 2).exp()
        z = ((1 + x(SIZE[2], k)) * arb(6).log() / 2).exp()
        return (2 * beta).cos(), beta.cos(), beta.sin(), y, z
    _, y, z, c = p
    c = F(c)
    return q(c), q((1 + c) / 2).sqrt(), q((1 - c) / 2).sqrt(), q(y), q(z)


# ---------------------------------------------------------------- endpoint intervals
class I:
    """Real interval with exact endpoints; every operation rounds outwards."""

    __slots__ = "a", "b"

    def __init__(s, a, b):
        s.a, s.b = a, b

    def __add__(s, o):
        return I((s.a + o.a).lower(), (s.b + o.b).upper())

    def __sub__(s, o):
        return I((s.a - o.b).lower(), (s.b - o.a).upper())

    def __mul__(s, o):
        p = [x * y for x in (s.a, s.b) for y in (o.a, o.b)]
        return I(least([v.lower() for v in p]), most([v.upper() for v in p]))

    def square(s):
        p = (s.a * s.a, s.b * s.b)
        low = ZERO if s.a <= 0 and s.b >= 0 else least([v.lower() for v in p])
        return I(low, most([v.upper() for v in p]))

    def size(s):
        return most([abs(s.a), abs(s.b)])


def least(v):
    m = v[0]
    for x in v[1:]:
        if x < m:
            m = x
    return m


def most(v):
    m = v[0]
    for x in v[1:]:
        if x > m:
            m = x
    return m


def box(x):
    return I(x.lower(), x.upper())


class Z:
    """Complex rectangle.  square() has no conjugate."""

    __slots__ = "r", "i"

    def __init__(s, r, i):
        s.r, s.i = r, i

    def __add__(s, o):
        return Z(s.r + o.r, s.i + o.i)

    def __sub__(s, o):
        return Z(s.r - o.r, s.i - o.i)

    def __mul__(s, o):
        if isinstance(o, I):
            return Z(s.r * o, s.i * o)
        return Z(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)

    def square(s):
        t = s.r * s.i
        return Z(s.r.square() - s.i.square(), t + t)

    def size(s):
        x, y = s.r.size(), s.i.size()
        return (x * x + y * y).sqrt().upper()


def sine_range(a, b):
    """Range of sin on [a, b]; every possible stationary point is included."""
    p, h = [box(a.sin()), box(b.sin())], arb.pi() / 2
    lo, hi = least([v.a for v in p]), most([v.b for v in p])
    for k in range(-3, 6):
        e = h * (2 * k + 1)
        if not (b < e or a > e):
            if k % 2:
                lo = -ONE
            else:
                hi = ONE
    return I(lo, hi)


def sine(P, k, quarter):
    """sin(k w + quarter pi/2) for w in [a, b] + i[-e, e]."""
    a, b, e = P
    h = arb.pi() / 2
    a, b = a * k + quarter * h, b * k + quarter * h
    re, im = sine_range(a.lower(), b.upper()), sine_range((a + h).lower(), (b + h).upper())
    e = (e * k).upper()
    m = e.sinh().upper()
    return Z(re * I(ONE, e.cosh().upper()), im * I(-m, m))


# ---------------------------------------------------------------- certification of one complex box
def forms(N, P, T):
    """Body-axis components and the sums of squares A, B on the complex box."""
    s, cp, s2, c2 = sine(P, 1, 0), sine(P, 1, 1), sine(P, 2, 0), sine(P, 2, 1)
    sf, cf = sine(T, 1, 0), sine(T, 1, 1)
    v1, u1 = cp * cf, s2 * cf
    nx, ny = Z(I(ZERO, ZERO), I(ZERO, ZERO)) - s * N["qx"] - v1 * N["qy"], v1 * N["qx"] - s * N["qy"]
    xx, xy = c2 * N["qx"] - u1 * N["qy"], c2 * N["qy"] + u1 * N["qx"]
    A = nx.square() + ny.square() * N["Y"] + (cp * sf).square() * N["Z"]
    B = xx.square() + xy.square() * N["Yi"] + (s2 * sf).square() * N["Zi"]
    return s, s2, c2, v1, u1, nx, ny, xx, xy, A, B


def modulus_and_angle(s, A, B):
    """Upper bound of |g| and lower bound of Re g from the two inequalities of METHOD, section 2."""
    a0, b0 = A.r.a, B.r.a
    if not a0 > 0:
        return "A"
    if not b0 > 0:
        return "B"
    ia, ib = (1 / a0).upper(), (1 / b0).upper()
    root = (ia * ib).sqrt()
    theta = (((A.i.size() * ia).upper().atan() + (B.i.size() * ib).upper().atan()) / 2).upper()
    size, x = s.size(), s.r.a
    low = (x * theta.cos() - s.i.size() * theta.sin()).lower() if x >= 0 else -size
    low = ZERO if low >= 0 else (low * root).lower()
    if not low > -ONE / 2:
        return "g"
    return a0, b0, ia, ib, (size * root).upper(), low


def certify(N, P, T):
    """(M, [A, B, Re g lower bounds]) on one complex box, or the reason of failure."""
    s, s2, c2, v1, u1, nx, ny, xx, xy, A, B = forms(N, P, T)
    r = modulus_and_angle(s, A, B)
    if isinstance(r, str):
        return r
    a0, b0, ia, ib, g, low = r
    pi, sm = arb.pi(), s.size()
    k = 1 if low >= 0 else 2  # |f'| <= k pi, and |G'| <= pi for Re g >= 0, 4 pi for Re g > -1/2
    G1, G, f = (pi if k == 1 else 4 * pi), k * pi * g, pi * pi / 4 + k * pi * g
    M, Pm = (xx * N["qx"] + xy * N["qy"] * N["Yi"]).size(), sm * sm * ia
    if N["h"] is not None:
        wa = (nx * ny * N["Y"]).size() * ia
        X = (xx * xy).size()
        D = (xx * N["qy"] + xy * N["qx"]).size()
        dot = G1 * g
        m = (dot + G) * M * (wa + X * ib) + Pm * (2 * G + dot) * wa + g * g * dot * X + (G + f) * D
        m = m / N["h"]
    else:
        half = I(ONE / 2, ONE / 2)
        dc = ((s.square() - v1.square()) * N["Y"] * half).size(), ((u1.square() - c2.square()) * half).size(), c2.size() / 2
        dw = (s * v1 * N["Y"]).size(), (c2 * u1).size(), u1.size() / 2
        f1, f2, f3 = 2 * pi, 4 * pi, 16 * pi
        one = series(ONE, dc, (ia, ib), M, Pm, g, (f, f1, f2, f3))
        two = series(ONE, dw, (ia, ib), M, Pm, g, (f, f1, f2, f3))
        m = 2 * one[1] + 4 * N["d"] * two[2]
    return (m * s2.size() / pi).upper(), (a0, b0, low)


def series(sign, D, inverse, M, P, g, f):
    """F = M (G - f) + P G along (A, B, M) + e D, to second order in e.

    With sign = -1 this is the true expansion; with sign = +1 and moduli as input it is a majorant."""
    a, b = D[0] * inverse[0], D[1] * inverse[1]
    root = lambda r: (1, sign * r / 2, 3 * r * r / 8)  # (1 + e r)^(-1/2)
    ra, rb = root(a), root(b)
    d1 = g * (ra[1] + rb[1])
    d2 = g * (ra[2] + ra[1] * rb[1] + rb[2])
    e0 = f[0], f[1] * d1, f[1] * d2 + f[2] * d1 * d1 / 2
    p = f[1], f[2] * d1, f[2] * d2 + f[3] * d1 * d1 / 2
    G = sign * g * p[0], sign * (g * p[1] + d1 * p[0]), sign * (g * p[2] + d1 * p[1] + d2 * p[0])
    H = [x + sign * y for x, y in zip(G, e0)]
    Q = P, sign * P * a, P * a * a
    return (
        M * H[0] + Q[0] * G[0],
        M * H[1] + D[2] * H[0] + Q[0] * G[1] + Q[1] * G[0],
        M * H[2] + D[2] * H[1] + Q[0] * G[2] + Q[1] * G[1] + Q[2] * G[0],
    )


# ---------------------------------------------------------------- cells
def short(x, up):
    """16-bit dyadic [mantissa, exponent] outside x (an exact ball)."""
    m, e = x.man_exp()
    m, e = int(m), int(e)
    cut = max(0, abs(m).bit_length() - 16)
    m = -((-m) >> cut) if up else m >> cut
    return [m, e + cut if m else 0]


def value(d):
    return F(d[0]) * F(2) ** d[1]


def boxes_of(cell):
    """The two complex boxes: circumscribed rectangle of the rho = 2 ellipse in one direction, real interval in the other."""
    l, r, b, t = cell
    pi, w, h, m, n = arb.pi(), (r - l) / 2, (t - b) / 2, (l + r) / 2, (b + t) / 2
    psi = lambda k: ((q(m - k * w) * pi / 2).lower(), (q(m + k * w) * pi / 2).upper())
    phi = lambda k: ((q(n - k * h) * pi).lower(), (q(n + k * h) * pi).upper())
    wide = F(5, 4)
    return (
        ((*psi(wide), (q(w * F(3, 4)) * pi / 2).upper()), (*phi(1), ZERO)),
        ((*psi(1), ZERO), (*phi(wide), (q(h * F(3, 4)) * pi).upper())),
    )


def halves(cell):
    l, r, b, t = cell
    if r - l >= t - b:
        m = (l + r) / 2
        return (l, m, b, t), (m, r, b, t)
    m = (b + t) / 2
    return (l, r, b, m), (l, r, m, t)


def partition(p, tick=lambda: None):
    """Deterministic certified partition, starting from 8 x 8."""
    ctx.prec = CERT
    c, qx, qy, y, z = locate(p)
    Y, Z2 = y * y, z * z
    axis = p[0] == "axis"
    N = dict(qx=box(qx), qy=box(qy), Y=box(Y), Yi=box(1 / Y), Z=box(Z2), Zi=box(1 / Z2))
    N.update(h=None if axis else (2 * qx * qy).lower(), d=(1 / Y - 1).upper())
    n = 8
    todo = [("%02d" % (n * i + j), (F(i, n), F(i + 1, n), F(j, n), F(j + 1, n))) for i in range(n) for j in range(n)][::-1]
    items, done = [], 0
    while todo:
        tick()
        path, cell = todo.pop()
        found = [certify(N, *b) for b in boxes_of(cell)]
        why = "".join(r if isinstance(r, str) else "-" for r in found)
        if why == "--":
            M = [short(r[0], True) for r in found]
            total = value(M[0]) + value(M[1])
            m = next((m for m in ORDER if 4 * PI2 * total <= QUAD * 4**m), None)
            if m:
                items.append([path, m, M, [[short(v, False) for v in r[1]] for r in found]])
                done += 1
                continue
            why = "degree"
        items.append([path, why])
        if done + len(todo) + 2 > MAX_LEAVES:
            raise Undecided("leaf limit")
        lo, hi = halves(cell)
        todo += [(path + "1", hi), (path + "0", lo)]
    return items


def cell_of(path):
    k = int(path[:2])
    cell = F(k // 8, 8), F(k // 8 + 1, 8), F(k % 8, 8), F(k % 8 + 1, 8)
    for b in path[2:]:
        cell = halves(cell)[int(b)]
    return cell


# ---------------------------------------------------------------- real integration
@lru_cache(None)
def scalar(prec):
    """f = arccos^2 and three derivatives in u = 1 - g, with the tail 4 (d/du)^j [(u/2)^(N+1)/(1 - u/2)] at u = 1."""
    need(ctx.prec == prec, "precision")
    n = TERMS[prec]
    a = [fmpq(0), fmpq(2)]
    for k in range(1, n):
        a.append(a[k] * fmpq(k * k, (k + 1) * (2 * k + 1)))
    tail, out, poly = [1, 0, 0, 0], [], arb_poly(a)
    # derivatives of u^(n+1) (falling products) against those of 1/(1-u/2), which are 2 k! at u = 1
    fall = [1, n + 1, (n + 1) * n, (n + 1) * n * (n - 1)]
    fact, pas = (1, 1, 2, 6), ((1,), (1, 1), (1, 2, 1), (1, 3, 3, 1))
    for j in range(4):
        t = sum(pas[j][k] * fall[k] * fact[j - k] for k in range(j + 1))
        out.append((poly, arb(0, arb(t) * arb(2) ** (2 - n))))
        poly = poly.derivative()
    return out


@lru_cache(None)
def gauss(m, prec):
    need(ctx.prec == prec, "precision")
    rows = [arb.legendre_p_root(m, k, weight=True) for k in range(m)]
    need(all(-1 < x < 1 and w > 0 for x, w in rows) and all(a[0] > b[0] for a, b in zip(rows, rows[1:])), "Gauss rule")
    return rows


def integral(p, cell, m, prec):
    """Tensor Gauss rule on one cell; sines and cosines once per row and column."""
    c, qx, qy, y, z = locate(p)
    Y, Z2, pi = y * y, z * z, arb.pi()
    Yi, Zi = 1 / Y, 1 / Z2
    (P0, e0), (P1, e1), (P2, e2), (P3, e3) = scalar(prec)
    unit = arb(0.5) + arb(0, arb(0.5))
    l, r, b, t = cell
    rows = gauss(m, prec)
    cols = []
    for x, w in rows:
        sf, cf = ((q((b + t) / 2) + q((t - b) / 2) * x) * pi).sin_cos()
        cols.append((cf, sf * sf, w))
    axis = p[0] == "axis"
    if axis:
        a0, a1, b0, b1, m0 = (ONE, Y, ONE, Yi, ONE) if p[3] == 1 else (Y, ONE, Yi, ONE, Yi)
        jump = 4 * p[3] * (Yi - 1)  # 2 c d J, and J is twice the second coefficient
    total = arb(0)
    for x, w in rows:
        s, cp = ((q((l + r) / 2) + q((r - l) / 2) * x) * pi / 2).sin_cos()
        ss = s * s
        s2, c2 = 2 * s * cp, 1 - 2 * ss
        ka, kb = cp * cp * Z2, s2 * s2 * Zi
        row = arb(0)
        if axis:
            for cf, f2, wf in cols:
                v1, u1 = cp * cf, s2 * cf
                v2, uu = v1 * v1, u1 * u1
                A, B = a0 * ss + a1 * v2 + ka * f2, b0 * c2 * c2 + b1 * uu + kb * f2
                ia, ib = 1 / A, 1 / B
                g = (s * (ia * ib).sqrt()).intersection(unit)
                u = 1 - g
                f = P0(u) + e0, -(P1(u) + e1), P2(u) + e2, -(P3(u) + e3)
                M = c2 * m0
                one = series(-1, (Y * (ss - v2) / 2, (uu - c2 * c2) / 2, -c2 / 2), (ia, ib), M, ss * ia, g, f)
                two = series(-1, (Y * s * v1, c2 * u1, u1 / 2), (ia, ib), M, ss * ia, g, f)
                row += wf * (jump * two[2] - 2 * one[1])
        else:
            sx, sy, cx, cy = s * qx, s * qy, cp * qx, cp * qy
            ux, uy, dx, dy = c2 * qx, c2 * qy, s2 * qx, s2 * qy
            for cf, f2, wf in cols:
                nx, ny, X, V = -sx - cy * cf, cx * cf - sy, ux - dy * cf, uy + dx * cf
                ia = 1 / (nx * nx + Y * ny * ny + ka * f2)
                ib = 1 / (X * X + Yi * V * V + kb * f2)
                g = (s * (ia * ib).sqrt()).intersection(unit)
                u = 1 - g
                f1 = -(P1(u) + e1)
                G, dot, XV, wa = -g * f1, -g * (f1 + g * (P2(u) + e2)), X * V, Y * nx * ny * ia
                row += wf * (
                    (dot + G) * (qx * X + Yi * qy * V) * (wa - XV * ib)
                    + ss * ia * (2 * G + dot) * wa
                    - g * g * dot * XV
                    + (G - P0(u) - e0) * (X * qy + V * qx)
                )
        total += w * s2 * row
    # area element pi^2/2 dA, Gauss weights on [-1,1]^2 (factor 1/4), weight sin(2 psi)/pi
    total = total * q((r - l) * (t - b)) * pi / 8
    return total if axis else total / (2 * qx * qy)


def outward(x):
    need(x.is_finite(), "non-finite value")
    y = x * UNIT
    return [int(y.lower().floor().unique_fmpz()), int(y.upper().ceil().unique_fmpz())]


def point(p, tick=lambda: None):
    """Record of one point: partition, certificates, cell intervals, total, centre."""
    items = partition(p, tick)
    for prec in REAL:
        ctx.prec = prec
        out, lo, hi, err = [], 0, 0, 0
        for it in items:
            if len(it) == 2:
                out.append(it)
                continue
            path, m, M, cert = it
            tick()
            cell = cell_of(path)
            a, b = outward(integral(p, cell, m, prec))
            area = (cell[1] - cell[0]) * (cell[3] - cell[2])
            e = 4 * PI2 * area * (value(M[0]) + value(M[1])) * UNIT / 4**m
            err += -((-e.numerator) // e.denominator)
            lo, hi = lo + a, hi + b
            out.append([path, m, M, cert, a, b - a])
        lo, hi = lo - err, hi + err
        mid = (lo + hi) // 2
        if max(hi - mid, mid - lo) <= RADIUS * UNIT:
            need(err <= QUAD * UNIT, "angular remainder")
            return dict(point=list(p), prec=prec, cells=out, err=err, lo=lo, hi=hi, mid=mid)
    raise Undecided("radius at 256 bit")
