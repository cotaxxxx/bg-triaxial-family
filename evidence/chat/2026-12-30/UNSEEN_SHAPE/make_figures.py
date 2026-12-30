"""The three figures of the paper.  python3 make_figures.py JA|EN OUTDIR   (needs born_axis.py and tracks.csv beside it)"""
import sys, os, csv, warnings; warnings.filterwarnings("ignore")
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from math import gamma
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from born_axis import slope, pair
L, OUT = sys.argv[1], sys.argv[2]; JA = L == "JA"; w = lambda j, e: j if JA else e; HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": ["Noto Sans CJK JP"] if JA else ["DejaVu Sans"], "axes.unicode_minus": False, "font.size": 12, "axes.titlesize": 12, "axes.labelsize": 12 if JA else 11, "xtick.labelsize": 9, "ytick.labelsize": 9, "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 400, "savefig.bbox": "tight"})
S = 12 if JA else 11; PU, BL, OR, GY = "#5B3A8C", "#0B4F9E", "#B3470F", "#e6ebf0"; P1, PS = 1.2553520171524, 5.2634310288; line = lambda c, **k: dict(arrowstyle="-", color=c, lw=1, **k)
T = [[float(x) for x in r] for r in list(csv.reader(open(os.path.join(HERE, "tracks.csv"))))[1:] if r]; cu = pair(np.inf)
def fig1():
    inn = lambda p: brentq(slope, .02, 1 - 1e-13, args=(p,)) if p < P1 else brentq(slope, 1 + 1e-13, 60, args=(p,)); X = lambda p: 1 - 1 / np.asarray(p, float)
    pl = np.r_[1 + 1e-9, 1.02, 1.05, 1.08, 1.12, 1.16, 1.2, 1.23, P1 - 1e-3, P1 + 1e-3, 1.28, 1.32, 1.36, 1.4, 1.45, 1.5, 1.55, 1.6, 1.63, 1.66, 1.7]; hl = [inn(p) for p in pl]
    P = [5.3, 5.4, 5.5, 5.75, 6, 6.5, 7, 8, 9, 10, 12, 14, 17, 20, 25, 30, 40, 55, 80, 120, 200, 400, 1000, np.inf]; q = [pair(p) for p in P]; xr = np.r_[X(PS), [1 if np.isinf(p) else X(p) for p in P]]
    f = plt.figure(figsize=(7.2, 6)); ax = f.add_axes([.12, .08, .85, .56]); ax.axhspan(.75, 1, color=GY, lw=0); ax.axhline(1, color="#444444", lw=1.8); ax.plot(X(pl), hl, color=PU, lw=2.6); ax.plot(xr, np.r_[1, [a[1] for a in q]], color=OR, lw=2.6); ax.plot(xr, np.r_[1, [a[0] for a in q]], color=BL, lw=2.6, ls="--")
    ax.plot([X(P1)], [1], "o", color=PU, ms=7); ax.plot([X(PS)], [1], "o", color="k", ms=8, zorder=5); ax.axvline(.5, color="#999999", lw=1, ls=":", ymax=.93)
    tk = w(["正八面体\np = 1", "p = 1.26", "球\np = 2", "p = 5.26", "立方体\np = ∞"], ["octahedron\np = 1", "p = 1.26", "ball\np = 2", "p = 5.26", "cube\np = ∞"]); ax.set(xlim=(-.015, 1.015), ylim=(.75, 1.25), ylabel=w("停留点の、中心からの距離（表面 = 1）", "distance from the centre (surface = 1)")); ax.set_xticks([0, X(P1), .5, X(PS), 1]); ax.set_xticklabels(tk); ax.set_yticks([.8, .9, 1, 1.1, 1.2])
    ax.text(.03, .765, w("境界内", "inside"), size=S); ax.text(.03, 1.215, w("境界外", "outside"), size=S); ax.text(.365, 1.10, w("遠くから来る", "comes from\nfar away"), color=PU, va="center", size=S, bbox=dict(fc="w", ec="none", pad=1)); ax.annotate(w("一つのまま\n通り抜ける", "passes through\nas one"), (X(P1), 1), (.27, .89), va="center", size=S, arrowprops=line("k", shrinkB=5))
    ax.annotate(w("表面の上で生まれる", "born on the surface"), (X(PS), 1), (.58, 1.15), size=S, arrowprops=line("k", shrinkB=5)); ax.text(.985, 1.08, w("外へ", "out"), color=OR, ha="right", size=S); ax.text(.985, .895, w("中へ", "in"), color=BL, ha="right", size=S); t = np.linspace(0, 2 * np.pi, 721); c, z = np.cos(t), np.sin(t)
    for i, (p, pts) in enumerate(((1., [(hl[0], PU)]), (P1, [(1, PU)]), (2., []), (PS, [(1, "k")]), (1000., [(cu[0], BL), (cu[1], OR)]))):
        s = f.add_axes([.03 + i * .195, .74, .16, .192]); r = (abs(c) ** p + abs(z) ** p) ** (-1 / p); s.fill(r * c, r * z, color=GY); s.plot(r * c, r * z, color="#444444", lw=1.6)
        for v, col in pts: [s.plot(*g, "o", color=col, ms=4.4, mew=0) for g in ((0, v), (0, -v), (v, 0), (-v, 0))]
        s.set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15), aspect="equal"); s.axis("off"); f.text(.11 + i * .195, .735, tk[i], ha="center", va="top", fontsize=9)
    f.savefig(os.path.join(OUT, "fig1_%s.png" % L)); plt.close(f)
