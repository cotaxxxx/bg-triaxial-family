"""Figures and rough values of the paper on all dimensions, English labels.  Floating point, illustrations only.
    python3 figures_en.py     needs NumPy, SciPy, Matplotlib"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Ellipse
from scipy.integrate import quad
from scipy.optimize import brentq
plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "axes.labelsize": 10, "axes.titlesize": 10,
    "legend.fontsize": 9, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5, "axes.spines.top": False, "axes.spines.right": False,
    "axes.unicode_minus": False, "legend.frameon": False, "savefig.bbox": "tight", "pdf.fonttype": 42})
BL, OR, GR = "#0B4F9E", "#C44E00", "#555555"

def A(i, s, l):
    l = np.array(l, float); d = len(l); k = np.delete((l / l[i]) ** 2, i)
    def f(u):
        y = np.exp(u); return y * np.exp(-(d + 1) / 2 * np.log1p(y) + (d / 2 - 1) * np.log1p((1 - s) * y) - .5 * np.log1p(k * y).sum())
    return d / 2 * quad(f, -45, 45, points=[0], limit=400, epsabs=1e-13)[0]
def B(s, d):
    if d == 2: return 1 / (1 + np.sqrt(1 - s))
    w = lambda a: np.sin(a) ** (d - 2)
    return quad(lambda a: w(a) * np.sin(a) ** 2 / (1 - s * np.cos(a) ** 2), 0, np.pi)[0] / quad(w, 0, np.pi)[0] / (d - 1)
def G(i, s, l): return A(i, s, l) - B(s, len(l))
def pairs(l):
    out = {}
    for i in range(len(l)):
        if G(i, 0, l) > 0 > G(i, 1, l): out[i] = np.sqrt(brentq(lambda s: G(i, s, l), 0, 1))
    return out

EX = {2: (.5, 1), 3: (.95, 1, 4), 4: (.94, 1, 1.07, 6.5), 5: (.93, .98, 1.03, 1.08, 10)}
if __name__ == "__main__":
    P = {d: pairs(l) for d, l in EX.items()}
    for d in EX: print(d, EX[d], 1 + 2 * len(P[d]), {i + 1: round(float(r), 4) for i, r in P[d].items()})
    # 1  one more dimension, two more points
    fig, ax = plt.subplots(1, 4, figsize=(7.2, 2.5), sharey=True)
    for a, d in zip(ax, EX):
        for i in range(d):
            yy = -i; a.plot([-1, 1], [yy, yy], color=GR, lw=1.1); a.plot([-1, -1, np.nan, 1, 1], [yy - .13, yy + .13, np.nan, yy - .13, yy + .13], color=GR, lw=1.1)
            if i in P[d]: a.plot([-P[d][i], P[d][i]], [yy, yy], "o", ls="none", ms=6, mfc="white", mec=OR, mew=1.7)
        a.plot([0, 0], [0, -(d - 1)], color=BL, lw=.9, ls=":"); a.plot([0] * d, [-i for i in range(d)], "o", color=BL, ms=4)
        a.set_title(("plane", "3 dimensions", "4 dimensions", "5 dimensions")[d - 2] + "\n%d points" % (2 * d - 1)); a.set_xlim(-1.12, 1.12); a.set_ylim(-4.4, .5); a.axis("off")
        a.text(0, -(d - 1) - .5, "longest axis", ha="center", va="center", fontsize=8, color=GR)
    ax[0].text(0, .28, "shortest axis", ha="center", va="center", fontsize=8, color=GR)
    fig.legend([Line2D([], [], marker="o", ls=":", color=BL, ms=4), Line2D([], [], marker="o", ls="none", mec=OR, mfc="white", mew=1.7, ms=6)], ["centre (the same point on every line)", "pair on an axis"], loc="lower center", ncols=2, bbox_to_anchor=(.5, -.09))
    fig.savefig("p7en_fig1_pairs.pdf"); plt.close(fig)
    # 2  the 28 cuts of an 8-dimensional ellipsoid
    a8 = [1 + .3 * k for k in range(8)]; fig, a = plt.subplots(figsize=(4.6, 4.5))
    for i in range(8):
        for j in range(i): a.add_patch(Ellipse((j, -i), .88 * a8[j] / 3.1, .88 * a8[i] / 3.1, fc="#cfe0f3", ec=BL, lw=1.1))
        if i: a.text(-.6, -i, "axis %d" % (i + 1), ha="right", va="center")
        if i < 7: a.text(i, -7.62, "axis %d" % (i + 1), ha="center", va="top")
    a.set_xlim(-1.4, 6.55); a.set_ylim(-8, -.55); a.set_aspect("equal"); a.axis("off")
    fig.savefig("p7en_fig2_drawings.pdf"); plt.close(fig)
    # 3  two curves on each axis, d = 4
    l = EX[4]; s = np.linspace(0, 1, 81); b = [B(x, 4) for x in s]
    fig, ax = plt.subplots(1, 4, figsize=(7.2, 2.35), sharex=True)
    for i, a in enumerate(ax):
        a.plot(s, [A(i, x, l) for x in s], color=BL, lw=2); a.plot(s, b, color=OR, lw=2, ls="--")
        a.set_title(("shortest axis", "second", "third", "longest axis")[i]); a.set_xlabel("s = |q|²"); a.set_xticks([0, .5, 1])
        if i in P[4]: z = P[4][i] ** 2; a.plot(z, B(z, 4), "o", ms=6.5, mfc="white", mec="k", mew=1.4)
        if i < 3: a.set_ylim(.16, .40); a.set_yticks([.2, .25, .3, .35, .4])
        else: a.set_ylim(0, 3.4)
        if 0 < i < 3: a.set_yticklabels([])
    fig.subplots_adjust(wspace=.16); p = ax[3].get_position(); ax[3].set_position([p.x0 + .035, p.y0, p.width, p.height])
    fig.legend([Line2D([], [], color=BL, lw=2), Line2D([], [], color=OR, lw=2, ls="--"), Line2D([], [], marker="o", ls="none", mec="k", mfc="white", mew=1.4, ms=6.5)],
               ["distance term A", "entropy term B", "crossing = pair of stationary points"], loc="upper center", ncols=3, bbox_to_anchor=(.5, -.1))
    fig.savefig("p7en_fig3_curves.pdf"); plt.close(fig)
    # 4  the island in three dimensions
    U = np.linspace(-34, 34, 681); H = U[1] - U[0]; Y = np.exp(U)
    def CS(l):
        l = np.array(l, float); d = len(l); R = (l[None, :] / l[:, None]) ** 2; lg = np.log1p(R[:, :, None] * Y).sum(1)
        c, s_ = (d / 2 * H * np.exp(U - d / 2 * np.log1p(Y) + (d / 2 - 1) * np.log1p((1 - s) * Y) - .5 * lg).sum(1) for s in (0., 1.))
        return c - 1 / d, s_ - 1 / (d - 1)
    g = np.linspace(.004, .996, 300); V = np.full((4, 300, 300), np.nan)
    for m, b_ in enumerate(g):
        for n, a_ in enumerate(g):
            if a_ <= b_ + .004: c, s_ = CS((a_, b_, 1)); V[:, m, n] = c[0], s_[0], c[1], s_[1]
    N = 1 + 2 * ((V[0] > 0) & (V[1] < 0)) + 2 * ((V[2] > 0) & (V[3] < 0)); N = np.where(np.isnan(V[0]), np.nan, N)
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 3.7)); a.contourf(g, g, N, levels=[0, 2, 4, 6], colors=["#f3f4f6", "#dbe6f3", "#f6b98a"]); a.plot([0, 1], [0, 1], color=GR, lw=1)
    def E(a_, h): c, s_ = CS((a_, a_ + h, 1)); return min(c[0], -s_[1])
    lo, hi = .1731, .4142
    def shape(x, t): a_ = lo + (hi - lo) * x; h = t * brentq(lambda h: E(a_, h), 1e-9, hi - a_); return a_, a_ + h
    p = np.array([shape(x, t) for x, t in zip(np.linspace(.1, .85, 40), np.linspace(.8, .35, 40))])
    a.plot(p[:, 0], p[:, 1], color="k", lw=1.6); a.plot(p[[0, -1], 0], p[[0, -1], 1], "o", color="k", ms=5.5)
    for X, Z, w in ((.27, .31, "5"), (.10, .30, "3 points"), (.36, .56, "3 points"), (.07, .085, ""), (.62, .82, "1 point"), (.12, .72, "1 point")):
        if w == "5": a.annotate("island: 5 points", (.255, .285), (.50, .22), color="k", fontsize=10.5, va="center", arrowprops=dict(arrowstyle="-", color="k", lw=.8))
        elif w: a.text(X, Z, w, ha="center", va="center", fontsize=9.5)
    a.annotate("1 point", (.075, .105), (.26, .075), fontsize=9.5, va="center", arrowprops=dict(arrowstyle="-", color="k", lw=.8))
    a.set_xlim(0, 1); a.set_ylim(0, 1); a.set_aspect("equal"); a.set_xlabel("shortest axis / longest axis"); a.set_ylabel("middle axis / longest axis")
    a.annotate("corner", (.21565, .34869), (.12, .5), fontsize=9.5, va="center", ha="center", arrowprops=dict(arrowstyle="-", color="k", lw=.8)); b.text(.9, 2.16, "corner", ha="right", va="center", fontsize=9.5); a.plot(.21565, .34869, "o", color="k", ms=4); a.set_title("ratios of the axes")
    for r, c in (((0, 0), (0, 1), (1, 1)), 1), (((1, 1), (1, 2), (2, 2)), 5), (((2, 2), (2, 3), (3, 3)), 1), (((0, 1), (0, 2), (1, 2), (1, 1)), 3), (((1, 2), (1, 3), (2, 3), (2, 2)), 3), (((0, 2), (0, 3), (1, 3), (1, 2)), 1):
        b.add_patch(plt.Polygon(r, fc={1: "#f3f4f6", 3: "#dbe6f3", 5: "#f6b98a"}[c], ec="white", lw=1.4)); m = np.mean(r, 0)
        b.text(m[0] - .02 if len(r) == 3 else m[0], m[1], "%d" % c + (" point" if c == 1 else " points"), ha="center", va="center", fontsize=9.5 if len(r) == 4 else 8.5)
    b.plot([0, 3], [0, 3], color=GR, lw=1); b.plot(1, 2, "o", color="k", ms=4); b.set_xlim(0, 3); b.set_ylim(0, 3); b.set_aspect("equal"); b.set_xticks(range(4)); b.set_yticks(range(4))
    b.set_xlabel("reading $z_1$ of the shortest axis"); b.set_ylabel("reading $z_2$ of the middle axis"); b.set_title("scale of Theorem 7"); fig.tight_layout(w_pad=2)
    fig.savefig("p7en_fig4_island.pdf"); plt.close(fig)
    for X, Z in ((.10, .30), (.36, .56), (.62, .82), (.12, .72), (.255, .285)): print("count at", X, Z, N[np.abs(g - Z).argmin(), np.abs(g - X).argmin()])
    # rough values: d-1 equal semi-axes 1 and one longer semi-axis T
    print("d, S=0, C=0 for (1,...,1,T); min and max of examples")
    for d in range(2, 9):
        e = lambda T: (1,) * (d - 1) + (T,)
        c = brentq(lambda T: G(0, 0, e(T)), 1.01, 400); t = 1. if d == 2 else brentq(lambda T: G(0, 1, e(T)), 1.0001, 400)
        print(d, round(t, 4), round(c, 4))
    # blocks for d = 4
    for l in [(1, 1.05, 1.1, 1.15), (1, 2.3, 2.5, 2.7), (.22, 1, 3.5, 3.8), (.21, .23, 1, 10), (.95, 1.05, 3.2, 3.5), (.22, .95, 1.05, 8), EX[4]]:
        print(l, [i + 1 for i in pairs(l)])
