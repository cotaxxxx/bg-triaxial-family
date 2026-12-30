"""Tips of other sharpness: uniform bodies, radius proportional to (1-y^2)^p (p = 1/2 ellipsoid, 1 cone).  Also the single-integral form of h.  python3 note01_tips.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, mpmath as mp
from scipy.integrate import quad
from gravity_note01 import pull, flat, long
mp.mp.dps = 25; W = mp.mpf(4) / 3 / mp.mpf("1.3") ** 3
def make(p):
    p = mp.mpf(p); I = mp.beta(mp.mpf(1) / 2, 2 * p + 1); q2 = lambda L: mp.mpf(4) / 3 / (L * I)
    def h(u, sg, L):                                    # s = 1 + sg*u; integrate over v = 1 - y, exact near the tip
        c = q2(L); r2 = lambda v: c * (v * (2 - v)) ** (2 * p); D = lambda v: sg * u + v          # s - y
        def f(v):
            a = D(v) * L; b = r2(v); R = mp.sqrt(a * a + b)
            if b == 0: return mp.mpf(0)
            return b / (R * (R + abs(a))) * (mp.sign(a) if a else 1)
        pts = sorted({mp.mpf(0), mp.mpf(1), mp.mpf(2)} | {mp.mpf(10) ** -k for k in range(1, 16)} | {u * m for m in (mp.mpf(1) / 2, 1, 2)})
        return 2 * mp.quad(f, pts) / (1 + sg * u)
    return h, q2
def tip(p, ks=(2, 3, 4, 5, 6, 7)):
    h, q2 = make(p); Lt = mp.findroot(lambda L: h(mp.mpf(10) ** -14, 1, L) - W, (mp.mpf("1.4"), mp.mpf("1.7")))
    print("p", p, "length/width at the tip", mp.nstr(Lt / mp.sqrt(q2(Lt)), 5))
    for sg, nm in ((-1, "inside "), (1, "outside")):
        sl, sp = [], []
        for k in ks:
            u = mp.mpf(10) ** -k; L = mp.findroot(lambda L: h(u, sg, L) - W, (Lt * mp.mpf("0.98"), Lt * mp.mpf("1.02"))); d = u / 100; e = mp.mpf("1e-4")
            hs = sg * (h(u + d, sg, L) - h(u - d, sg, L)) / (2 * d); hR = (h(u, sg, L * (1 + e)) - h(u, sg, L * (1 - e))) / (2 * e) / mp.mpf("1.5")
            sl.append(mp.nstr(hs, 5)); sp.append(mp.nstr(abs(hR / hs), 3) if abs(hs) > 1e-9 else "flat")
        print("  ", nm, "slope", sl, "speed", sp)
def speeds(p, x):                                       # outside speeds at distances x from the tip; also half length and middle radius
    h, q2 = make(p); Lt = mp.findroot(lambda L: h(mp.mpf(10) ** -14, 1, L) - W, (mp.mpf("1.4"), mp.mpf("1.7"))); out = []
    for u in map(mp.mpf, x):
        L = mp.findroot(lambda L: h(u, 1, L) - W, (Lt * mp.mpf("0.98"), Lt * mp.mpf("1.02"))); d = u / 100; e = mp.mpf("1e-4")
        out.append(float(abs((h(u, 1, L * (1 + e)) - h(u, 1, L * (1 - e))) / (2 * e) / mp.mpf("1.5") / ((h(u + d, 1, L) - h(u - d, 1, L)) / (2 * d)))))
    return float(Lt), float(mp.sqrt(q2(Lt))), np.array(out)
def single():                                           # h of similar layers, one integral, against pull()
    m = 0
    for R in (1.5, 4.):
        for d in (-.5, .5, .75):
            r = lambda m2: 1 + d * (m2 - .6)
            for s in (.4, .9):
                for sh, f in ((flat, lambda t: 1 / np.sqrt(R * R * (1 - t * t) + t * t)), (long, lambda t: 1 / (R * R * (1 - t * t) + t * t))):
                    m = max(m, abs(4 * quad(lambda t: r(s * s * t * t) * t * t * f(t), 0, 1, epsabs=1e-13)[0] - pull(s * sh(R)[0], sh(R), r)))
            for s in (1.1, 1.6):
                for sh, f in ((flat, lambda t: t * t / (s * s * np.sqrt(R * R * (s * s - t * t) + t * t))), (long, lambda t: t * t / (s * (R * R * (s * s - t * t) + t * t)))):
                    m = max(m, abs(4 * quad(lambda t: r(t * t) * f(t), 0, 1, epsabs=1e-13)[0] - pull(s * sh(R)[0], sh(R), r)))
    print("single integral against pull(): largest difference %.1e" % m)
if __name__ == "__main__":
    single()
    for p in ("0.5", "0.75", "1", "1.5", "2"): tip(p)
