"""3D axial checks. Run with Python 3, NumPy and SciPy."""
from math import sqrt, atanh
from functools import lru_cache

import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre


@lru_cache(None)
def rule(n):
    x, w = roots_legendre(n)
    v = (x+1)/2
    return (1-v)*(1+v), w*v


def direct(a, b, s, n=384):
    """D from ball slices (angular average of the logarithm), E explicit.
    Returns f'/s at s=0 by limit, s*f' elsewhere.
    """
    x, w = rule(n)
    if s == 0:
        return 1.5*np.sum(w*np.sqrt(1-x)/np.sqrt(
            (1-x+a*x)*(1-x+b*x)))-1/3
    # Integrate r dr over transverse disk, using z=sqrt(1-r^2).
    # Cluster near both z=0 and z=1 by using z=sin(pi*x/2).
    z = np.sin(np.pi*x/2)
    c = np.cos(np.pi*x/2)

    def logmean(h):
        return np.log((np.hypot(h, sqrt(a)*c)+np.hypot(h, sqrt(b)*c))/2)

    d = 1.5*np.sum(w*z*c*(np.pi/2)*(logmean(s+z)-logmean(s-z)))
    e = .5 if s == 1 else .5+(s*s-1)/(2*s)*atanh(min(s,1/s))
    return s*d-e


def scaled(a, b, s, n=192):
    """f'/s for 0<=s<=1, s^3 f' for s>=1. Broadcast in a, b, s."""
    x, w = rule(n)
    s = np.asarray(s, dtype=float)[..., None]
    a = np.asarray(a)[..., None]
    b = np.asarray(b)[..., None]
    t = x/np.maximum(1., s*s)
    u = 1-t
    p = np.sqrt((u+a*t)*(u+b*t))
    g = ((a+b)*u+a*b*t)/(p*(p+u))
    factor = np.sqrt((1-x*np.minimum(1., s*s))/u)
    delta = 4/3-g
    return 1.5*np.sum(w*factor*delta*np.where(s <= 1, t, x), axis=-1)


def root(a, b):
    return brentq(lambda s: scaled(a, b, s, 384), 0, 100)


def thresholds():
    for name, shape, limit in [('oblate', lambda r: (r*r, r*r), sqrt(4/3)),
                               ('prolate', lambda r: (1., r*r), sqrt(5/3))]:
        for s in [0., 1., 2.]:
            vals = [brentq(lambda r: func(*shape(r), s, n), 1., 30.)
                    for func, n in [(direct, 384), (scaled, 192), (scaled, 384)]]
            print(name, s, *[f'{r:.10f}' for r in vals])
            assert np.ptp(vals) < 2e-8
        print(name, 'infty', f'{limit:.10f}')
    for a, b in [(2., 2.), (1.8, 2.05), (1.95, 2.2)]:
        s = root(a, b)
        print('mixed', a, b, f'{s:.10f}', 'kappa', scaled(a, b, 0.))
        assert abs(direct(a, b, s)) < 1e-9


def scan(n):
    grid = np.geomspace(.01, 400., 81)
    a, b = grid[np.array(np.triu_indices(grid.size))]
    s = np.unique(np.r_[np.geomspace(.01, 300., 501), 1.,
                        1.-10.**np.arange(-8., 0.), 1.+10.**np.arange(-8., 0.)])
    result = []
    for start in range(0, len(a), 16):
        sl = slice(start, start+16)
        result.append(scaled(a[sl,None], b[sl,None], s[None,:], n))
    vals = np.vstack(result)
    assert np.isfinite(vals).all()
    signs = np.sign(vals)
    flips = []
    for i, row in enumerate(signs):
        nz = row[row != 0]
        count = np.count_nonzero(np.diff(nz))
        flips.append(count)
        if count > 1 or np.any(np.diff(nz) > 0):
            print('candidate', a[i], b[i], s[:-1][np.diff(row) != 0])
    print('order', n, 'shape x s', vals.shape, 'flips', np.bincount(flips),
          'min absolute scaled value', np.min(abs(vals)))
    return vals


if __name__ == '__main__':
    thresholds()
    low, high = scan(64), scan(128)
    print('sign disagreements', np.sum(np.sign(low) != np.sign(high)))
    print('max scaled discrepancy', np.max(abs(high-low)))
