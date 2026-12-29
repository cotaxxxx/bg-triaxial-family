"""Small deterministic checks in d=3. Run with Python 3, NumPy and SciPy."""
from functools import lru_cache
from math import log, sqrt

import numpy as np
from scipy.special import roots_legendre


@lru_cache(None)
def mesh(n):
    nodes, weights = roots_legendre(n)
    phi = 2 * np.pi * np.arange(2*n) / (2*n)
    return (nodes + 1)/2, weights/2, np.cos(phi), np.sin(phi)


def directions(t, n):
    """Polar axis is the first coordinate. t is the polar cosine."""
    _, _, c, s = mesh(n)
    r = np.sqrt((1-t)*(1+t))[:, None]
    return np.stack(np.broadcast_arrays(t[:, None], r*c, r*s), axis=-1)


def norm(v):
    return np.sqrt(np.sum(v*v, axis=-1))


def surface(L, q, n):
    y, w, _, _ = mesh(n)
    xi = directions(2*y-1, n)
    return w @ np.mean((1-xi @ q)*np.log(norm(L*(xi-q))), axis=1)


def ball(L, q, n):
    """Integrate along rays u=q+r v. No divergence identity used."""
    y, w, _, _ = mesh(n)
    a = np.linalg.norm(q)
    z = -q/a
    x = np.cross(z, np.eye(3)[np.argmin(abs(z))])
    x /= np.linalg.norm(x)
    frame = np.stack([z, x, np.cross(z, x)])
    if a > 1:
        b = sqrt(1-1/a**2)
        t = b+(1-b)*y*y
        wt = w*(1-b)*y
        h = a*y*np.sqrt((1-b)*(t+b))
        lo = a*t-h
    else:
        t, wt = 2*y-1, w
        h = np.sqrt(1-a*a+(a*t)**2)
        lo = np.zeros_like(t)
    hi = a*t+h
    avg_log = np.log(norm((directions(t, n) @ frame)*L)).mean(axis=1)

    def primitive(r):
        return r**3*(np.log(np.where(r > 0, r, 1))+avg_log-1/3)

    return wt @ (primitive(hi)-primitive(lo))


def angle(L, s, n):
    """Original signed angular integral with q=s e_1, including k<0."""
    y, w, _, _ = mesh(n)
    parts = [(2*y-1, w, 1-s*(2*y-1))]
    if s > 1:
        # t=1/s+delta*y**4 on each side. Compute k without cancellation.
        parts = [(1/s+delta*y**4, 2*w*abs(delta)*y**3, -s*delta*y**4)
                 for delta in (-1-1/s, 1-1/s)]
    total = 0.
    for t, wt, k in parts:
        xi = directions(t, n)
        den = norm(xi/L)*norm((xi-[s, 0, 0])*L)
        total += wt @ (-k*np.log(abs(k[:, None])/den).mean(axis=1))
    return total


def normal(L, n):
    # Average over azimuth analytically, then integrate over 0 <= t <= 1.
    t, w, _, _ = mesh(n)
    h = (t/L[0])**2
    a, b = [np.sqrt(h+(1-t*t)/l**2) for l in L[1:]]
    return w @ np.log((a+b)/2)


def entropy(s):
    def primitive(k):
        return k*k*(log(abs(k))/2-1/4)
    return (primitive(1+s)-primitive(1-s))/(2*s)


def run(n):
    print(f'n={n}')
    for L in (np.array([1., 2., 3.]), np.array([1., sqrt(15/8), 2.])):
        print('L =', L)
        print('q                      D(surface)      B(ball)        D-B-1/3')
        for q in (np.array([.2, -.3, .4]), np.array([1.3, -.6, .8])):
            D, B = surface(L, q, n), ball(L, q, n)
            err = D-B-1/3
            print(f'{str(q):20s} {D:13.10f} {B:13.10f} {err:+.2e}')
            assert abs(err) < 1e-10
        N = normal(L, n)
        print('i s       F(angle)        F-(B+1/3-E+N)')
        for i in range(3):
            P = np.roll(L, -i)
            for s in (.5, 2.):
                F = angle(P, s, n)
                err = F-(ball(P, np.array([s, 0., 0.]), n)+1/3-entropy(s)+N)
                print(f'{i+1} {s:.1f} {F:16.11f} {err:+.2e}')
                assert abs(err) < 1e-10
        print('i       C_i          c_i          s^2(F-C_i) for s=16,32,64,128')
        for i in range(3):
            P = np.roll(L, -i)
            C = log(P[0])+N+1/3
            c = (3*(P @ P)/P[0]**2-11)/30
            vals = [s*s*(angle(P, s, n)-C) for s in (16., 32., 64., 128.)]
            print(f'{i+1} {C:13.10f} {c:12.8f}', *(f'{v:12.8f}' for v in vals))
            assert abs(vals[-1]-c) < 2e-4
            assert abs((4*vals[-1]-vals[-2])/3-c) < 2e-6


if __name__ == '__main__':
    for order in (96, 192):
        run(order)
