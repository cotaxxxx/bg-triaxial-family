"""Figures of research note 01, Japanese and English.  Floating point, illustrations only.
    python3 note01_figures.py ja OUTDIR      python3 note01_figures.py en OUTDIR
needs NumPy, SciPy, mpmath, Matplotlib (and the font Noto Sans CJK JP for ja), and gravity_note01.py, note01_tables.py beside it"""
import sys, os, warnings, numpy as np, mpmath as mp, matplotlib
matplotlib.use("Agg"); warnings.simplefilter("ignore")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from scipy.integrate import quad
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gravity_note01 import pull, flat, long
from note01_tables import W, S, dn, prof, hrev
JA, OUT = sys.argv[1] == "ja", sys.argv[2]
t = lambda ja, en: ja if JA else en
plt.rcParams.update({"font.family": ["Noto Sans CJK JP", "DejaVu Sans"] if JA else ["DejaVu Sans"], "font.size": 12 if JA else 11, "axes.titlesize": 12 if JA else 11, "axes.labelsize": 12 if JA else 11,
    "legend.fontsize": 11, "xtick.labelsize": 10, "ytick.labelsize": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "axes.unicode_minus": False, "savefig.bbox": "tight", "savefig.dpi": 300})
BL, OR, GN, GY, FC, PU, DK = "#0B4F9E", "#B3470F", "#1b6b52", "#555555", "#e6ebf0", "#7a3b8f", "#4d4d4d"
TYPES = [(-.5, t("中が重い", "centre-heavy"), OR), (0, t("一様", "uniform"), BL), (.5, t("外が重い", "surface-heavy"), GN)]
IN, EX = t("境界内", "inside"), t("境界外", "outside")
h = lambda s, R, d: pull(s * flat(R)[0], flat(R), dn(d))
roots = lambda R, d: (lambda v: [brentq(lambda s: h(s, R, d) - W, S[i], S[i + 1]) for i in range(len(S) - 1) if v[i] * v[i + 1] < 0])([h(s, R, d) - W for s in S])
Rat = lambda s, d: brentq(lambda R: h(s, R, d) - W, 1 - 1e-9, 40)
def save(fig, n): fig.savefig(os.path.join(OUT, "note01_%s%s.png" % ("" if JA else "en_", n))); plt.close(fig)

def fig1():
    st = {-.5: (1.3, 3.659, 4.6, 6.), 0: (1.3, 2.5, 3.87546, 4.6), .5: (1.3, 2.9, 4.05, 4.7)}
    fig, axs = plt.subplots(3, 4, figsize=(9.6, 4.9), gridspec_kw=dict(wspace=.04, hspace=.02, left=.13, right=.995, top=.93, bottom=.01))
    for i, (d, nm, c) in enumerate(TYPES):
        for k, R in enumerate(st[d]):
            ax = axs[i, k]; a, _, b = flat(R); ax.add_patch(Ellipse((0, 0), 2 * a, 2 * b, fc=FC, ec=GY, lw=1.2)); ax.plot([0, 0], [-1.05, 1.05], color=GY, lw=.8, ls=(0, (4, 3)))
            if d == 0 and k == 2: ax.plot([-a, a], [0, 0], color=c, lw=4, solid_capstyle="butt")
            else:
                for z in ([1.] if d < 0 and k == 1 else roots(R, d)): ax.plot([z * a, -z * a], [0, 0], "o", color=c, ms=6.5, mec="white", zorder=5)
            ax.plot(0, 0, "x", color="k", ms=6, mew=1.6, zorder=6); ax.set(xlim=(-1.95, 1.95), ylim=(-1.12, 1.12), aspect="equal"); ax.axis("off")
        axs[i, 0].text(-2.1, 0, nm, color=c, ha="right", va="center")
    fig.text(.56, .96, t("→　潰していく　→", "→  flatter  →"), ha="center"); save(fig, "fig0_sections")

