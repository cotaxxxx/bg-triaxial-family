"""Angle energy of the cube [-1,1]^3 plus a uniform downward pull s (total = F + s z): stationary points on the vertical axis.  Floating point.  python3 cube_downward.py"""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from born_axis import slope
f = lambda z: slope(z, np.inf, 48) / 6           # slope for z > 0; it is odd in z
def points(s):                                    # heights z of all zeros of f(z) + s
    e = np.geomspace(1e-9, .06, 60); g = np.unique(np.r_[np.linspace(1e-4, .94, 60), 1 - e, 1 + e, np.geomspace(1.06, 3000, 160)]); v = np.array([f(z) for z in g]); up = [brentq(lambda z: f(z) + s, a, b) for a, b, c, d in zip(g, g[1:], v + s, v[1:] + s) if c * d < 0 and not (a < 1 < b)]
    lo = [-brentq(lambda z: f(z) - s, a, b) for a, b, c, d in zip(g, g[1:], v - s, v[1:] - s) if c * d < 0 and not (a < 1 < b)]; return sorted(up + lo)
if __name__ == "__main__":
    a = minimize_scalar(lambda z: -f(z), bounds=(.05, .9), method="bounded", options=dict(xatol=1e-10)); b = minimize_scalar(lambda z: -f(z), bounds=(1.1, 20), method="bounded", options=dict(xatol=1e-10))
    print("below, inside : steepest rise %.8f at height -%.6f" % (-a.fun, a.x)); print("below, outside: steepest rise %.8f at height -%.6f" % (-b.fun, b.x)); print("slope at the centre per unit height", f(1e-4) / 1e-4)
    for s in (0, .02, .05, .08, .1, .12, .13, .14, .15, .16, .17, .18, .2, .3, .5, 1): print("s", s, [round(z, 6) for z in points(s)], flush=True)
