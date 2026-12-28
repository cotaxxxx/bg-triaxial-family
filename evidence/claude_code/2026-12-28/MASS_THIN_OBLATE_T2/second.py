"""Path B, independent of path A.  Design (5) in its own variable x = |xi_3|, no pairing of points:

    int_0^1 t^2 Q(Ht) [4 lam^2 - 1 + 5 delta x^2] dx,   t^2 = x^2 (1-x^2),   which is the same P.

Standard library only: outward fixed-point intervals on integers, no Arb, no Gauss rule, no shared code.
On a dyadic box with centre m and half-width r the integrand is expanded in s = (x-m)/r to 64 terms.
The integrand is analytic in the disc |s| <= 4 as soon as Re z >= -1/2 there (z = H^2 t^2), and the tail
is bounded by Cauchy's estimate.  Boxes are halved until this holds.
"""
from fractions import Fraction as Fr
from math import isqrt
import config as C

B = C.FIX_BITS
ONE = 1 << B


def iv(x):
    n, d = x.numerator << B, x.denominator
    return (n // d, -((-n) // d))


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def mul(a, b):
    p = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(p) >> B, -((-max(p)) >> B))


def scale(a, k):
    return (a[0] * k, a[1] * k) if k >= 0 else (a[1] * k, a[0] * k)


def over(a, k):
    """divide by a positive integer"""
    return (a[0] // k, -((-a[1]) // k))


def inv(a):
    if a[0] <= 0:
        raise ArithmeticError("division by an interval that is not positive")
    n = 1 << (2 * B)
    return (n // a[1], -((-n) // a[0]))


def root(a):
    if a[0] < 0:
        raise ArithmeticError("root of a negative number")
    return (isqrt(a[0] << B), isqrt(a[1] << B) + 1)


def atan(y):
    """y >= 0: eight halvings of the angle, then the alternating series with its next term as the bound"""
    one = (ONE, ONE)
    for _ in range(8):
        y = mul(y, inv(add(one, root(add(one, mul(y, y))))))
    y2, p, s, k = mul(y, y), y, (0, 0), 0
    if y2[1] * 16 > ONE:
        raise ArithmeticError("arctan reduction")
    while p[1] > 1 and k < 400:
        term = over(p, 2 * k + 1)
        s = add(s, term) if k % 2 == 0 else sub(s, term)
        p, k = mul(p, y2), k + 1
    s = (s[0] - p[1], s[1] + p[1])
    return scale(s, 256)


def conv(a, b, k):
    s = (0, 0)
    for i in range(max(0, k - len(b) + 1), min(k, len(a) - 1) + 1):
        s = add(s, mul(a[i], b[k - i]))
    return s


def tail_bound(lam, a, w):
    """bound of the integrand on |s| <= 4, or None when the disc is not admissible (exact rationals)"""
    d = 1 - lam * lam
    m, R = a + w / 2, 2 * w
    top = max((m + R) ** 2, (m - R) ** 2)
    low = (0 if m - R <= 0 <= m + R else min((m + R) ** 2, (m - R) ** 2)) - R * R
    rez = (d / lam) ** 2 * min(low * (1 - low), top * (1 - top))    # Re y(1-y) = a(1-a) + b^2, y = x^2
    if rez < Fr(-1, 2):
        return None
    c = min(Fr(1), 1 + rez)
    y = (m + R) ** 2
    return y * (1 + y) * (abs(4 * lam * lam - 1) + 5 * d * y) / (c * c)


def box(lam, a, w, M):
    """enclosure of the integral over [a, a+w] and its tail part"""
    N = C.TAYLOR
    d = 1 - lam * lam
    m, r = a + w / 2, w / 2
    y = [m * m, 2 * m * r, r * r]
    ts = [y[0] - y[0] ** 2, y[1] - 2 * y[0] * y[1], y[2] - 2 * y[0] * y[2] - y[1] ** 2, -2 * y[1] * y[2], -y[2] ** 2]
    br = [4 * lam * lam - 1 + 5 * d * y[0], 5 * d * y[1], 5 * d * y[2]]
    G = [sum((ts[i] * br[k - i] for i in range(5) if 0 <= k - i < 3), Fr(0)) for k in range(7)]
    G = [iv(g) for g in G]
    h2 = (d / lam) ** 2
    z = [iv(h2 * t) for t in ts]
    i0 = inv(add((ONE, ONE), z[0]))
    rho = [i0]                                        # 1/(1+z)
    q = root(z[0])
    psi = [mul(atan(q), inv(q))]                      # arctan(sqrt z)/sqrt z;  2 z psi' + z' psi = z'/(1+z)
    half = inv(scale(z[0], 2))
    for n in range(1, N):
        s, e = (0, 0), (0, 0)
        for j in range(1, min(4, n) + 1):
            s = add(s, mul(z[j], rho[n - j]))
            e = add(e, scale(mul(z[j], sub(rho[n - j], psi[n - j])), j))
            e = sub(e, scale(mul(z[j], psi[n - j]), 2 * (n - j)))
        rho.append(mul(scale(s, -1), i0))
        psi.append(over(mul(e, half), n))
    Q = [conv(psi, rho, k) for k in range(N)]
    s = (0, 0)
    for k in range(0, N, 2):
        s = add(s, over(scale(conv(G, Q, k), 2), k + 1))
    s = mul(s, iv(r))
    t = iv(w * M * Fr(4, 3) / 4**N)[1]                # sum_{k>=N} M 4^-k over |s|<=1, times the box length
    return (s[0] - t, s[1] + t), t


def enclose(lam):
    C.guard(lam)
    boxes, lo, hi = [], 0, 0
    todo = [(0, 0)]                                   # (k, j): box [k, k+1] / 2^j, left to right
    while todo:
        k, j = todo.pop()
        a, w = Fr(k, 2**j), Fr(1, 2**j)
        M = tail_bound(lam, a, w)
        if M is None:
            if j >= C.DEPTH:
                raise ArithmeticError("depth")
            todo += [(2 * k + 1, j + 1), (2 * k, j + 1)]
            continue
        s, t = box(lam, a, w, M)
        boxes.append([k, j, s[0], s[1], t])
        lo, hi = lo + s[0], hi + s[1]
    return {
        "path": "B", "lambda": [lam.numerator, lam.denominator], "bits": B,
        "boxes": boxes, "total": [[lo, -B], [hi, -B]],
    }
