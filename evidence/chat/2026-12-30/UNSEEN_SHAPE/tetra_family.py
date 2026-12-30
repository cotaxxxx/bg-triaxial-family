"""Ball (p = 2) to regular tetrahedron (p = inf): u_i = (3 n_i.x + 1)/4, body sum phi(u_i) <= 1, phi(u) = u^p for u > 0 and (s|u|)^p for u < 0, s = 1/2 + 1/p.
All bodies touch the four planes n_i.x = 1 at the points n_i, where the surface is flat to order p.  Balance points on the axis q = z n_1; z = 1 is the face centre, the corner of the tetrahedron is at z = -3.  python3 tetra_family.py"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
N = np.array([[0, 0, 1.], *[[2 * 2 ** .5 / 3 * np.cos(a), 2 * 2 ** .5 / 3 * np.sin(a), -1 / 3] for a in (0, 2 * np.pi / 3, 4 * np.pi / 3)]])
def body(d, p):                                   # radius and outward gradient in directions d
    s = .5 + 1 / p; A = d @ N.T
    def val(r):
        u = (3 * A * r[..., None] + 1) / 4; m = np.where(u > 0, u, -s * u); return u, m
    lo, hi = np.full(d.shape[:-1], .5), np.full(d.shape[:-1], 3.2)
    for _ in range(60):
        mid = (lo + hi) / 2; big = (val(mid)[1] ** p).sum(-1) > 1; hi = np.where(big, mid, hi); lo = np.where(big, lo, mid)
    r = (lo + hi) / 2; u, m = val(r); g = np.where(u > 0, 1, -s) * m ** (p - 1); return r, g @ N
def h_of(th, ph, z, p):
    d = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1); r, G = body(d, p); x = r[..., None] * d
    return d, r, G, x, ((x * G).sum(-1) - z * G[..., 2]) / np.linalg.norm(G, axis=-1)
def slope(z, p, n=12, m=20, nph=20):
    g, w = leggauss(nph); ph = (g + 1) / 2 * np.pi / 3; wph = w * np.pi / 6 * 6; g, w = leggauss(n); v = (1 + g) / 2; tot = vol = 0.
    grid = np.r_[1e-9, np.geomspace(1e-5, np.pi - 1e-9, 1)] if False else np.r_[1e-7, np.geomspace(1e-4, .1, 13), np.linspace(.15, np.pi - 1e-7, 60)]
    H = h_of(np.broadcast_to(grid[:, None], (len(grid), nph)), np.broadcast_to(ph, (len(grid), nph)), z, p)[4]
    for k in range(nph):
        cuts = []
        for i in np.nonzero(H[:-1, k] * H[1:, k] < 0)[0]:
            a, b, fa = grid[i], grid[i + 1], H[i, k]
            for _ in range(50):
                c = (a + b) / 2; fc = h_of(np.array([c]), ph[k:k + 1], z, p)[4][0]; a, b = (c, b) if fc * fa > 0 else (a, c)
            cuts.append((a + b) / 2)
        br = np.unique(np.r_[0, np.geomspace(1e-5, .1, 9), np.linspace(.1, np.pi, m), cuts]); T, W = [], []
        for a, b in zip(br, br[1:]): q = (b - a) / 2 * v ** 4; wq = (b - a) / 2 * 4 * v ** 3 * w / 2; T += [a + q, b - q]; W += [wq, wq]
        T, W = np.concatenate(T), np.concatenate(W); d, r, G, x, h = h_of(T, np.full_like(T, ph[k]), z, p); dw = W * np.sin(T) * wph[k] * r ** 2 / (G * d).sum(-1)
        dist = np.linalg.norm(x - np.array([0, 0, z]), axis=1); tot += (dw * G[:, 2] * (np.log(np.maximum(np.abs(h), 1e-300)) - 3 * np.log(np.maximum(dist, 1e-300)))).sum(); vol += (dw * (x * G).sum(-1)).sum() / 3
    return tot / (3 * vol), vol
def tetra(z, n=60):                               # the regular tetrahedron itself
    g, w = leggauss(n); u = (1 + g) / 2; V0 = -3 * N; tot = 0.; S = 3 * 3 ** .5 * 2
    for i in range(4):
        A, B, C = [V0[j] for j in range(4) if j != i]; O = N[i]; S = 0.; I = 0.
        for P, Q in ((A, B), (B, C), (C, A)):
            a, b = np.meshgrid(u ** 3, u, indexing="ij"); Wt = np.outer(w / 2 * 3 * u ** 2 * u ** 3, w / 2); X = O + a[..., None] * ((P - O) + b[..., None] * (Q - P)); ar = np.linalg.norm(np.cross(P - O, Q - P)); S += Wt.sum() * ar; I += (Wt * np.log(np.linalg.norm(X - np.array([0, 0, z]), axis=-1))).sum() * ar
        tot += N[i, 2] * (S * np.log(abs(1 - z * N[i, 2])) - 3 * I)
    return tot / (3 * 8 * 3 ** .5)
def zeros(f, grid):
    v = [f(z) for z in grid]; return [round(brentq(f, a, b, xtol=1e-9), 5) for a, b, x, y in zip(grid, grid[1:], v, v[1:]) if x * y < 0]
if __name__ == "__main__":
    print("ball: slope at the surface (exact 1/4), volume (exact 4.18879)", slope(1., 2.), "outside 1.5:", slope(1.5, 2.)[0], flush=True)
    for a in ((12, 20, 20), (16, 30, 32)): print("birth on the surface: p =", brentq(lambda p: slope(1., p, *a)[0], 2.05, 30, xtol=1e-7), flush=True)
    grid = np.r_[np.linspace(.02, .96, 14), .98, .99, .997, .999, .9999, 1.0001, 1.001, 1.003, 1.01, 1.02, 1.04, 1.07, 1.1, 1.2, 1.4, 1.8, 2.5, 4, 8, 20]
    for p in (3, 4, 6, 8, 12, 20): print("p", p, "zeros on the face side", zeros(lambda z: slope(z, p)[0], grid), flush=True)
    g2 = np.r_[-np.geomspace(20, 3.02, 14), -np.linspace(2.98, .02, 40), grid]; print("regular tetrahedron, whole axis (corner -3, face 1):", zeros(tetra, g2), zeros(lambda z: tetra(z, 100), g2))
