"""Stationary points of the angle energy inside a convex polyhedron, against its numbers of faces, edges and corners.  Floating-point search, no proof.  python3 parts_count.py"""
import itertools, numpy as np, tetra as T
def inside(P, m=40, extra=300, seed=2):
    B = T.Body(P, m); L = B.V ** (1 / 3); c = B.P.mean(0); vf = [np.where(np.abs(B.H[i] - B.P @ B.n[i]) < 1e-8)[0] for i in range(len(B.S))]
    ed = [tuple(sorted(set(a) & set(b))) for a, b in itertools.combinations(vf, 2) if len(set(a) & set(b)) == 2]
    parts = [c] + [B.P[f].mean(0) for f in vf] + [B.P[list(e)].mean(0) for e in ed] + list(B.P); w = np.random.default_rng(seed).dirichlet(np.ones(len(B.P)) * .5, extra); out = []
    for p in [c + t * (q - c) for q in parts for t in (0, .3, .55, .7, .8, .87, .93, .97)] + list(w @ B.P):
        if np.min(B.h(p)) <= 1e-9: continue
        for _ in range(80):                       # damped Newton that stays inside
            g = B.grad(p); e = 1e-6 * L; J = np.array([(B.grad(p + e * v) - B.grad(p - e * v)) / (2 * e) for v in np.eye(3)])
            if np.linalg.norm(g) * L < 1e-11: break
            d = -np.linalg.solve(J, g); t = 1.
            while t > 1e-6 and (np.min(B.h(p + t * d)) <= 0 or np.linalg.norm(B.grad(p + t * d)) > np.linalg.norm(g) * (1 - 1e-4 * t)): t /= 2
            if t <= 1e-6: break
            p = p + t * d
        if np.linalg.norm(B.grad(p)) * L < 1e-9 and all(np.linalg.norm(p - q[0]) > 1e-5 * L for q in out): out.append((p, int((np.linalg.eigvalsh((J + J.T) / 2) > 0).sum())))
    k = [sum(q[1] == i for q in out) for i in (3, 2, 1, 0)]; return out, k, (1, len(vf), len(ed), len(B.P))
f = (1 + 5 ** .5) / 2; s = (-1, 1); A = np.array
SOLIDS = {"tetrahedron": T.TET, "cube": T.CUBE, "octahedron": np.vstack([np.eye(3), -np.eye(3)]),
    "dodecahedron": A(list(itertools.product(s, repeat=3)) + [(0, a / f, b * f) for a in s for b in s] + [(a / f, b * f, 0) for a in s for b in s] + [(a * f, 0, b / f) for a in s for b in s]),
    "icosahedron": A([(0, a, b * f) for a in s for b in s] + [(a, b * f, 0) for a in s for b in s] + [(a * f, 0, b) for a in s for b in s]),
    "house": A([[x, y, z] for x, z in ((-1, -.8), (1, -.8), (1, .5), (0, 1.25), (-1, .5)) for y in (-1.2, 1.2)]),
    "square pyramid": A([[1, 1, 0], [1, -1, 0], [-1, 1, 0], [-1, -1, 0], [0, 0, 1.5]]), "flat box 3x3x1": T.CUBE * [3, 3, 1], "tetrahedron stretched x3": T.TET @ (np.eye(3) + 2 * np.ones((3, 3)) / 3)}
if __name__ == "__main__":
    for n, P in SOLIDS.items():
        o, k, pt = inside(P.astype(float)); print(f"{n:25s} points by directions going up (3,2,1,0) {k} total {len(o)} | centre, faces, edges, corners {pt} total {sum(pt)} | alternating sum {-k[0] + k[1] - k[2] + k[3]}", flush=True)
