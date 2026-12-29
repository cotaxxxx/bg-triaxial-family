"""Figures of the paper on the logarithmic angle cost, English labels.  Floating point, illustrations only.
    python3 figures_en.py     needs NumPy, SciPy, Matplotlib"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Polygon, Arc
from matplotlib.lines import Line2D
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "axes.labelsize": 11, "axes.titlesize": 10.5,
    "legend.fontsize": 9.5, "xtick.labelsize": 9, "ytick.labelsize": 9, "axes.spines.top": False, "axes.spines.right": False,
    "axes.unicode_minus": False, "legend.frameon": False, "savefig.bbox": "tight", "pdf.fonttype": 42})
BL, OR, GR, PU = "#0B4F9E", "#C44E00", "#555555", "#5B2A6B"
x, w = leggauss(240); u = (x + 1) / 2; T = u * u * (3 - 2 * u); V = w / 2 * 6 * u * (1 - u)

def B(s):
    if s == 0: return 1 / 3
    if s == 1: return .5
    r = np.sqrt(s); return .5 - (1 - s) / (2 * s) * (np.arctanh(r) / r - 1)
def G(i, s, l):
    a = np.array(l, float) ** 2; j, k = [m for m in range(3) if m != i]
    W = a[i] / np.sqrt((a[i] * T**2 + a[j] * (1 - T**2)) * (a[i] * T**2 + a[k] * (1 - T**2)))
    return V @ (3 * T**2 * W * np.sqrt(1 - s + s * T**2)) - B(s)

# 1  r, h, theta and the two terms
fig, ax = plt.subplots(1, 2, figsize=(7.2, 2.9))
a, b = 1.6, 1.0; e = np.linspace(0, 2 * np.pi, 400)
for A in ax: A.plot(a * np.cos(e), b * np.sin(e), color="k", lw=1.3); A.set_aspect("equal"); A.axis("off")
A = ax[0]; p = np.array([-.55, -.15]); f = np.radians(48); y = np.array([a * np.cos(f), b * np.sin(f)]); n = np.array([np.cos(f) / a, np.sin(f) / b]); n /= np.linalg.norm(n)
h = (y - p) @ n; foot = p + h * n; tg = np.array([-n[1], n[0]])
A.plot(*zip(y - 1.25 * tg * -.9, y - 1.25 * tg), color=GR, lw=.9)
A.plot(*zip(foot, y), color=GR, lw=.9)
A.plot(*zip(p, y), color=BL, lw=2); A.plot(*zip(p, foot), color=OR, lw=2); A.plot(*p, "o", color="k", ms=4); A.plot(*y, "o", color=BL, ms=4)
A.text(*(p + [-.05, -.17]), "point", ha="center"); m = (p + y) / 2; A.text(m[0] + .1, m[1] - .13, "r", color=BL, fontsize=12); m = (p + foot) / 2; A.text(m[0] - .1, m[1] + .06, "h", color=OR, fontsize=12)
d1, d2 = np.degrees(np.arctan2(*(y - p)[::-1])), np.degrees(np.arctan2(*n[::-1])); A.add_patch(Arc(p, .7, .7, theta1=min(d1, d2), theta2=max(d1, d2), color=GR))
mid = np.radians((d1 + d2) / 2); A.text(*(p + .47 * np.array([np.cos(mid), np.sin(mid)])), "θ", ha="center", va="center")
A.set_title("(a) cos θ = h / r"); A.set_xlim(-1.75, 1.75); A.set_ylim(-1.15, 1.5)
A = ax[1]; q = np.array([.45, 0.]); L = np.array([a, b]); N = 16
for i in range(N):
    t = np.linspace(2 * np.pi * i / N, 2 * np.pi * (i + 1) / N, 12); P = np.stack([a * np.cos(t), b * np.sin(t)], 1)
    k = 1 - q[0] * np.cos(t.mean()); A.add_patch(Polygon(np.vstack([L * q, P]), closed=True, fc=plt.cm.Blues(.08 + .42 * (k - .55) / .9), ec="white", lw=.8))
A.plot(*(L * q), "o", color="k", ms=4); A.plot(0, 0, "x", color=OR, ms=6, mew=1.8)
A.annotate("centre", (0, 0), (-.35, -1.4), ha="center", fontsize=9, color=OR, arrowprops=dict(arrowstyle="-", color=OR, lw=.8)); A.annotate("point", L * q, (.95, -1.4), ha="center", fontsize=9, arrowprops=dict(arrowstyle="-", color="k", lw=.8))
A.set_title("(b) displaced point: uneven cones"); A.set_xlim(-1.75, 1.75); A.set_ylim(-1.5, 1.15)
fig.savefig("p6en_fig1_definition.pdf"); plt.close(fig)

# 2  plane ellipses
fig, axs = plt.subplots(1, 4, figsize=(7.2, 2.3))
for A, t, s in zip(axs, (.28, .4, .7, 1.), ("short / long = 0.28", "0.4", "0.7", "1 (circle)")):
    A.add_patch(Ellipse((0, 0), 2, 2 * t, fc="#eef2f7", ec="k", lw=1.2)); A.set_aspect("equal"); A.axis("off"); A.set_xlim(-1.08, 1.08); A.set_ylim(-1.08, 1.08)
    A.plot(0, 0, "o", color="k", ms=5, mfc="k" if t > 1 / 3 else "white"); A.set_title(s)
    if 1 / 3 < t < 1:
        z = t * np.sqrt(1 - ((1 - t) / (2 * t)) ** 2); A.plot([0, 0], [z, -z], "o", ls="none", color=OR, ms=5, mfc="white", mew=1.6)
fig.legend([Line2D([], [], marker="o", ls="none", color="k", ms=5), Line2D([], [], marker="o", ls="none", color="k", mfc="white", ms=5), Line2D([], [], marker="o", ls="none", color=OR, mfc="white", mew=1.6, ms=5)],
           ["centre (minimum)", "centre (saddle)", "pair on the short axis (saddles)"], loc="lower center", ncols=3, bbox_to_anchor=(.5, -.04))
fig.savefig("p6en_fig2_plane.pdf"); plt.close(fig)

# 3  map of triaxial shapes
zs = np.linspace(1, 8.5, 301); ys = np.linspace(.004, 1, 201)
F = {k: np.array([[G(i, s, (yy, 1., zz)) for zz in zs] for yy in ys]) for k, (i, s) in dict(C1=(0, 0), S1=(0, 1), C2=(1, 0), S2=(1, 1)).items()}
code = ((F["C1"] > 0) & (F["S1"] < 0)) * 1 + ((F["C2"] > 0) & (F["S2"] < 0)) * 2
fig, ax = plt.subplots(figsize=(6.6, 4.3))
ax.contourf(zs, ys, code, levels=[-.5, .5, 1.5, 2.5, 3.5], colors=["#f3f4f6", "#cfe0f3", "#fbdcc4", "#e3c8ea"])
for k, c, ls in (("C1", BL, "-"), ("S1", BL, "--"), ("C2", OR, "-"), ("S2", OR, "--")): ax.contour(zs, ys, F[k], levels=[0], colors=c, linestyles=ls, linewidths=1.9)
for X, Y, s, c in ((1.42, .86, "1", "k"), (2.15, .62, "3", BL), (3.85, .93, "5", PU), (4.9, .6, "3", OR), (1.9, .17, "1", "k"), (7.6, .75, "1", "k")): ax.text(X, Y, s, color=c, fontsize=12, ha="center", va="center")
ax.set_xlim(1, 8.5); ax.set_ylim(0, 1); ax.set_xlabel("longest axis / middle axis (y)"); ax.set_ylabel("shortest axis / middle axis (x)")
fig.legend([Line2D([], [], color=BL, lw=1.9), Line2D([], [], color=BL, lw=1.9, ls="--"), Line2D([], [], color=OR, lw=1.9), Line2D([], [], color=OR, lw=1.9, ls="--")],
           ["C₁ = 0: shortest-axis pair at the centre", "S₁ = 0: shortest-axis pair at the surface", "C₂ = 0: middle-axis pair at the centre", "S₂ = 0: middle-axis pair at the surface"], loc="upper center", bbox_to_anchor=(.52, .0), ncols=2)
fig.savefig("p6en_fig3_map.pdf"); plt.close(fig)

# 4  spheroids
f = lambda i, s: (lambda q: G(i, s, (1, 1, q)))
l1, l2, l3, l4 = brentq(f(2, 0), .2, .5), brentq(f(2, 1), .5, .7), 1 + 2**.5, brentq(f(0, 0), 5, 6.5)
fig, ax = plt.subplots(figsize=(6.6, 3.7))
for i, lo, hi, c in ((2, l1, l2, BL), (0, l3, l4, OR)):
    g = lo + (hi - lo) * np.linspace(0, 1, 60)[1:-1]; r = [np.sqrt(brentq(lambda s: G(i, s, (1, 1, q)), 1e-9, 1 - 1e-12)) for q in g]
    ax.plot([lo, *g, hi], [0, *r, 1] if i == 2 else [1, *r, 0], color=c, lw=2.3)
ax.axvspan(l2, l3, 0, 1 / 1.1, color="#eef1f4", lw=0); ax.axhline(1, color="#999999", lw=.9)
ax.plot([l1, l4], [0, 0], color="k", lw=3.5, solid_capstyle="butt", clip_on=False)
for v in ([.15, l1], [l4, 12]): ax.plot(v, [0, 0], color="k", lw=1.6, ls=(0, (2, 2)), clip_on=False)
ax.set_xscale("log"); ax.minorticks_off(); ax.set_xlim(.15, 12); ax.set_ylim(0, 1.1)
ax.set_xticks([.2, l1, l2, 1, l3, l4]); ax.set_xticklabels(["0.2", "λ₁\n0.339", "λ₂\n0.596", "1\n(sphere)", "λ₃\n1+√2", "λ₄\n5.776"]); ax.set_yticks([0, .5, 1]); ax.set_yticklabels(["centre", "half", "surface"]); ax.set_xlabel("axis ratio λ")
ax.text(l1 * .95, .62, "pair on\nthe axis", color=BL, ha="right", va="center"); ax.text(5.45, .62, "equatorial\ncircle", color=OR, va="center"); ax.text((l2 * l3) ** .5, .55, "centre\nonly", ha="center", va="center", color=GR)
for X, s in ((.225, "centre:\nsaddle"), ((l1 * l4) ** .5, "centre: minimum"), (8.3, "centre:\nsaddle")): ax.text(X, .05, s, ha="center", color=GR)
fig.savefig("p6en_fig4_spheroid.pdf"); plt.close(fig)
print("thresholds", l1, l2, l3, l4)