g, gw = leggauss(12); k = np.geomspace(1e-7, .06, 22); zs = np.unique(np.r_[np.linspace(0, .94, 48), 1 - k, 1, 1 + k, np.linspace(1.06, 1.36, 21), cu])
def curve(p):
    s = 1 / 6 if np.isinf(p) else 4 * gamma(1 + 1 / p) ** 2 / gamma(1 + 2 / p) / (24 * gamma(1 + 1 / p) ** 3 / gamma(1 + 3 / p)); v = [0.]
    for a, b in zip(zs, zs[1:]): v.append(v[-1] + s * (b - a) / 2 * sum(q * slope(a + (b - a) * (1 + x) / 2, p) for x, q in zip(g, gw)))
    return np.array(v)
C = {p: curve(p) for p in (2., PS, np.inf)}; XL, YL = w("中心からの距離（表面 = 1）", "distance from the centre (surface = 1)"), w("測った値（中心を 0 とした差）", "value, minus the value at the centre")
def fig2():
    f = plt.figure(figsize=(7.2, 5)); ax = f.add_axes([.11, .12, .86, .84]); ax.axvspan(.6, 1, color=GY, lw=0); ax.axvline(1, color="#444444", lw=1.8); v = C[np.inf]; m = (zs >= cu[0]) & (zs <= cu[1]); vi, vo = np.interp(cu, zs, v); RD = "#C2185B"
    for p, ls in ((2., ":"), (PS, "--"), (np.inf, "-")): ax.plot(zs, C[p], color="k", lw=2.4 if ls == "-" else 2, ls=ls)
    ax.plot(zs[m], v[m], color=RD, lw=4, solid_capstyle="butt"); ax.plot([cu[0]], [vi], "o", color=BL, ms=9, zorder=5); ax.plot([cu[1]], [vo], "s", color=OR, ms=8, zorder=5); b = np.interp(1, zs, C[PS]); ax.plot([1], [b], "o", color="k", ms=8, zorder=5)
    ax.set(xlim=(.6, 1.35), ylim=(0, .32), xlabel=XL, ylabel=YL); ax.set_xticks([.6, .7, .8, .9, 1, 1.1, 1.2, 1.3]); ax.set_yticks([0, .1, .2, .3]); ax.text(.615, .305, w("境界内", "inside"), va="center", size=S); ax.text(1.335, .012, w("境界外", "outside"), ha="right", va="center", size=S)
    ax.text(1.335, .262, w("球：ずっと上り", "ball: up all the way"), ha="right", size=S); ax.text(1.335, .172, w("生まれる時\n（p = 5.26）", "at the birth\n(p = 5.26)"), ha="right", va="center", size=S); ax.text(1.335, .066, w("立方体", "cube"), ha="right", size=S)
    ax.text(cu[0] - w(0, .03), vi + .013, w("山（中の点）", "hill (inner point)"), color=BL, ha="center", size=S, bbox=dict(fc=GY, ec="none", pad=.5)); ax.text(cu[1] + .01, vo - .026, w("谷（外の点）", "valley (outer point)"), color=OR, size=S)
    ax.annotate(w("間は下り坂", "downhill between"), (.985, np.interp(.985, zs, v)), (.86, .035), color=RD, ha="center", size=S, arrowprops=line(RD, shrinkB=3)); ax.annotate(w("表面で坂が\n平らになる", "the slope goes\nflat here"), (1, b), (1.09, .127), ha="center", va="center", size=S, arrowprops=line("k", shrinkB=6))
    f.savefig(os.path.join(OUT, "fig2_%s.png" % L)); plt.close(f)
