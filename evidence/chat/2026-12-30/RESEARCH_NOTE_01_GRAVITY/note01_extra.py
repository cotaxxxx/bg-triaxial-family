"""Further runs of research note 01: surface-heavy bodies at other spins, density highest in between, pointed tips, direct sum.  python3 note01_extra.py"""
import numpy as np, mpmath as mp
from scipy.optimize import brentq
from gravity_note01 import pull, flat, long
from note01_tables import W, S, dn, roots
def surface_heavy():
    for d in (.25, .5, .75):
        for s0 in (1.1, 1.3, 1.6):
            w = 4 / 3 / s0 ** 3
            for nm, sh in (("flattened", flat), ("stretched", long)):
                f = lambda R, s: pull(s * sh(R)[0], sh(R), dn(d)) - w
                Rs = brentq(lambda R: f(R, 1.), 1, 60); born = "already in the ball" if f(1., 1e-6) <= 0 else "%.4f" % brentq(lambda R: f(R, 1e-6), 1, 60)
                print("surface-heavy d", d, "ball balance", s0, nm, "surface R %.4f" % Rs, "inner point born:", born, "just before:", roots(lambda s: f(Rs * .995, s), S))
def between():
    mean = .6 + 2.6 * 3 / 5 - 2.4 * 3 / 7; r = lambda m2: (.6 + 2.6 * m2 - 2.4 * m2 * m2) / mean
    F = lambda R, s: pull(s * flat(R)[0], flat(R), r) - W
    print("densest in between: centre R %.4f surface R %.4f" % (brentq(lambda R: F(R, 1e-6), 1, 40), brentq(lambda R: F(R, 1.), 1, 40)))
    for R in (2.5, 3.7, 3.8, 4.1, 4.28, 4.3): print("   R", R, roots(lambda s: F(R, s), S))
def pointed():                                          # radius proportional to 1 - y^2
    mp.mp.dps = 20; w = mp.mpf(4) / 3 / mp.mpf("1.3") ** 3; q2 = lambda L: mp.mpf(4) / 3 / (L * mp.mpf(16) / 15)
    def H(s, L):
        s, L = mp.mpf(s), mp.mpf(L); f = lambda y: 0 if y == s else mp.sign(s - y) - (s - y) * L / mp.sqrt(((s - y) * L) ** 2 + q2(L) * (1 - y * y) ** 2 + mp.mpf(10) ** -70)
        pts = [mp.mpf(-1), mp.mpf(0), mp.mpf(".9")] + [1 - mp.mpf(10) ** -k for k in range(2, 14)] + [mp.mpf(1)]
        if s < 1: pts = sorted(set(pts + [s, s - (1 - s) / 2, s + (1 - s) / 2]))
        return 2 * L * mp.quad(f, pts) / (s * L)
    Lt = mp.findroot(lambda L: H(1, L) - w, (1.5, 1.7)); c2 = 4 * q2(Lt) / Lt ** 2
    print("pointed tip: length/width", mp.nstr(Lt / mp.sqrt(q2(Lt)), 6), " slope per decade, cone formula", mp.nstr(2 * c2 / (1 + c2) ** 1.5 * mp.log(10), 6))
    for k in (2, 4, 6, 8):
        for sg, nm in ((-1, "inside"), (1, "outside")):
            s = 1 + sg * mp.mpf(10) ** -k; d = abs(1 - s) / 100; e = mp.mpf("1e-4"); L = mp.findroot(lambda L: H(s, L) - w, (Lt * mp.mpf(".99"), Lt * mp.mpf("1.01")))
            hs = (H(s + d, L) - H(s - d, L)) / (2 * d); hR = (H(s, L * (1 + e)) - H(s, L * (1 - e))) / (2 * e) / mp.mpf(1.5)
            print("   distance 1e-%d" % k, nm, "slope", mp.nstr(hs, 6), "speed", mp.nstr(abs(hR / hs), 3))
def direct_sum(n=6_000_000, x=1.6, R=1.8):              # seed 0
    g = np.random.default_rng(0); u = g.normal(size=(n, 3)); u *= (g.random(n) ** (1 / 3) / np.linalg.norm(u, axis=1))[:, None]
    A = np.array(flat(R)); D = np.array([x, 0, 0]) - u * A; w = 4 / 3 / np.linalg.norm(D, axis=1) ** 3 * D[:, 0] / x; m2 = (u ** 2).sum(1)
    for nm, r in (("uniform", lambda m: 0 * m + 1.), ("centre 5 x surface", lambda m: (1 + 4 * (1 - m)) / 2.6)):
        q = w * r(m2); print("direct sum", nm, "%.6f +- %.6f" % (q.mean(), q.std() / n ** .5), "integral %.6f" % pull(x, tuple(A), lambda m: float(r(m))))
if __name__ == "__main__": surface_heavy(); between(); pointed(); direct_sum()
