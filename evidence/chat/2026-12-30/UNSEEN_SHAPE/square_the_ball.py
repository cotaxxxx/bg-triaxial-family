"""Ball turned into a cube, x^p + y^p + z^p = 1: stationary points of the angle energy on the axis through a face centre.  Floating point.  python3 square_the_ball.py"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
def nodes(n):
    br = np.unique(np.r_[0, 2. ** -np.arange(26, 0, -1), 1 - 2. ** -np.arange(2, 13.), 1]); g, w = leggauss(n)
    return np.concatenate([(b - a) / 2 * g + (a + b) / 2 for a, b in zip(br, br[1:])]), np.concatenate([(b - a) / 2 * w for a, b in zip(br, br[1:])])
def body(p, n=8):                                # surface points and vector area elements, the octant symmetry in x, y used
    x, w = nodes(n); A, B = np.meshgrid(x, x, indexing="ij"); W = np.outer(w, w) * 4; r = (1 + A ** p + B ** p) ** (-1 / p); X, N = [], []
    for s in (1, -1):
        for P, c in ((np.stack([r * A, r * B, s * r], -1), 1), (np.stack([r, r * A, s * r * B], -1), 2)):
            X.append(P.reshape(-1, 3)); N.append((c * (r ** 3 * W)[..., None] * np.sign(P) * np.abs(P) ** (p - 1)).reshape(-1, 3))
    X, N = np.concatenate(X), np.concatenate(N); dS = np.linalg.norm(N, axis=1); k = dS > 0; return X[k], N[k], dS[k]
def slope(z, B):                                 # dF/dz at (0, 0, z)
    X, N, dS = B; V = np.sum(X * N) / 3; d = X - np.array([0, 0, z]); h = np.maximum(np.abs(np.sum(d * N, 1)) / dS, 1e-300)
    return np.sum(N[:, 2] * (np.log(h) / 3 - np.log(np.linalg.norm(d, axis=1)))) / V
def roots(p, n=12):
    B = body(p, n); s = np.r_[np.linspace(.05, .97, 24), 1 - np.geomspace(.02, 1e-6, 20), 1 + np.geomspace(1e-6, .25, 40), np.geomspace(1.3, 4, 8)]; v = [slope(z, B) for z in s]
    return [brentq(slope, a, b, args=(B,), xtol=1e-10) for a, b, c, d in zip(s, s[1:], v, v[1:]) if c * d < 0]
if __name__ == "__main__":
    print("birth on the surface: p =", brentq(lambda p: slope(1., body(p, 10)), 5, 5.6, xtol=1e-6))
    for p in (3, 4, 5, 5.5, 6, 8, 20, 80, 1000): print("p", p, "stationary points", np.round(roots(p), 5), flush=True)
    for p in (3, 3.5, 4, 4.5, 5, 6, 8): B = body(p, 16); s0 = slope(1., B); print("p", p, "change of slope, outside / inside, at distance 1e-4:", round((slope(1.0001, B) - s0) / (slope(.9999, B) - s0), 4), " cos(2 pi/p) =", round(np.cos(2 * np.pi / p), 4))
