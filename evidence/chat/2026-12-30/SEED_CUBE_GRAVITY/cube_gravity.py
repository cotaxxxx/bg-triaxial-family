"""Angle energy plus s times the body's own gravity on the face axis of |x|^p+|y|^p+|z|^p <= 1 (uniform density).  Gravity is scaled so that its pull at the middle of the face is 1.  Floating point.  python3 cube_gravity.py"""
import numpy as np
from math import gamma
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from born_axis import slope, pieces
def scale(p): return 1 / 6 if np.isinf(p) else 4 * gamma(1 + 1 / p) ** 2 / gamma(1 + 2 / p) / (24 * gamma(1 + 1 / p) ** 3 / gamma(1 + 3 / p))
def pull(z, p, n=96):                             # gravity along the axis, the integral over the height done by hand
    g, w = leggauss(n); th = (g + 1) / 2 * np.pi / 4; L2 = 1 / np.cos(th) ** 2 if np.isinf(p) else (np.cos(th) ** p + np.sin(th) ** p) ** (-2 / p); wt = w * L2; wt /= wt.sum()
    r, wr = pieces([0, 1], n); wr = wr * 2 * r; t = np.ones_like(r) if np.isinf(p) else np.exp(np.log1p(-r ** p) / p); R = r[:, None] ** 2 * L2
    return wr @ ((1 / np.sqrt(R + (t[:, None] - z) ** 2) - 1 / np.sqrt(R + (t[:, None] + z) ** 2)) @ wt)
def total(z, p, s): return slope(z, p, 96) * scale(p) + s * pull(z, p) / pull(1., p)
def near(p, s):                                   # distances from the face, inner and outer (None if there is no such point)
    e = np.geomspace(1e-13, .9, 160); out = []
    for sg in (-1, 1):
        E = e if sg < 0 else np.r_[e, np.geomspace(1, 200, 50)]; v = [total(1 + sg * x, p, s) for x in E]; k = [brentq(lambda x: total(1 + sg * x, p, s), a, b, xtol=1e-16, rtol=1e-12) for a, b, c, d in zip(E, E[1:], v, v[1:]) if c * d < 0]; out.append(k)
    return out
if __name__ == "__main__":
    print("check: pull of the cube far away * z^2 / (volume/area=2):", pull(50., np.inf) * 2500 / 2, " ball, surface:", pull(1., 2.), "exact", 4 / 3)
    for p in (np.inf, 8.):
        if p < 99: print("p", p, "slope at the surface without gravity", slope(1., p, 96) * scale(p))
        for s in ((-.4, -.3, -.2, -.1, 0, .05, .1, .2, .3, .5, 1, 2, 3) if np.isinf(p) else (-.1, 0, .05, .1, .15, .2, .22, .225, .23, .25)): print("p", p, "gravity", s, "distance inside", ["%.6g" % x for x in near(p, s)[0]], "outside", ["%.6g" % x for x in near(p, s)[1]], flush=True)