def fig2():
    sg = np.r_[np.linspace(.01, 1, 60), np.linspace(1.004, 1.6, 50)]; fig, axs = plt.subplots(2, 3, figsize=(10, 7), sharey="row")
    for j, (d, nm, c) in enumerate(TYPES):
        Rs, Rc = Rat(1., d), Rat(1e-6, d); Rm = (Rs + Rc) / 2; ax = axs[0, j]; ax.axvspan(0, 1, color=FC, lw=0); ax.axhline(1, color=GY, lw=1.2, ls=(0, (5, 3)))
        for R in (1.5, Rm, 6.5):
            m = R == Rm; ax.plot(sg, [h(s, R, d) / W for s in sg], color=c, lw=2.4 if m else 1.3, alpha=1 if m else .75); up = not (R == 6.5 or (m and d > 0))
            ax.text(.1, h(.2, R, d) / W + (.07 if up else -.06), f"{R:.1f}", color=c, fontsize=10, va="bottom" if up else "top")
        if d == 0: ax.plot([0, 1], [1, 1], color="k", lw=5, alpha=.35, solid_capstyle="butt")
        p = roots(Rm, d) if d else [1.]; ax.plot(p, [1] * len(p), "o", color="k", ms=7, mec="white", zorder=5)
        ax.set(xlim=(0, 1.7), ylim=(0, 2.6), xlabel=t("位置（表面 = 1）", "position (surface = 1)"), title=nm); ax.set_xticks([0, .5, 1, 1.5])
        ax = axs[1, j]; ax.axhspan(0, 1, color=FC, lw=0); ax.axhline(1, color=GY, lw=1); so, si = np.linspace(1.0005, 1.299, 40), np.linspace(.002, .9995, 60); ax.plot([Rat(s, d) for s in so], so, color=c, lw=2.4)
        if d: ax.plot([Rat(s, d) for s in si], si, color=c, lw=2.4)
        else: ax.plot([Rs, Rs], [0, 1], color=c, lw=2.4, ls=":")
        ax.set(xlim=(1, 6), ylim=(0, 1.4), xlabel=t("長い半径 ÷ 短い半径", "long radius ÷ short radius")); ax.set_xticks([1, 2, 3, 4, 5, 6])
    axs[0, 0].set_ylabel(t("重力 ÷ 遠心力", "gravity ÷ centrifugal force")); axs[1, 0].set_ylabel(t("つり合う所の位置（表面 = 1）", "balance position (surface = 1)"))
    axs[0, 0].text(.06, .12, IN); axs[0, 0].text(1.06, 2.38, EX); axs[1, 0].text(5.9, 1.05, EX, ha="right"); axs[1, 0].text(5.9, .9, IN, ha="right")
    axs[1, 0].text(1.3, .25, t("表面を通って\n中心へ行く", "through the surface\nto the centre"), color=OR); axs[1, 1].text(1.2, .35, t("いっせいに\nつり合い、次は\n中心だけ", "all balance\nat once, then\nonly the centre"), color=BL)
    axs[1, 2].text(3.35, .2, t("中心で生まれ\n表面で出会って\n消える", "born at the\ncentre, meet at\nthe surface\nand vanish"), color=GN); fig.tight_layout(); save(fig, "fig1_types")

def fig3():
    yy = np.linspace(0, 1, 2001); w2 = lambda L, n: 4 / 3 / (L * quad(prof(n), -1, 1)[0]); asp = lambda L, n: L / np.sqrt(w2(L, n) * max(prof(n)(yy)))
    fig, axs = plt.subplots(2, 3, figsize=(10, 5.6), gridspec_kw=dict(height_ratios=[.6, 1]))
    for j, (n, nm, c) in enumerate(((-.6, t("端が細い", "thin ends"), OR), (0, t("楕円体", "ellipsoid"), BL), (2, t("端が太い", "full ends"), GN))):
        La = lambda s: brentq(lambda L: hrev(s, L, n) - W, .75, 6); Ls = La(1.); z = np.linspace(-1, 1, 801); r = np.sqrt(w2(Ls, n) * prof(n)(z)); ax = axs[0, j]; ax.fill_between(z * Ls, -r, r, color=FC)
        for q in (r, -r): ax.plot(z * Ls, q, color=GY, lw=1.2)
        ax.plot([-Ls, Ls], [0, 0], "o", color=c, ms=7, mec="white"); ax.plot([0, 0], [-1.25, 1.25], color=GY, lw=.8, ls=(0, (4, 3))); ax.set(xlim=(-2.1, 2.1), ylim=(-1.3, 1.3), aspect="equal"); ax.axis("off"); ax.set_title(nm, loc="center")
        ax = axs[1, j]; ax.axhspan(0, 1, color=FC, lw=0); ax.axhline(1, color=GY, lw=1); so, si = np.linspace(1.001, 1.3, 25), np.linspace(.01, .999, 40); ax.plot([asp(La(s), n) for s in so], so, color=c, lw=2.4)
        if n: ax.plot([asp(La(s), n) for s in si], si, color=c, lw=2.4)
        else: ax.plot([asp(Ls, n)] * 2, [0, 1], color=c, lw=2.4, ls=":")
        ax.set(xlim=(1, 3), ylim=(0, 1.4), xlabel=t("長さ ÷ いちばん太い所の幅", "length ÷ greatest width"))
    axs[1, 0].set_ylabel(t("つり合う所の位置\n（先端 = 1）", "balance position\n(tip = 1)")); fig.tight_layout(); save(fig, "fig2_shapes")

