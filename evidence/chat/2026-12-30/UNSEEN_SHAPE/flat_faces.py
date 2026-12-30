"""Bodies with flat faces: map of the angle energy of a house shape; balance points of a flattened box and a flattened ball.  Floating point.  import, or python3 flat_faces.py for the checks"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.optimize import brentq
g, w = leggauss(60)
P = np.array([[-1, -.8], [1, -.8], [1, .5], [0, 1.25], [-1, .5]]); DY = 1.2          # house: pentagon (x, z) times |y| <= DY
def house():
    F = []
    for i in range(5):
        a, b = P[i], P[(i + 1) % 5]; t = b - a; L = np.hypot(*t); U, Y = np.meshgrid((g + 1) / 2, g * DY, indexing="ij")
        F.append((np.array([t[1], 0, -t[0]]) / L, np.array([a[0] + U * t[0], Y, a[1] + U * t[1]]).reshape(3, -1).T, np.outer(w / 2 * L, w * DY).ravel()))
    for s in (1, -1):
        X, W = [], []
        for i in range(5):
            a, b = P[i], P[(i + 1) % 5]; U, T = np.meshgrid((g + 1) / 2, (g + 1) / 2, indexing="ij"); Q = U[..., None] * (a + T[..., None] * (b - a))
            X.append(np.stack([Q[..., 0], 0 * U + s * DY, Q[..., 1]], -1).reshape(-1, 3)); W.append((abs(a[0] * b[1] - a[1] * b[0]) * U * np.outer(w / 2, w / 2)).ravel())
        F.append((np.array([0, s, 0.]), np.concatenate(X), np.concatenate(W)))
    return F
FACES = house(); V = sum(W @ (X @ n) for n, X, W in FACES) / 3
def F_def(p):                                    # the definition: signed cone volumes, -log|cos|
    r = 0
    for n, X, W in FACES: d = X - p; h = d @ n; r += W @ (h * -np.log(np.abs(h) / np.linalg.norm(d, axis=1)))
    return r / (3 * V)
def bend(p):                                     # -Laplacian F = sum S_i/(3V h_i) - mean over the body of 1/r^2
    a = b = 0
    for n, X, W in FACES: d = X - p; h = (d @ n)[0]; a += h * (W @ (1 / np.sum(d * d, 1))); b += W.sum() / h
    return b / (3 * V) - a / V
def slope_box(s, R):                             # d/ds of F on the short axis, box a, a, c; s = height / c, R = a / c
    c = R ** (-2 / 3); a = R * c; z = s * c
    def inner(t): q = np.sqrt(g * g * a * a + t * t); return np.sum(w * a * 2 / q * np.arctan(a / q))
    A = quad(lambda u: (z - u) * inner(z - u), -c, c, points=[z] if abs(z) < c else None, epsabs=1e-10, limit=300)[0] / (8 * a * a * c)
    return c * (A - (np.log(c + z) - np.log(abs(c - z))) / (6 * c))
def slope_ball(s, R):                            # the same for the flattened ball
    c = R ** (-2 / 3); a = R * c; z = s * c; k = dict(epsabs=1e-11, limit=300)
    A = quad(lambda u: (z - u) * np.pi * np.log1p(a * a * (1 - u * u / c / c) / (z - u) ** 2) if u != z else 0, -c, c, points=[z] if abs(z) < c else None, **k)[0] / (4 / 3 * np.pi * a * a * c)
    B = -.5 * quad(lambda x: x * np.log(abs(1 - s * x)) if s * x != 1 else 0, -1, 1, points=[1 / s] if s > 1 else None, **k)[0]
    return c * A - B
def pos(f, R, lo, hi, n=80):
    x = np.r_[lo, np.linspace(lo, hi, n)[1:]]; v = [f(t, R) for t in x]
    return [brentq(f, x[i], x[i + 1], args=(R,)) for i in range(n - 1) if v[i] * v[i + 1] < 0]
if __name__ == "__main__":
    for p in ([.2, .1, .1], [1.7, .3, 1.4], [-.3, 0, 1.9]):
        p = np.array(p); e = 1e-3; print(p, "finite difference", -sum(F_def(p + e * v) + F_def(p - e * v) - 2 * F_def(p) for v in np.eye(3)) / e ** 2, "formula", bend(p))
    print("ball: on the surface at R =", brentq(lambda R: slope_ball(1 - 1e-9, R), 1.2, 3), "(paper: 1.6784)")
    print("ball: centre changes at R =", brentq(lambda R: slope_ball(1e-3, R), 1.2, 6), " box: centre changes at R =", brentq(lambda R: slope_box(1e-3, R), 1.2, 6))
    for R in (.3, .5, 1, 1.5): print("box R", R, "inside", pos(slope_box, R, 1e-3, 1 - 1e-13), "outside", pos(slope_box, R, 1 + 1e-13, 8, 300))
