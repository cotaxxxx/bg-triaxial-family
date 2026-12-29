"""Compare the one-dimensional integral with a boundary flux in 2D and 3D."""
from math import pi
import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre


def nodes(n):
    x, w = roots_legendre(n)
    return (x+1)/2, w/2


def formula(L, q, n):
    # x=y/(1+y), m is the upper support in x.
    d = len(q)
    r = L**2
    v, w = nodes(n)

    def residual(x):
        return 1-np.sum(q*q*r*x/(1-x+r*x))

    m = brentq(residual, 0., 1., xtol=1e-15) if q @ q > 1 else 1.
    x = m*(1-v**2)
    den = (1-x[:, None])+r*x[:, None]
    # Combine the two factors that vanish at the integration endpoints.
    base = (1-x)*np.maximum(0., 1-x*((q*q*r)/den).sum(axis=1))
    amplitude = 2*m*v*w*base**(d/2-1)/np.sqrt(np.prod(den, axis=1))
    return d/2*q*r*(amplitude @ (1/den))


def flux(L, q, n):
    # -d < xi log|L(xi-q)| >. Polar direction points to q.
    d = len(q)
    z = q/np.linalg.norm(q)
    v, w = nodes(n)
    if d == 2:
        a = np.array([-z[1], z[0]])
        theta = pi*v**3
        xi = (np.cos(theta)[:, None, None]*z
              + np.sin(theta)[:, None, None]*np.stack([a, -a]))
        wt = 3*v**2*w
    elif d == 3:
        a = np.cross(z, np.eye(3)[np.argmin(abs(z))])
        a /= np.linalg.norm(a)
        phi = 2*pi*np.arange(2*n)/(2*n)
        ring = np.cos(phi)[:, None]*a+np.sin(phi)[:, None]*np.cross(z, a)
        xi = ((1-2*v**4)[:, None, None]*z
              + (2*v**2*np.sqrt(1-v**4))[:, None, None]*ring)
        wt = 4*v**3*w
    else:
        raise ValueError('flux is implemented for d=2,3')
    return -d*wt @ (xi*np.log(np.linalg.norm(L*(xi-q), axis=2, keepdims=True))).mean(axis=1)


if __name__ == '__main__':
    for axes, points in [([1., 2.], [[.3, -.4], [.6, .8], [1.4, -.5]]),
                         ([1., 1.7, 3.], [[.2, -.3, .4], [2/3, -2/3, 1/3], [1.3, -.6, .8]])]:
        for point in points:
            L, q = np.array(axes), np.array(point)
            for n in [96, 192]:
                f, g = formula(L, q, n), flux(L, q, n)
                err = max(abs(f-g))
                print(point, n, np.round(f, 10), np.round(g, 10), '%.3g' % err)
                assert err < 1e-9