def fig3():
    A, I, O = (1, T[0][2]), T[-1][1:3], T[-1][3:5]; f = plt.figure(figsize=(7.2, 5)); ax = f.add_axes([.11, .12, .86, .84]); ax.axvspan(.8, 1, color=GY, lw=0); ax.axvline(1, color="#444444", lw=1.6); ax.plot(zs, C[PS], color="#777777", lw=1.8, ls="--"); ax.plot(zs, C[np.inf], color="k", lw=2.2)
    ax.fill([A[0], I[0], O[0]], [A[1], I[1], O[1]], color="#F2C14E", alpha=.45, lw=0, zorder=2); ax.plot([A[0], I[0], O[0], A[0]], [A[1], I[1], O[1], A[1]], color="#8A6410", lw=1.4, zorder=3); ax.plot([r[1] for r in T], [r[2] for r in T], color=BL, lw=2.8, zorder=4); ax.plot([r[3] for r in T], [r[4] for r in T], color=OR, lw=2.8, zorder=4)
    ax.plot(*A, "o", color="k", ms=10, zorder=6); ax.plot(*I, "o", color=BL, ms=10, zorder=6); ax.plot(*O, "s", color=OR, ms=9, zorder=6); ax.set(xlim=(.85, 1.18), ylim=(.04, .2), xlabel=XL, ylabel=YL); ax.set_xticks([.85, .9, .95, 1, 1.05, 1.1, 1.15]); ax.set_yticks([.05, .1, .15, .2])
    ax.text(.853, .193, w("境界内", "inside"), va="center", size=S); ax.text(1.177, .193, w("境界外", "outside"), ha="right", va="center", size=S); ax.annotate(w("生まれる所（p = 5.26）", "birth (p = 5.26)"), A, (1.02, .188), va="center", size=S, arrowprops=line("k", shrinkB=6)); ax.text(I[0] - .004, I[1] - w(.011, .013), w("中の点（立方体）", "inner point\n(cube)"), color=BL, ha="right", va="center", size=S); ax.text(O[0] + .006, O[1] - .010, w("外の点（立方体）", "outer point (cube)"), color=OR, va="center", size=S)
    ax.text(.862, .118, w("生まれる時の線", "curve at the birth"), color="#555555", size=S); ax.text(1.177, .069, w("立方体の線", "cube"), ha="right", va="top", size=S); f.savefig(os.path.join(OUT, "fig3_%s.png" % L)); plt.close(f)
fig1(); fig2(); fig3()
