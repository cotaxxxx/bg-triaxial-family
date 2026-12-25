"""Export the exact overlay behind an axis leaf's shape_label, with traceable rows."""

import argparse
import json
from fractions import Fraction as F
from geometry import sign_rows, geometry, cut, rect, rectangle_cover, CURVES

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("axis", type=int, choices=(1, 2))
    ap.add_argument("j", type=int, choices=range(4))
    ap.add_argument("l", type=int, choices=range(8))
    ap.add_argument("bounds", nargs=4, type=F)
    a = ap.parse_args()
    root = (a.axis, a.j, a.l, 0)
    b = tuple(a.bounds) + (F(0), F(0))
    if not (0 < b[0] <= b[1] and b[2] <= b[3]) or cut(
        rect(b), rect(geometry(root))
    ) != rect(b):
        ap.error("shape out of tile")
    by = {q: [] for q in CURVES[a.axis]}
    for q, cl, ident, p in sign_rows(root, b):
        by[q].append(cl)
        print(json.dumps([q, list(map(str, cl)), ident, p]))
    if not all(rectangle_cover(rect(b), rows) for rows in by.values()):
        raise ValueError("atlas gap")