# angle energy of the earlier paper, pair on the short axis of a flattened ball
def P(s, f):
    q = s * s - 1
    if q > 1e-12: X = 1 / q; return quad(lambda v: 2 * X * v * v * f(X * (1 - v * v)) / (1 + X * (1 - v * v)) ** 2, 0, 1, limit=800, epsabs=1e-14, epsrel=1e-12, points=[min(.999999, (X + 1) ** -.5)])[0]
    return quad(lambda w: 2 * w * np.sqrt(1 - (1 - w * w) / w ** 2 * q) * f((1 - w * w) / w ** 2), 1e-12, 1, limit=800, epsabs=1e-14, epsrel=1e-12)[0]
aD = lambda s, R: 1.5 * s * P(s, lambda x: 1 / (1 + R * R * x))
aE = lambda s: .5 if s == 1 else 1 / (2 * s) + (s * s - 1) / (4 * s * s) * np.log((1 + s) / abs(1 - s))
aR = lambda s: brentq(lambda R: (aD(s, R) - aE(s)) / s, 2 / 3 ** .5 + 1e-7, 2.9468370702, xtol=1e-14)

def fig4():
    spd = lambda s, d, e=1e-3: abs(2 * e / np.log(Rat(s - e, d) / Rat(s + e, d)))
    fig, ax = plt.subplots(figsize=(7.4, 4.4)); ax.axvspan(.8, 1, color=FC, lw=0); ax.axvline(1, color=GY, lw=1); so, si = np.linspace(1.0015, 1.28, 40), np.linspace(.8, .9985, 40)
    for (d, nm, c), ls in zip(TYPES, ("--", "-", (0, (6, 2, 1, 2)))):
        ax.plot(so, [spd(s, d) for s in so], color=c, lw=2.2, ls=ls)
        if d: ax.plot(si, [spd(s, d) for s in si], color=c, lw=2.2, ls=ls)
    sv = np.r_[np.linspace(.8, .95, 16), 1 - np.geomspace(.04, 1e-5, 30)]; va = lambda s: (lambda e: 2 * e / np.log(aR(s - e) / aR(s + e)))(min(1e-3, abs(s - 1) * .05)); lo, hi = [va(s) for s in sv], [va(2 - s) for s in sv[::-1]]
    ax.plot(np.r_[sv, 1, (2 - sv)[::-1]], np.r_[lo, 0, hi], color=DK, lw=2, ls=":"); ax.set(xlim=(.8, 1.28), ylim=(0, 1.8), xlabel=t("つり合う所の位置（表面 = 1）", "balance position (surface = 1)"), ylabel=t("動く速さ", "speed")); ax.set_xticks([.8, .9, 1, 1.1, 1.2])
    ax.text(.99, 1.67, IN, ha="right"); ax.text(1.01, 1.67, EX); ax.text(.885, 1.38, TYPES[0][1], color=OR); ax.text(.81 if JA else .885, 1.23 if JA else 1.0, TYPES[2][1], color=GN); ax.text(1.275, .38, t("重力：三本は、ほぼ同じ", "gravity: all three nearly equal"), ha="right"); ax.text(1.115, 1.12 if JA else 1.0, t("論文の角エネルギー", "angle energy of\nthe earlier paper"), color=DK)
    ax.annotate(t("角エネルギーだけ\n0 になる", "only the angle\nenergy reaches 0"), (1, .005), (.87, .2), color=DK, ha="center", arrowprops=dict(arrowstyle="-", color=DK, lw=1)); save(fig, "fig3_speed")

