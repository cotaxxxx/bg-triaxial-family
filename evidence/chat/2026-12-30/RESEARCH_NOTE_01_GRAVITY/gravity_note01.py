"""Balance of gravity and spin on the axis of an ellipsoid whose volume, mass and spin rate are fixed while its shape changes.
Units: pi G (mean density) = 1, volume of the unit ball.  Floating point.   python3 gravity_note01.py"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
def dens(c): return lambda m2: (1 + c * (1 - m2)) / (1 + c * .4)       # centre : surface = 1 + c : 1, mean 1
def pull(x, abc, rho):                                                 # gravity / x on axis a, ellipsoid of similar shells
    a, b, c = abc; lam = max(0., x * x - a * a)
    def f(u):
        t = u / (1 - u); v = lam + t * t
        return rho(min(1., x * x / (a * a + v))) * 2 * t / (1 - u) ** 2 / ((a * a + v) ** 1.5 * np.sqrt((b * b + v) * (c * c + v)))
    return 2 * a * b * c * quad(f, 0, 1, limit=400, epsabs=1e-13, epsrel=1e-11)[0]
flat = lambda R: (R ** (1 / 3), R ** (1 / 3), R ** (-2 / 3)); long = lambda R: (R ** (2 / 3), R ** (-1 / 3), R ** (-1 / 3))   # spin axis is c
def s_star(R, shape, rho, W):                                          # balance point, surface = 1; 0 if only the centre is left
    A = shape(R); h = lambda s: pull(s * A[0], A, rho) - W
    return 0. if h(1e-6) <= 0 else brentq(h, 1e-6, 50, xtol=1e-12)
if __name__ == "__main__":
    for shape in (flat, long):
        for s0 in (1.1, 1.3, 2.):
            for c in (0, 1, 4, 20):
                r = dens(c); W = 4 / 3 / s0 ** 3; Rs = brentq(lambda R: pull(shape(R)[0], shape(R), r) - W, 1, 60); e = 1e-3
                o = (s_star(Rs - e, shape, r, W) - 1) / np.log(Rs / (Rs - e)); i = (1 - s_star(Rs + e, shape, r, W)) / np.log((Rs + e) / Rs)
                print("flattened" if shape is flat else "stretched", s0, 1 + c, round(Rs, 4), "speed outside %.4f" % o, "inside", "jump" if c == 0 else "%.4f" % i)
