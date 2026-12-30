"""Balance points on the axis for round-to-flat-topped families: kind "box" |x|^p+|y|^p+|z/c|^p <= 1, kind "can" (x^2+y^2)^(p/2)+|z/c|^p <= 1.  Height in units of c (surface = 1).  python3 other_shapes.py"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from born_axis import pieces
def slope(z, p, kind, c, n=64):
    g, w = leggauss(n); th = (g + 1) / 2 * np.pi / 4; cube = np.isinf(p)
    L2 = np.ones(n) if kind == "can" else (1 / np.cos(th) ** 2 if cube else (np.cos(th) ** p + np.sin(th) ** p) ** (-2 / p)); wt = w * L2; wt = wt / wt.sum(); L2 = L2 / c ** 2
    ring = 0. if cube or z <= 1 else -np.expm1(-np.log(z) / (1 - 1 / p)); r, wr = pieces([0, ring ** (1 / p), 1] if ring else [0, 1], n); wr = wr * 2 * r
    if cube: t = np.ones_like(r); lg = np.full_like(r, np.log(abs(1 - z) / (1 + z)))
    else:
        l = np.log1p(-r ** p); t = np.exp(l / p); e = np.log(z) + (1 - 1 / p) * l; x = np.abs(np.expm1(e)); x[x == 0] = 1e-300; lg = np.log(x) - np.log1p(np.exp(e))
        if z == 1: k = r ** p < 1e-10; lg[k] = np.log((1 - 1 / p) / 2) + p * np.log(r[k])
    B = 1.5 * np.log1p(4 * z * t[:, None] / (r[:, None] ** 2 * L2 + (t[:, None] - z) ** 2)); return wr @ (lg + B @ wt)
def zeros(p, kind, c):
    s = np.r_[np.linspace(.03, .97, 48), 1 - np.geomspace(.025, 1e-9, 40), 1 + np.geomspace(1e-9, .3, 50), np.geomspace(1.32, 60, 40)]; v = [slope(z, p, kind, c) for z in s]
    return [round(brentq(slope, a, b, args=(p, kind, c)), 5) for a, b, x, y in zip(s, s[1:], v, v[1:]) if x * y < 0]
if __name__ == "__main__":
    for kind in ("box", "can"):
        for c in (.6, .8, 1., 1.5, 2.5):
            ps = np.r_[np.linspace(2, 8, 61), np.geomspace(8.2, 400, 40)]; v = [slope(1., p, kind, c) for p in ps]
            roots = [brentq(lambda p: slope(1., p, kind, c), a, b) for a, b, x, y in zip(ps, ps[1:], v, v[1:]) if x * y < 0]
            print(kind, "height/width", c, "| surface slope zero at p =", np.round(roots, 4), "| just before, after:", [(zeros(q - .05, kind, c), zeros(q + .05, kind, c)) for q in roots], "| end shape:", zeros(np.inf, kind, c), flush=True)
