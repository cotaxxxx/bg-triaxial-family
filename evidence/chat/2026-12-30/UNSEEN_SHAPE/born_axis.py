"""Slope of the angle energy on the axis (0,0,z) of |x|^p+|y|^p+|z|^p <= 1, divided by area/(3V); quadrature split at the ring h = 0.  p = inf is the cube.  python3 born_axis.py prints the table of the paper"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
def pieces(cuts, n):                              # Gauss points on each piece, squeezed to both ends (6th power)
    g, w = leggauss(n); v = (1 + g) / 2; X, W = [], []
    for a, b in zip(cuts, cuts[1:]):
        if b - a < 1e-300: continue
        d = (b - a) / 2 * v ** 6; wd = (b - a) / 2 * 6 * v ** 5 * w / 2; X += [a + d, b - d]; W += [wd, wd]
    return np.concatenate(X), np.concatenate(W)
def slope(z, p, n=64):
    g, w = leggauss(n); th = (g + 1) / 2 * np.pi / 4; cube = np.isinf(p); L2 = 1 / np.cos(th) ** 2 if cube else (np.cos(th) ** p + np.sin(th) ** p) ** (-2 / p); wt = w * L2; wt = wt / wt.sum()
    ring = 0. if cube or z <= 1 else -np.expm1(-np.log(z) / (1 - 1 / p))      # u = r^p on the ring where h = 0
    r, wr = pieces([0, ring ** (1 / p), 1] if ring else [0, 1], n); wr = wr * 2 * r
    if cube: t = np.ones_like(r); lg = np.full_like(r, np.log(abs(1 - z) / (1 + z)))
    else:
        l = np.log1p(-r ** p); t = np.exp(l / p); e = np.log(z) + (1 - 1 / p) * l; x = np.abs(np.expm1(e)); x[x == 0] = 1e-300; lg = np.log(x) - np.log1p(np.exp(e))
        if z == 1: k = r ** p < 1e-10; lg[k] = np.log((1 - 1 / p) / 2) + p * np.log(r[k])
    B = 1.5 * np.log1p(4 * z * t[:, None] / (r[:, None] ** 2 * L2 + (t[:, None] - z) ** 2)); return wr @ (lg + B @ wt)
def pair(p, n=64): return brentq(slope, .02, 1 - 1e-13, args=(p, n), xtol=1e-14), brentq(slope, 1 + 1e-13, 5, args=(p, n), xtol=1e-14)
if __name__ == "__main__":
    for n in (48, 96): print(n, "p* =", brentq(lambda p: slope(1., p, n), 5, 5.6, xtol=1e-13), *["\n   p %s inside %.11f outside %.11f" % (p, *pair(p, n)) for p in (5.5, 6, 8, 20, np.inf)])
    for p in (3, 5, 6, 8): s = slope(1., p, 200); print("p", p, "outside/inside", *["%.5f" % ((slope(1 + e, p, 200) - s) / (slope(1 - e, p, 200) - s)) for e in (1e-3, 1e-5, 1e-7)], "cos(2pi/p) = %.5f" % np.cos(2 * np.pi / p))
