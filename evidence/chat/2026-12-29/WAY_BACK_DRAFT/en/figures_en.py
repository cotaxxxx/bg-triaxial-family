"""Figures of "The Way Back to the Ball", English labels.  Floating point, illustrations only.
    python3 figures_en.py     needs NumPy, SciPy and Matplotlib"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "axes.labelsize": 10, "axes.titlesize": 10,
    "legend.fontsize": 9, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5, "axes.spines.top": False, "axes.spines.right": False,
    "axes.unicode_minus": False, "legend.frameon": False, "savefig.bbox": "tight", "pdf.fonttype": 42})
BL, OR, GR, GN = "#0B4F9E", "#B3470F", "#555555", "#2F7D4F"
H = .125; U = np.arange(-46, 46, H); Y = np.exp(U); L1 = np.log1p(Y)

def A(a, s):                                  # A_i(s) for all i, a = log semi-axes
    d = len(a); R = 2 * (a[None, :] - a[:, None])[:, :, None] + U; g = np.logaddexp(0, R)
    e = -(d + 1) / 2 * L1 + (d / 2 - 1) * np.log1p((1 - s) * Y) + U
    return d / 2 * H * np.exp(e - .5 * (g.sum(1) - g[np.arange(d), np.arange(d)])).sum(1)
def grad(a): return (A(a, 0) - A(-a, 0)) / len(a)
def C(a): return A(a, 0) - 1 / len(a)
def S(a): return A(a, 1) - 1 / (len(a) - 1)
def B(s, d):
    w = lambda x: np.sin(x) ** (d - 2)
    return quad(lambda x: w(x) * np.sin(x) ** 2 / (1 - s * np.cos(x) ** 2), 0, np.pi)[0] / quad(w, 0, np.pi)[0] / (d - 1)
def back(l, rule=grad, T=16, n=1200):
    a = np.log(np.array(l, float)); a -= a.mean()
    s = solve_ivp(lambda t, x: -rule(x), (0, T), a, rtol=1e-9, atol=1e-11, dense_output=True); t = np.linspace(0, T, n); return t, s.sol(t).T, s.sol
def times(sol, T, i, f, n=1600):              # times at which f(a(t))[i] changes sign
    t = np.linspace(0, T, n); v = np.array([f(sol(x))[i] for x in t]); k = np.flatnonzero(np.diff(np.sign(v)))
    return [(brentq(lambda x: f(sol(x))[i], t[j], t[j + 1]), v[j + 1] > v[j]) for j in k]
def scale(a):                                 # the scale z of the earlier paper, d = 3
    la = a - a.max()
    Q = lambda p, x: 1.5 * H * np.exp(-p * L1 + U - .5 * np.logaddexp(0, 2 * (la - x)[:, None] + U).sum(0)).sum()
    al = np.exp(brentq(lambda x: Q(1, x) - 1 / 3, -30, 0, xtol=1e-11)); be = np.exp(brentq(lambda x: Q(1.5, x) - .5, -30, 0, xtol=1e-11)); l = np.exp(la[:2])
    return np.where(l <= al, l / al, np.where(l <= be, 1 + (l - al) / (be - al), 2 + (l - be) / (1 - be)))
LAM, EPS = 10, .02
def other(a): e = np.exp(-LAM * (a - a.min())); return 1 / 3 - e / e.sum() + EPS * grad(a)

def fig0():                                   # five moments of fig1's way: side view, and the section across the longest axis
    T = 4; sol = back((1, 1.4, 60), T=T)[2]; tm = (1.0, 1.64, 2.1, 2.63, 4.0); fig, ax = plt.subplots(2, 5, figsize=(7.4, 3.3), gridspec_kw=dict(height_ratios=(.62, 1)))
    for k, t in enumerate(tm):
        a = sol(t); l = np.exp(a); c, s = C(a), S(a); n = 1; u, v = ax[:, k]
        u.add_patch(matplotlib.patches.Ellipse((0, 0), 2 * l[2] / l[2], 2 * l[1] / l[2], fc="#e3e7ea", ec=GR, lw=.9)); u.set_xlim(-1.12, 1.12); u.set_ylim(-1.05, 1.05)
        q = l[:2] / l[1]; v.add_patch(matplotlib.patches.Ellipse((0, 0), 2 * q[0], 2, fc="#e3e7ea", ec=GR, lw=.9)); v.plot(0, 0, "o", color="k", ms=4)
        for i, col, m in ((1, GN, "o"), (0, OR, "s")):
            if c[i] > 0 > s[i]:
                r = np.sqrt(brentq(lambda z: A(a, z)[i] - B(z, 3), 0, 1)) * q[i]; n += 2; p = np.array([-r, r]); v.plot(*((p * 0, p) if i else (p, p * 0)), m, color=col, ms=6, ls="none"); print("fig0", t, "axis", i, "fraction", round(r / q[i], 3))
        print("fig0", t, "semi-axes", l.round(3), "points", n); v.set_xlim(-1.12, 1.12); v.set_ylim(-1.12, 1.12); v.set_xlabel(f"{n} point" + "s" * (n > 1), fontsize=11, labelpad=2)
        for x in (u, v): x.set_aspect("equal"); x.set_xticks([]); x.set_yticks([]); [z.set_visible(False) for z in x.spines.values()]
    ax[0, 0].set_ylabel("side view"); ax[1, 0].set_ylabel("section")
    h = [plt.Line2D([], [], color=k, marker=m, ls="none", ms=6, label=n) for k, m, n in (("k", "o", "centre (always there)"), (GN, "o", "pair on the middle axis"), (OR, "s", "pair on the shortest axis"))]
    fig.legend(handles=h, loc="lower center", ncols=3); fig.tight_layout(rect=(0, .08, 1, 1), h_pad=.4, w_pad=.6); fig.savefig("wb_en_fig0_story.pdf"); fig.savefig("/tmp/fig0_en.png", dpi=130); plt.close(fig)

def fig1():
    T = 4; t, X, sol = back((1, 1.4, 60), T=T); fig, (p, q) = plt.subplots(1, 2, figsize=(7.4, 3.1))
    for i, (c, n) in enumerate(((OR, "shortest axis"), (GN, "middle axis"), (BL, "longest axis"))): p.plot(t, np.exp(X[:, i]), color=c, lw=1.8, label=n)
    p.set_yscale("log"); p.set_yticks([.3, 1, 3, 10]); p.set_yticklabels(["0.3", "1", "3", "10"]); p.minorticks_off(); p.set_xlabel("time"); p.set_ylabel("length of semi-axis (log scale)"); p.legend(loc="upper right"); p.set_title("The shape returns to the ball")
    for i, c, n in ((1, GN, "middle axis"), (0, OR, "shortest axis")):
        b, e = times(sol, T, i, C)[0][0], times(sol, T, i, S)[0][0]; print("fig1", n, "birth", round(b, 3), "exit", round(e, 3))
        x = np.linspace(b, e, 160)[1:-1]; r = [np.sqrt(brentq(lambda s: A(sol(z), s)[i] - B(s, 3), 0, 1)) for z in x]; assert np.all(np.diff(r) > 0)
        q.plot(np.r_[b, x, e], np.r_[0, r, 1], color=c, lw=1.8, label=n); q.plot([b, e], [0, 1], "o", color=c, ms=5, mfc="white", clip_on=False, zorder=5)
    q.plot([0, T], [0, 0], color="k", lw=1.6); q.set_xlim(0, T); q.set_ylim(0, 1); q.set_yticks([0, 1]); q.set_yticklabels(["centre", "surface"]); q.set_xlabel("time"); q.legend(loc="center right", title="pair on the", title_fontsize=9); q.set_title("Each pair is born once and leaves once"); fig.tight_layout(w_pad=2); fig.savefig("wb_en_fig1_way.pdf"); plt.close(fig)

def fig3():
    Rg = [(((0,0),(0,1),(1,1)),1),(((1,1),(1,2),(2,2)),5),(((2,2),(2,3),(3,3)),1),(((0,1),(0,2),(1,2),(1,1)),3),(((1,2),(1,3),(2,3),(2,2)),3),(((0,2),(0,3),(1,3),(1,2)),1)]
    fig, ax = plt.subplots(1, 2, figsize=(7.4, 3.8))
    for x in ax:
        for r, c in Rg: x.add_patch(plt.Polygon(r, fc={1: "#eceff1", 3: "#dbe6f3", 5: "#f9d3b4"}[c], ec="white", lw=1.4))
        x.plot([0, 3], [0, 3], color=GR, lw=1); x.set_xlim(-.09, 3.1); x.set_ylim(-.09, 3.1); x.set_aspect("equal"); x.set_xticks(range(4)); x.set_yticks(range(4)); x.set_xlabel("scale of the shortest axis, $z_1$"); x.set_ylabel("scale of the middle axis, $z_2$")
        x.plot(3, 3, "o", ms=7, color="k"); x.annotate("ball", (3, 3), (2.85, 2.35), ha="center", va="center", arrowprops=dict(arrowstyle="-", lw=.8, shrinkB=5))
    def way(x, Z, c, at):
        x.plot(Z[:, 0], Z[:, 1], color=c, lw=1.7); x.plot(*Z[0], "o", ms=4, color=c); s = np.r_[0, np.cumsum(np.hypot(*np.diff(Z, axis=0).T))]; P = lambda q: np.array([np.interp(q * s[-1], s, Z[:, i]) for i in (0, 1)])
        for q in at: x.annotate("", P(q + .012), P(q - .012), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.1, mutation_scale=11, shrinkA=0, shrinkB=0))
    for l in ((1, 1.4, 60), (1, 3, 60), (1, 8, 60), (1, 20, 90), (1, 40, 60), (1, 2, 12)): way(ax[0], np.array([scale(z) for z in back(l, n=500)[1]]), BL, (.45,))
    t0 = brentq(lambda t: scale(np.array([0, 3, 3 + t]))[1] - 2.03, .05, 5); a = np.array([0, 3, 3 + t0]); a -= a.mean()
    s = solve_ivp(lambda t, x: other(x), (0, 60), a, rtol=1e-9, atol=1e-11, dense_output=True); ts = np.arange(0, 60, .25); k = next(t for t in ts if scale(s.sol(t))[1] < 1.45)
    Z = np.array([scale(z) for z in back(np.exp(s.sol(k)), other, k + 40, 1500)[1]]); way(ax[1], Z, OR, (.07, .24, .42, .75)); print("fig3 start", np.exp(s.sol(k) - s.sol(k).min())); j = np.flatnonzero(np.diff(np.sign(Z[:, 1] - 2))); print("fig3 crossings of z2 = 2 at z1 =", Z[j, 0].round(3))
    for m, xy, w in zip(j, ((.42, 2.55), (.98, 2.33), (2.42, 1.45)), ("(i) leaves", "(ii) returns", "(iii) leaves")):
        ax[1].plot(Z[m, 0], 2, "o", ms=5.5, mfc="white", mec="k", zorder=5); ax[1].annotate(w, (Z[m, 0], 2), xy, ha="center", va="center", fontsize=9.5, arrowprops=dict(arrowstyle="-", lw=.8, shrinkB=4))
    ax[0].set_title("The way back of this paper"); ax[1].set_title("An example with a changed rule"); fig.tight_layout(w_pad=2); fig.savefig("wb_en_fig3_map.pdf"); plt.close(fig)

def fig2():
    fig, ax = plt.subplots(1, 5, figsize=(7.4, 1.9), sharey=True); seen = []
    for x, l in zip(ax, ((1, 1.152, 2.009, 61.947), (1, 1.745, 2.726, 65.49), (1, 12.467, 13.907, 584.861), (1, 1.09, 6.896, 230.377), (1, 4.19, 11.969, 266.319))):
        T = 22; sol = back(l, T=T)[2]; ev = []
        for i in range(3):
            for f, k in ((C, "b"), (S, "e")): z = times(sol, T, i, f); assert len(z) == 1 and z[0][1]; ev.append((z[0][0], k, i))
        ev.sort(); w = "".join("(" if k == "b" else ")" for _, k, _ in ev); seen.append(w); n = [1]
        for m, (t, k, i) in enumerate(ev):
            n.append(n[-1] + (2 if k == "b" else -2))
            if k == "e": s = next(q for q, e in enumerate(ev) if e[1:] == ("b", i)); x.plot([s + 1, m + 1], [i, i], color=(OR, GN, BL)[i], lw=5, solid_capstyle="butt")
        x.set_title("–".join(map(str, n)), fontsize=8.5); x.set_xlim(.4, 6.6); x.set_ylim(-.6, 2.6); x.set_xticks(range(1, 7)); x.tick_params(axis="y", length=0)
    ax[0].set_yticks(range(3)); ax[0].set_yticklabels(["shortest\naxis", "third\nlongest", "second\nlongest"]); ax[2].set_xlabel("order of the events"); print("fig2 words", seen, len(set(seen))); fig.tight_layout(w_pad=.8); fig.savefig("wb_en_fig2_orders.pdf"); plt.close(fig)

if __name__ == "__main__": fig0(); fig1(); fig2(); fig3()
