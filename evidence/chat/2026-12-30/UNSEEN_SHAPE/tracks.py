"""Paths of the two balance points on the face axis of |x|^p+|y|^p+|z|^p <= 1, from the birth to the cube: height (surface = 1) and value minus the value at the centre.  Floating point.  python3 tracks.py > tracks.csv"""
import numpy as np
from math import gamma
from numpy.polynomial.legendre import leggauss
from born_axis import slope, pair
def scale(p): return 4 / 24 if np.isinf(p) else 4 * gamma(1 + 1 / p) ** 2 / gamma(1 + 2 / p) / (24 * gamma(1 + 1 / p) ** 3 / gamma(1 + 3 / p))
def value(p, z, n=12):                            # the slope added up from the centre to z, cuts crowded at the surface
    g, w = leggauss(n); s = np.geomspace(1e-7, .06, 22); c = np.unique(np.r_[np.linspace(0, .94, 48), 1 - s, 1, 1 + s, np.linspace(1.06, 1.4, 16), z]); c = c[c <= z]
    return scale(p) * sum((b - a) / 2 * sum(v * slope(a + (b - a) * (1 + x) / 2, p) for x, v in zip(g, w)) for a, b in zip(c, c[1:]))
if __name__ == "__main__":
    ps = 5.2634310288; print("p,inside_height,inside_value,outside_height,outside_value"); v = value(ps, 1.); print("%.10f,1,%.6f,1,%.6f" % (ps, v, v))
    for p in (5.35, 5.5, 5.75, 6, 6.5, 7, 8, 10, 12, 14, 17, 20, 30, 50, 100, 300, np.inf):
        a, b = pair(p); print("%s,%.8f,%.6f,%.8f,%.6f" % ("inf" if np.isinf(p) else p, a, value(p, a), b, value(p, b)), flush=True)