def fig5():
    mp.mp.dps = 20; w = mp.mpf(4) / 3 / mp.mpf("1.3") ** 3; q2 = lambda L: mp.mpf(4) / 3 / (L * mp.mpf(16) / 15)
    def H(s, L):                                           # pointed body, outside only
        f = lambda y: 1 - (s - y) * L / mp.sqrt(((s - y) * L) ** 2 + q2(L) * (1 - y * y) ** 2 + mp.mpf(10) ** -70); return 2 * L * mp.quad(f, [-1, 0, mp.mpf(".9")] + [1 - mp.mpf(10) ** -k for k in range(2, 14)] + [1]) / (s * L)
    Lt = mp.findroot(lambda L: H(mp.mpf(1) + mp.mpf(10) ** -15, L) - w, (1.5, 1.7)); x = [10. ** -k for k in np.arange(1, 8.01, .5)]
    def pt(e):
        s, d, k = 1 + mp.mpf(e), mp.mpf(e) / 100, mp.mpf("1e-4"); L = mp.findroot(lambda L: H(s, L) - w, (Lt * mp.mpf(".99"), Lt * mp.mpf("1.01"))); return float(abs((H(s, L * (1 + k)) - H(s, L * (1 - k))) / (2 * k) / mp.mpf(1.5) / ((H(s + d, L) - H(s - d, L)) / (2 * d))))
    def el(e):
        s = 1 + e; g = lambda s, R: pull(s * long(R)[0], long(R), dn(0)); R = brentq(lambda R: g(s, R) - W, 1, 10); d = min(e * .05, 1e-3); hs = (g(s + d, R) - g(s - d, R)) / (2 * d) if e > 1e-4 else -4.
        return abs((g(s, R * np.exp(1e-4)) - g(s, R * np.exp(-1e-4))) / 2e-4 / hs)
    def an(e):
        s, R, c = 1 + e, aR(1 + e) if e > 1e-4 else 1.6783803310, 1 + max(e, 1e-3 if e <= 1e-4 else e); E2 = -1 / (2 * s * s) + np.log((1 + s) / e) / (2 * s ** 3) + (s * s - 1) / (4 * s * s) / (1 + s) - (1 + s) / (4 * s * s)
        return abs((aD(c, R * np.exp(1e-3)) - aD(c, R * np.exp(-1e-3))) / 2e-3 / ((aD(c + 5e-4, R) - aD(c - 5e-4, R)) / 1e-3 - E2))
    fig = plt.figure(figsize=(9.6, 4.3)); gs = fig.add_gridspec(2, 2, width_ratios=[.62, 1], wspace=.2, hspace=.1); z = np.linspace(-1, 1, 600)
    for j, (n, c, nm, L) in enumerate(((0, BL, t("楕円体：先が丸い", "ellipsoid: round tip"), long(2.25949)[0]), (-1, PU, t("紡錘：先がとがる", "spindle: pointed tip"), float(Lt)))):
        ax = fig.add_subplot(gs[j, 0]); r = np.sqrt(4 / 3 / (L * quad(prof(n), -1, 1)[0]) * prof(n)(z)); ax.fill_between(z * L, -r, r, color=FC)
        for q in (r, -r): ax.plot(z * L, q, color=GY, lw=1.2)
        ax.plot([0, 0], [-1.05, 1.05], color=GY, lw=.8, ls=(0, (4, 3))); ax.plot([-L, L], [0, 0], "o", color=c, ms=7, mec="white", zorder=5); ax.set(xlim=(-1.95, 1.95), ylim=(-1.2, 1.2), aspect="equal"); ax.axis("off"); ax.set_title(nm, loc="center", color=c, fontsize=11)
    ax = fig.add_subplot(gs[:, 1]); ve, vp, va = [el(e) for e in x], [pt(e) for e in x], [an(e) for e in x]; print("ellipsoid", np.round(ve, 4)); print("pointed", np.round(vp, 4)); print("angle", np.round(va, 4))
    ax.plot(x, ve, color=BL, lw=2.4); ax.plot(x, vp, color=PU, lw=2.4, ls="--"); ax.plot(x, va, color=DK, lw=2, ls=":"); ax.set_xscale("log"); ax.set(xlim=(1e-1, 1e-8), ylim=(0, .9), ylabel=t("外から近づく速さ", "speed, coming from outside"), xlabel=t("表面までの残りの隔たり（右へ行くほど近い）", "remaining distance to the surface (closer to the right)"))
    ax.set_xticks([1e-1, 1e-2, 1e-4, 1e-6, 1e-8]); ax.set_xticklabels(["0.1", "$10^{-2}$", "$10^{-4}$", "$10^{-6}$", "$10^{-8}$"])
    ax.text(1.2e-8, .2, t("重力、丸い先：0 にならない", "gravity, round tip: not 0"), color=BL, ha="right"); ax.text(1.2e-8, .015, t("重力、とがった先：0 へ", "gravity, pointed tip: towards 0"), color=PU, ha="right"); ax.text(2.5e-3, .5, t("論文の角エネルギー：0 へ", "angle energy (earlier paper): towards 0"), color=DK); save(fig, "fig4_tip")

if __name__ == "__main__": fig1(); fig2(); fig3(); fig4(); fig5()
