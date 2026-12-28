"""Figures of the paper.  Floating point, illustrations only; nothing here is used in a proof.
    python3 figures.py        writes the English (p5en_*) and Japanese (paper5_*) PDFs
Needs NumPy, SciPy, Matplotlib and the font Noto Sans CJK JP."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Arc
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
plt.rcParams.update({"font.family": ["Noto Sans CJK JP", "DejaVu Sans"], "font.size": 10, "axes.labelsize": 11, "axes.titlesize": 11,
    "legend.fontsize": 10, "xtick.labelsize": 9, "ytick.labelsize": 9, "axes.spines.top": False, "axes.spines.right": False,
    "axes.unicode_minus": False, "legend.frameon": False, "savefig.bbox": "tight", "pdf.fonttype": 42})
BL, OR, GR = "#0B4F9E", "#C44E00", "#555555"
U, W = leggauss(40)

def S(dphi, lam):
    """S(lambda) of (3); dphi(v) = phi'(arctan v)"""
    H = 1 / lam - lam
    e = np.concatenate([[0], np.geomspace(1e-4 / max(H, 1), 1, 140)])
    y = ((e[:-1, None] + e[1:, None]) / 2 + (e[1:, None] - e[:-1, None]) / 2 * U).ravel()
    w = ((e[1:, None] - e[:-1, None]) / 2 * W).ravel()
    t = y * (2 - y) / 2; s = H * t; q = dphi(s) / (2 * s * (1 + s * s))
    return 4 * lam**2 - 1 + 5 * (1 - lam**2) * (w @ (t**3 * q)) / (w @ (t**2 * q))

def zero(dphi):
    return np.exp(brentq(lambda l: S(dphi, np.exp(l)), np.log(1e-14), np.log(.5), xtol=1e-12))

COST = {"log": (lambda v: v), "sq": lambda v: 2 * np.arctan(v), "cos": lambda v: v / np.sqrt(1 + v * v), "sin": lambda v: 2 * v / (1 + v * v)}
T = {"ja": dict(a="(a) 重みは錐の体積", b="(b) 重みは錐の質量（濃い側が重い）", p="点", n="法線", v="視線", sq="θ²（角度エネルギー）", x2="軸比 λ（左ほど薄い）",
                ball="1（球）", x3="直角の近くでの増え方の強さ c", y3="もう一つの形の軸比", yes="もう一つの形がある", no="もう一つの形は\nない", pre="paper5"),
     "en": dict(a="(a) weight: volume of the cone", b="(b) weight: mass of the cone (dark = dense)", p="point", n="normal", v="line of sight", sq="θ² (angle energy)", x2="axis ratio λ (thinner to the left)",
                ball="1 (sphere)", x3="strength c of the growth near the right angle", y3="axis ratio of the second shape", yes="a second shape exists", no="no second\nshape", pre="p5en")}
