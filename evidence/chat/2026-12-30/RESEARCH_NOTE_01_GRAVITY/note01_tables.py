"""Numbers of research note 01: three density types and the shape family.  Needs gravity_note01.py beside it.  python3 note01_tables.py"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from gravity_note01 import pull, flat, long
W = 4 / 3 / 1.3 ** 3                                   # spin: balance at 1.3 radii for the uniform ball
def dn(d): return lambda m2: 1 + d * (m2 - .6)         # density: mean 1, centre 1 - 0.6 d, surface 1 + 0.4 d
def roots(f, g):
    v = [f(x) for x in g]; return [round(brentq(f, g[i], g[i + 1]), 4) for i in range(len(g) - 1) if v[i] * v[i + 1] < 0]
S = np.r_[np.linspace(1e-4, .9999, 160), np.linspace(1.0001, 1.6, 80)]
def prof(n): return lambda y: np.maximum(0, (1 - y * y) * (1 + n * y * y))      # radius^2 along the long axis; n = 0 ellipsoid
def hrev(s, L, n):                                     # gravity / x on the long axis of a uniform body of revolution, half length L
    p = prof(n); q2 = 4 / 3 / (L * quad(p, -1, 1)[0]); x = s * L
    f = lambda y: np.sign(s - y) - (x - L * y) / np.sqrt((x - L * y) ** 2 + q2 * p(y) + 1e-300)
    return 2 * L * quad(f, -1, 1, points=[s] if s < 1 else None, limit=400, epsabs=1e-12, epsrel=1e-11)[0] / x
if __name__ == "__main__":
    for nm, sh in (("flattened", flat), ("stretched", long)):
        for d in (-.5, 0, .5):
            f = lambda R, s: pull(s * sh(R)[0], sh(R), dn(d)) - W
            Rs, Rc = (brentq(lambda R: f(R, s), 1, 40) for s in (1., 1e-6)); Rm = (Rs + Rc) / 2
            print(nm, "centre %.1f surface %.1f" % (1 - .6 * d, 1 + .4 * d), "surface R %.4f centre R %.4f" % (Rs, Rc), "between:", roots(lambda s: f(Rm, s), S) if d else "whole axis")
    y = np.linspace(0, 1, 2001)
    for n in (-.6, -.3, 0, .5, 1, 2, 4):
        asp = lambda L: L / np.sqrt(4 / 3 / (L * quad(prof(n), -1, 1)[0]) * max(prof(n)(y)))
        Ls, Lc = (brentq(lambda L: hrev(s, L, n) - W, 1, 6) for s in (1., 1e-3)); Lm = (Ls + Lc) / 2
        print("shape n =", n, "tip at length/width %.4f" % asp(Ls), "centre at %.4f" % asp(Lc), "between:", roots(lambda s: hrev(s, Lm, n) - W, S) if n else "whole axis")
