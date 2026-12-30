"""How the count of inner stationary points changes when a cube or a regular tetrahedron is stretched along one axis at constant volume.  Floating-point search.  python3 deform.py"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "UNSEEN_SHAPE"))
import numpy as np, tetra as T
from parts_count import inside
u = np.ones(3) / 3 ** .5
if __name__ == "__main__":
    for nm, P, ax in (("cube along a face axis", T.CUBE, np.array([0, 0, 1.])), ("tetrahedron along the axis through a corner", T.TET, u)):
        for r in (.25, .35, .5, .6, .7, .8, .9, .95, 1, 1.05, 1.1, 1.2, 1.35, 1.5, 1.75, 2, 2.5, 3, 4):
            M = np.eye(3) + (r - 1) * np.outer(ax, ax); o, k, pt = inside(P @ M / r ** (1 / 3), 30, 120); print(f"{nm:45s} length ratio {r:5.2f}  kinds {k}  total {len(o):3d}  alternating sum {-k[0] + k[1] - k[2] + k[3]}", flush=True)
