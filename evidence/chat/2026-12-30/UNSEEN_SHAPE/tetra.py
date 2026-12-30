"""Convex polyhedra: gradient of the angle energy and a search for all its stationary points (floating point, search only, no proof)."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.spatial import ConvexHull
from scipy.optimize import root
class Body:
    def __init__(s, verts, m=40):
        s.P = np.array(verts, float); H = ConvexHull(s.P); c = s.P.mean(0); g, w = leggauss(m); u = (g + 1) / 2; w = w / 2; s.tri = []
        planes = {}
        for f, eq in zip(H.simplices, H.equations):
            k = tuple(np.round(eq, 9)); a, b, d = s.P[f]; U, T = np.meshgrid(u, u, indexing="ij")
            X = a + U[..., None] * ((b - a) + T[..., None] * (d - b)); W = np.outer(w, w) * U * np.linalg.norm(np.cross(b - a, d - a))
            planes.setdefault(k, [[], []]); planes[k][0].append(X.reshape(-1, 3)); planes[k][1].append(W.ravel())
        s.n = np.array([k[:3] for k in planes]); s.H = -np.array([k[3] for k in planes])
        s.X = [np.concatenate(v[0]) for v in planes.values()]; s.W = [np.concatenate(v[1]) for v in planes.values()]; s.S = np.array([w.sum() for w in s.W]); s.V = (s.S @ s.H) / 3
    def h(s, p): return s.H - s.n @ p
    def grad(s, p):
        h = s.h(p); A = np.array([-(W @ (.5 * np.log(np.sum((X - p) ** 2, 1)))) for X, W in zip(s.X, s.W)])
        return (s.n.T @ A) / s.V + (s.S * np.log(np.abs(h))) @ s.n / (3 * s.V)
    def F(s, p):
        h = s.h(p); return sum(hh * (W @ (.5 * np.log(np.sum((X - p) ** 2, 1)) - np.log(abs(hh)))) for hh, X, W in zip(h, s.X, s.W)) / (3 * s.V)
    def search(s, N=4000, R=6, seed=1):
        rng = np.random.default_rng(seed); L = s.V ** (1 / 3); c = s.P.mean(0); out = []
        for _ in range(N):
            d = rng.normal(size=3); p0 = c + d / np.linalg.norm(d) * L * R * rng.random() ** 2; sg = np.sign(s.h(p0))
            r = root(s.grad, p0, tol=1e-12)
            if not r.success or np.linalg.norm(s.grad(r.x)) * L > 1e-9 or np.linalg.norm(r.x - c) > 40 * L: continue
            if all(np.linalg.norm(r.x - q) > 1e-5 * L for q in out): out.append(r.x)
        res = []
        for p in out:
            e = 1e-5 * L; J = np.array([(s.grad(p + e * v) - s.grad(p - e * v)) / (2 * e) for v in np.eye(3)]); res.append((p, int((s.h(p) < 0).sum()), int((np.linalg.eigvalsh((J + J.T) / 2) > 0).sum()), np.min(np.abs(s.h(p))) / L))
        return sorted(res, key=lambda t: (t[1], np.linalg.norm(t[0] - c)))
TET = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)
CUBE = np.array([[a, b, c] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], float)
if __name__ == "__main__":
    for nm, P in (("regular tetrahedron", TET), ("cube", CUBE)):
        B = Body(P); p = np.array([.13, .3, -.21]) * (1 if nm[0] == "r" else 1); e = 1e-5
        print(nm, "volume", B.V, "gradient check", np.max(np.abs(B.grad(p) - [(B.F(p + e * v) - B.F(p - e * v)) / (2 * e) for v in np.eye(3)])))
        for q in B.search(1500): print("  at", np.round(q[0], 6), "| faces seen from behind:", q[1], "| directions going up:", q[2], "| nearest plane/L: %.3f" % q[3])
