"""Accuracy of the displayed positions (guide only, no proof).  Compares the page with (a) the table of the Paper II viewer, made by a different code (f3170e6),
(b) a separate numpy quadrature with many more nodes.  Usage: python3 positions.py PAGE_POSITIONS.json TABLE.json OUT.json"""
import json, sys
import numpy as np
from numpy.polynomial.legendre import leggauss
P, U = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); X, W = leggauss(260); ph = 2*np.pi*(np.arange(900) + .5)/900; cs, sn = np.cos(ph), np.sin(ph)


def slope(r, l):                                  # dE/dr / r at r e_1, semi-axes l, own axis first
    d = np.sqrt(1 - r*r); m = np.arcsinh(1/d); c = d*np.sinh(m*X); w = W*m*np.sqrt(d*d + c*c)/2; q = np.sqrt(np.clip(1 - c*c, 0, 1)); s = np.sqrt((r*c)**2 + 1 - r*r)
    t = np.where(c > 0, d*d/(s + r*c), s - r*c)[:, None]; c, q, s, w = (v[:, None] for v in (c, q, s, w)); xi = np.stack(np.broadcast_arrays(r + t*c, t*q*cs, t*q*sn)); v = np.stack(np.broadcast_arrays(t*c, t*q*cs, t*q*sn)); L = np.array(l)[:, None, None]
    k = 1 - r*xi[0]; Z = np.sqrt(((L*v)**2).sum(0)); N = np.sqrt(((xi/L)**2).sum(0)); g = np.clip(k/(Z*N), 0, 1); a = np.arccos(g); G = np.where(g > 1 - 1e-12, 2., 2*g*a/np.sqrt(np.maximum(1 - g*g, 1e-300)))
    return float((w*t*t/s*(xi[0]*(G - a*a) - k*G*l[0]**2*v[0]/Z**2)).sum()/900/r)


def root(l):
    a, b = 1e-3, 1 - 1e-7
    for _ in range(30):
        m = (a + b)/2
        if slope(m, l) > 0: a = m
        else: b = m
    return (a + b)/2


out = dict(frames_numerical_signs=P["frames"]); d = []; miss = []
for i, j, y, z, st, ry, rx, ny, nx in P["table"]:
    for name, r, u, n in (("short", ry, U["ry"][i][j], ny), ("middle", rx, U["rx"][i][j], nx)):
        if n == 1 and u is not None: d.append((abs(r - u), name, y, z, r, u))
        elif n is not None and (n == 1) != (u is not None): miss.append([name, y, z, n, u, r])
d.sort(reverse=True); out["against_paper_II_table"] = dict(pairs=len(d), largest_differences=d[:4], pair_in_one_only=miss)
rows = [r for r in P["table"] if r[5] is not None or r[6] is not None]; pick = sorted(set([int(k) for k in np.linspace(0, len(rows) - 1, 22)] + [min(range(len(rows)), key=lambda k: min(v for v in rows[k][5:7] if v is not None)), max(range(len(rows)), key=lambda k: max(v for v in rows[k][5:7] if v is not None))]))
e = []
for k in pick:
    _, _, y, z, _, ry, rx, _, _ = rows[k]
    if ry is not None: r = root((y, 1, z)); e.append((abs(r - ry), "short", y, z, ry, r))
    if rx is not None: r = root((1, y, z)); e.append((abs(r - rx), "middle", y, z, rx, r))
e.sort(reverse=True); out["against_finer_quadrature"] = dict(pairs=len(e), largest_differences=e[:4], range_of_r=[min(v[4] for v in e), max(v[4] for v in e)])
json.dump(out, open(sys.argv[3], "w"), indent=1); print(json.dumps(out, indent=1))
