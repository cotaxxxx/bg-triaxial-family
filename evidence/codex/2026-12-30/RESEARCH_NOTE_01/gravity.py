"""Research note 01. Run with python gravity.py (NumPy, SciPy)."""
from functools import lru_cache
from math import sqrt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import roots_legendre, hyp2f1

W = (4 / 3) / 1.3**3
SHAPES = (-0.6, -0.3, 0, 0.5, 1, 2, 4)


def crossing(h):
    return brentq(lambda a: h(a) - W, 1, 12, xtol=1e-13)


def integral(fun):
    return quad(fun, 0, 1, epsabs=2e-13, epsrel=2e-13)[0]


def ell(r, s, p, d, deriv=False):
    # t = a/sqrt(a^2+u), rescaled to [0,1].
    top = 1 / max(1, s)
    def integrand(v):
        t = top * v
        den = 1 - t*t + (t/r)**2
        rho = 1 + d*((s*t)**2 - 0.6)
        weight = -2*p*(1-t*t)/den if deriv else 1
        return 4 * top * t*t * rho * weight / (r*r*den)**p
    return integral(integrand)


def moment(r, s, p, d):
    # Alternative evaluation using the two moments.
    u = 1/max(1, s)
    def j(k):
        b = (k+1)/2
        return u**(k+1)*hyp2f1(p, b, b+1, (1-r**-2)*u*u)/(k+1)
    return 4*r**(-2*p)*((1-0.6*d)*j(2) + d*s*s*j(4))


def fmax(n):
    return 1 if n <= 1 else (n+1)**2/(4*n)


@lru_cache(None)
def rule(order):
    x, w = roots_legendre(order)
    return (x+1)/2, w/2


def disk(a, s, n, order=96):
    """Signed h, split at y=s. Cluster nodes at both ends of each piece."""
    b = a**-2 / fmax(n)
    s = np.atleast_1d(s)[:, None]
    middle = np.minimum(1., s)
    u, w = rule(order)
    denom = u**4 + (1-u)**4
    t = u**4/denom
    other = (1-u)**4/denom
    weights = w*4*u**3*(1-u)**3/denom**2
    value = np.zeros(len(s))
    for left, right in [(0., middle), (middle, 1.)]:
        width = right-left
        y = left + width*t
        # Compute 1-y and s-y without cancellation at the tip.
        one_y = (1-right)+width*other
        v = b*one_y*(1+y)*(1+n*y*y)
        minus = np.hypot((s-right)+width*other, np.sqrt(v))
        plus = np.hypot(s+y, np.sqrt(v))
        den = minus*plus*(minus+plus)
        value += np.sum(weights*width*8*b*y*y*(1-n+2*n*y*y) /
                        np.where(width == 0, 1, den), axis=1)
    return value[0] if value.size == 1 else value


def tip(a, n):
    # Original disk force at s=1, with y=1-2u^2.
    b = a**-2/fmax(n)
    def terms(u):
        y = 1-2*u*u
        z = b*(1+y)*(1+n*y*y)
        t = 2*u*u+z
        return (8*u*(1-sqrt(2)*u/sqrt(t)),
                -4*sqrt(2)*z/t**1.5, -8*sqrt(2)*u*u*z/t**1.5)
    h, slope, ha = [integral(lambda u: terms(u)[k]) for k in range(3)]
    return h, slope-h, ha


def centre(a, n):
    b = a**-2 / fmax(n)
    def field(y):
        v = b*(1-y*y)*(1+n*y*y)
        return v/(y*y+v)**1.5
    return 4 - 4*integral(field)


def speeds(hlog, inside, jump):
    outside = inside-jump
    return (-hlog/inside if inside else None, -hlog/outside)


def check_slopes(fun, a, speeds_pair):
    # Independently estimate ds/dlog(aspect) along the two root branches.
    for sign, target in zip((-1, 1), speeds_pair):
        if target is None:
            continue
        step = sign * 1e-4
        def estimate(t):
            return t/np.log(crossing(lambda x: fun(x, 1+t))/a)
        val = 2*estimate(step/2)-estimate(step)
        assert abs(val-target) < 3e-5, (val, target)


def scan(n, order):
    # Trace the interior branch in reverse (solve for aspect at fixed s).
    s = np.linspace(0, 1, 501)
    a = np.r_[np.linspace(0.8, 3, 221), np.geomspace(3, 180, 101)[1:]]
    values = np.array([disk(r, s, n, order) for r in a])
    assert np.all(values[0] > W) and np.all(values[-1] < W)
    assert np.all(np.count_nonzero(np.diff(values > W, axis=0), axis=0) == 1)
    lo = np.full((len(s), 1), 0.8)
    hi = np.full_like(lo, 3.)
    for _ in range(38):
        mid = (lo + hi)/2
        high = (disk(mid, s, n, order) > W)[:, None]
        lo = np.where(high, mid, lo)
        hi = np.where(high, hi, mid)
    branch = ((lo+hi)/2).ravel()
    if n:
        assert np.all(np.diff(branch)*n > 0)
    else:
        assert np.ptp(branch) < 1e-9
    return branch, values


def main():
    print("omega^2", W)
    print("family d surface centre h_logR h_s_in h_s_out ds_in ds_out")
    for p, name in [(0.5, "flat"), (1, "long")]:
        for d in [-0.5, 0, 0.5]:
            fun = lambda r, s: ell(r, s, p, d)
            a, c = [crossing(lambda r: fun(r, s)) for s in (1, 0)]
            for r in (1, a, c):
                for s in (0, .4, 1, 1.3):
                    assert abs(fun(r, s) - moment(r, s, p, d)) < 1e-12
            hr = ell(a, 1, p, d, True)
            hs = 2*(fun(a, 1)-fun(a, 0))
            jump = 4*(1+.4*d)
            sp = speeds(hr, hs, jump)
            check_slopes(fun, a, sp)
            print(name, d, a, c, hr, hs, hs-jump, *sp)
    print("n surface centre h_logA h_s_in h_s_out ds_in ds_out")
    for n in SHAPES:
        a = crossing(lambda r: tip(r, n)[0])
        c = crossing(lambda r: centre(r, n))
        _, out, ha = tip(a, n)
        inside = out+4 if n else 0.
        sp = speeds(ha, inside, 4)
        check_slopes(lambda r, s: disk(r, s, n, 192), a, sp)
        print(n, a, c, ha, inside, out, *sp)
        path, grid = scan(n, 64)
        path2, grid2 = scan(n, 128)
        print("  max diff for grid, path, independent endpoints:",
              np.max(abs(grid-grid2)), np.max(abs(path-path2)),
              max(abs(path2[0]-c), abs(path2[-1]-a)))
        assert max(abs(path2[0]-c), abs(path2[-1]-a)) < 1e-9
    print("signed h, n=4 A=3 s=0:", centre(3, 4))


if __name__ == "__main__":
    main()
