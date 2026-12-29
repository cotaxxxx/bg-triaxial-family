"""Figures of the draft "Squeeze it, and they come in from outside".  Floating point, illustrations only.
    python3 figures.py     needs NumPy, SciPy, Matplotlib"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Circle
from scipy.integrate import quad
from scipy.optimize import brentq
plt.rcParams.update({"font.family": ["DejaVu Sans"], "font.size": 10, "axes.labelsize": 10, "axes.titlesize": 10,
    "legend.fontsize": 9, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5, "axes.spines.top": False, "axes.spines.right": False,
    "axes.unicode_minus": False, "legend.frameon": False, "savefig.bbox": "tight", "pdf.fonttype": 3})
BL, OR, GR, FC = "#0B4F9E", "#B3470F", "#555555", "#e6ebf0"

def P(s, fun):                                # integral of K (1+x)^-2 fun(x) over x > 0, any s > 0
    S = s * s - 1
    if S > 1e-12:
        X = 1 / S
        return quad(lambda v: 2 * X * v * v * fun(X * (1 - v * v)) / (1 + X * (1 - v * v)) ** 2, 0, 1, limit=800, epsabs=1e-14, epsrel=1e-12, points=[min(.999999, (X + 1) ** -.5)])[0]
    return quad(lambda w: 2 * w * np.sqrt(1 - (1 - w * w) / w ** 2 * S) * fun((1 - w * w) / w ** 2), 1e-12, 1, limit=800, epsabs=1e-14, epsrel=1e-12)[0]
def pull(s, a, b): return 1.5 * s * P(s, lambda x: 1 / np.sqrt((1 + a * x) * (1 + b * x)))
def push(s): return .5 if s == 1 else 1 / (2 * s) + (s * s - 1) / (4 * s * s) * np.log((1 + s) / abs(1 - s))
def f1(s, a, b): return pull(s, a, b) - push(s)
FLAT = lambda R: (R * R, R * R)               # flattened ball, short axis
LONG = lambda R: (1, R * R)                   # stretched ball, a short axis
def Rof(s, shape, lo, hi): return brentq(lambda R: f1(s, *shape(R)) / s, lo, hi, xtol=1e-14)
RB, RS, RI = 2.9468370702, 1.6783803310, 2 / 3 ** .5
y = lambda s: np.asarray(s) / (1 + np.asarray(s))

def fig1():
    yy = np.linspace(.01, .985, 140); sg = yy / (1 - yy); Rg = np.array([Rof(s, FLAT, RI + 1e-7, RB + .01) for s in sg]); assert np.all(np.diff(Rg) < 0)
    st = [(RI, None, "at infinity"), (Rof(1.5, FLAT, RI + 1e-7, RB), 1.5, "approaching"), (RS, 1, "at the surface"), (Rof(.5, FLAT, RI + 1e-7, RB), .5, "inside"), (RB, 0, "vanishing")]
    fig = plt.figure(figsize=(7.2, 5.2)); gs = fig.add_gridspec(2, 5, height_ratios=[1, 1.75], hspace=.1, wspace=.05)
    for i, (R, s, t) in enumerate(st):
        ax = fig.add_subplot(gs[0, i]); z = R ** (-2 / 3); ax.add_patch(Ellipse((0, 0), 2 * R * z, 2 * z, fc=FC, ec=GR, lw=1.2))
        if s is None:
            for q in (1, -1): ax.annotate("", (0, q * 1.25), (0, q * 2.05), arrowprops=dict(arrowstyle="-|>", color=OR, lw=1.8))
        else: ax.plot([0, 0] if s else [0], [s * z, -s * z] if s else [0], "o", color=OR, ms=6.5, mec="white")
        ax.set(xlim=(-1.6, 1.6), ylim=(-2.1, 2.1), aspect="equal"); ax.axis("off"); ax.set_title(t)
    ax = fig.add_subplot(gs[1, :]); ax.axhspan(0, .5, color=FC, lw=0); ax.axhline(.5, color=GR, lw=1.2)
    ax.plot(np.r_[RB, Rg, RI], np.r_[0, yy, 1], color=BL, lw=2.2)
    for R, s, _ in st: ax.plot(R, 1 if s is None else y(s), "o", color=OR, ms=6.5, mec="white", clip_on=False, zorder=5)
    ax.set_xlim(1, 3.15); ax.set_ylim(0, 1); ax.set_yticks([0, y(.5), .5, y(2), y(5), 1]); ax.set_yticklabels(["centre", "0.5", "1 (surface)", "2", "5", "infinity"])
    ax.set_xticks([1, 1.5, 2, 2.5, 3]); ax.set_xticklabels(["1 (ball)", "1.5", "2", "2.5", "3"]); ax.set_xlabel("long radius ÷ short radius   (flatter to the right)"); ax.set_ylabel("position of the pair (surface = 1)")
    ax.text(3.1, .555, "outside", ha="right", va="center"); ax.text(3.1, .445, "inside", ha="right", va="center")
    for x, v, t, h in ((RB - .04, .05, "2.947", "right"), (RS - .02, .545, "1.678", "left"), (RI + .04, .95, "1.155", "left")): ax.text(x, v, t, color=OR, ha=h)
    fig.savefig("oi_en_fig1_life.pdf"); fig.savefig("/tmp/en_f1.png", dpi=130); plt.close(fig)

def fig2():                                   # pull and push along the short axis
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.7), sharey=True); s = np.unique(np.r_[np.linspace(.02, 3, 150), 1 - np.geomspace(1e-4, .1, 20), 1 + np.geomspace(1e-4, .1, 20)])
    for ax, R, t in zip(axs, (1.1, 1.3, 2.2), ("slightly flattened (1.1)", "a little more (1.3)", "still more (2.2)")):
        a = FLAT(R); ax.axvspan(0, 1, color=FC, lw=0); ax.plot(s, [pull(z, *a) for z in s], color=BL, lw=2, label="pull"); ax.plot(s, [push(z) for z in s], color=OR, lw=2, ls="--", label="push")
        if R > RI: r = brentq(lambda z: f1(z, *a) / z, 1e-3, 50); ax.plot(r, push(r), "o", color="k", ms=6, zorder=5); print("fig2", R, "balance at", round(r, 4))
        ax.set_xlim(0, 3); ax.set_ylim(0, .95); ax.set_xticks([0, 1, 2, 3]); ax.set_title(t); ax.set_xlabel("position from the centre"); ax.text(.5, .86, "inside", ha="center", fontsize=8.5); ax.text(1.55, .86, "outside", ha="center", fontsize=8.5)
    axs[0].set_ylabel("size of the force"); h, l = axs[0].get_legend_handles_labels(); h.append(plt.Line2D([], [], color="k", marker="o", ls="none", ms=6)); l.append("balance point (pair)")
    fig.legend(h, l, loc="lower center", ncols=3); fig.tight_layout(rect=(0, .09, 1, 1)); fig.savefig("oi_en_fig2_forces.pdf"); fig.savefig("/tmp/en_f2.png", dpi=130); plt.close(fig)

def fig3():                                   # speed of the pair near the surface
    sp = np.r_[np.linspace(.6, .9, 40), 1 - np.geomspace(.1, 1e-5, 60), 1 + np.geomspace(1e-5, .1, 60), np.linspace(1.1, 1.2, 25)]; sp = np.unique(sp); v = []
    for s in sp: h = min(1e-3, abs(s - 1) * .05); v.append(2 * h / np.log(Rof(s - h, FLAT, RI + 1e-7, RB) / Rof(s + h, FLAT, RI + 1e-7, RB)))
    v = np.array(v); i = np.searchsorted(sp, 1); fig, ax = plt.subplots(figsize=(6.2, 3.1)); ax.axvspan(.6, 1, color=FC, lw=0); ax.axvline(1, color=GR, lw=1.2)
    ax.plot(np.r_[sp[:i], 1, sp[i:]], np.r_[v[:i], 0, v[i:]], color=BL, lw=2.2); ax.plot(1, 0, "o", color=OR, ms=7, mec="white", clip_on=False, zorder=5)
    ax.set_xlim(.6, 1.2); ax.set_ylim(0, 2.4); ax.set_xticks([.6, .7, .8, .9, 1, 1.1, 1.2]); ax.set_xticklabels(["0.6", "0.7", "0.8", "0.9", "1 (surface)", "1.1", "1.2"]); ax.set_xlabel("position of the pair (surface = 1)"); ax.set_ylabel("speed of the pair")
    ax.text(.985, 2.15, "inside", ha="right"); ax.text(1.015, 2.15, "outside"); ax.annotate("speed 0 at the surface", (.993, .03), (.8, .25), color=OR, ha="center", va="center", arrowprops=dict(arrowstyle="-", color=OR, lw=1))
    fig.savefig("oi_en_fig3_speed.pdf"); fig.savefig("/tmp/en_f3.png", dpi=130); plt.close(fig)

def fig4():                                   # stretched ball: the ring, seen along the long axis
    hi = 5.7760; st = [(Rof(s, LONG, (5 / 3) ** .5 + 1e-7, hi), s) for s in (2, 1.4, 1, .5)]; fig, axs = plt.subplots(1, 4, figsize=(7.2, 2.2))
    for ax, (R, s) in zip(axs, st):
        ax.add_patch(Circle((0, 0), 1, fc=FC, ec=GR, lw=1.2)); ax.add_patch(Circle((0, 0), s, fc="none", ec=OR, lw=2.2, ls="-", zorder=3)); ax.plot(0, 0, "o", color="k", ms=3.5); ax.set(xlim=(-2.15, 2.15), ylim=(-2.15, 2.15), aspect="equal"); ax.axis("off"); ax.set_title(f"ratio {R:.2f}", y=-.14); print("fig4", R, s)
    fig.savefig("oi_en_fig4_ring.pdf"); fig.savefig("/tmp/en_f4.png", dpi=130); plt.close(fig)

if __name__ == "__main__": fig1(); fig2(); fig3(); fig4()