Ls = np.geomspace(1e-4, 1, 500)[:-1]
CURVES = {k: [S(f, l) for l in Ls] for k, f in COST.items()}
ZERO = {k: zero(COST[k]) for k in ("sq", "cos", "sin")}
CS = np.concatenate([np.linspace(.004, .30, 60), np.linspace(.302, .3245, 24)])
ZC = np.array([zero(lambda v, c=c: v**c) for c in CS])
for lang, t in T.items():
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.9))
    a, b, p, th = 1.6, .95, np.array([-.45, -.18]), np.radians(52)
    bd = lambda s: np.array([a * np.cos(s), b * np.sin(s)])
    el = np.array([bd(s) for s in np.linspace(0, 2 * np.pi, 400)])
    for k, ax in enumerate(axs):
        if k:
            im = ax.imshow(np.tile(np.linspace(0, 1, 200), (2, 1)), extent=[-a, a, -b, b], cmap="Greys", vmin=-.15, vmax=1.9, aspect="auto", zorder=0)
            im.set_clip_path(Polygon(el, transform=ax.transData))
        ax.plot(*el.T, color="#222222", lw=1.6)
        x = bd(th); n = np.array([np.cos(th) / a, np.sin(th) / b]); n /= np.linalg.norm(n); d = x - p; d /= np.linalg.norm(d)
        ax.add_patch(Polygon([p, bd(th - .13), x, bd(th + .13)], color=BL, alpha=.25, lw=0, zorder=2))
        ax.plot(*np.c_[p, x], color=BL, lw=1.6, zorder=3); ax.plot(*np.c_[x, x + .62 * d], color=BL, lw=1.2, ls="--")
        ax.annotate("", xy=x + .68 * n, xytext=x, arrowprops=dict(arrowstyle="-|>", color=OR, lw=1.6)); ax.plot(*p, "o", color="#222222", ms=5, zorder=5)
        A = sorted(np.degrees([np.arctan2(d[1], d[0]), np.arctan2(n[1], n[0])])); ax.add_patch(Arc(x, .76, .76, theta1=A[0], theta2=A[1], color="#222222", lw=1.1))
        m = np.radians(sum(A) / 2); ax.text(x[0] + .50 * np.cos(m), x[1] + .50 * np.sin(m), "θ", ha="center", va="center")
        ax.text(p[0] - .08, p[1] - .05, t["p"], ha="right", va="top"); ax.text(x[0] + .78 * n[0] - .05, x[1] + .78 * n[1] + .02, t["n"], color=OR, ha="center", va="bottom")
        ax.text(x[0] + .72 * d[0] + .04, x[1] + .66 * d[1] - .02, t["v"], color=BL, ha="left", va="center")
        ax.set_xlim(-1.8, 2.45); ax.set_ylim(-1.1, 1.75); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t["ab"[k]], loc="left")
    fig.subplots_adjust(wspace=.02, left=.01, right=.99, top=.9, bottom=.01); fig.savefig(t["pre"] + "_fig1_definition.pdf"); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.4, 3.9))
    for k, lab, c, ls, lw in (("log", "−log cos θ", OR, "-", 2.4), ("sq", t["sq"], BL, "-", 2.4), ("cos", "1 − cos θ", GR, "--", 1.5), ("sin", "sin² θ", GR, ":", 1.8)):
        ax.plot(Ls, CURVES[k], ls, color=c, lw=lw, label=lab)
        if k in ZERO: ax.plot([ZERO[k]], [0], "o", color=c, ms=7, zorder=5)
    ax.axhline(0, color="#222222", lw=.9); ax.set_xscale("log"); ax.set_xlim(1e-4, 1.05); ax.set_ylim(-1.15, 3.2)
    ax.set_xticks([1e-4, 1e-3, 1e-2, 1e-1, 1]); ax.set_xticklabels(["0.0001", "0.001", "0.01", "0.1", t["ball"]])
    ax.set_xlabel(t["x2"]); ax.set_ylabel("S(λ)"); ax.legend(loc="upper left"); fig.savefig(t["pre"] + "_fig2_S.pdf"); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.4, 3.9))
    ax.plot(CS, ZC, color=BL, lw=2.4); ax.axvline(1 / 3, color=OR, lw=1.6, ls="--"); ax.axvspan(1 / 3, .5, color=OR, alpha=.10, lw=0)
    for c in (.1, .2, .3): ax.plot([c], [zero(lambda v: v**c)], "o", color=BL, ms=6)
    ax.set_yscale("log"); ax.set_xlim(0, .5); ax.set_ylim(3e-6, .05); ax.set_xticks([0, .1, .2, .3, 1 / 3, .4, .5]); ax.set_xticklabels(["0", "0.1", "0.2", "", "1/3", "0.4", "0.5"])
    ax.set_yticks([1e-5, 1e-4, 1e-3, 1e-2]); ax.set_yticklabels(["0.00001", "0.0001", "0.001", "0.01"]); ax.set_xlabel(t["x3"]); ax.set_ylabel(t["y3"])
    ax.text(.13, .0145, t["yes"], color=BL); ax.text(.418, 3e-4, t["no"], color="#8A3700", ha="center", va="center"); fig.savefig(t["pre"] + "_fig3_threshold.pdf"); plt.close(fig)
print({k: float(v) for k, v in ZERO.items()})
