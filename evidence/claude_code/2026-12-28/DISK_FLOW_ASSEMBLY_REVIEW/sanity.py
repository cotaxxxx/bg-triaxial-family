"""Small floating-point check of the orientation of the flow and of every row of the theorem.  NOT part of any proof.
python3 sanity.py N   (N = 0..9, one shape each; needs numpy and scipy)"""

import sys
import numpy as np
from scipy.optimize import brentq

x, w = np.polynomial.legendre.leggauss(40)
P, F = (v.ravel() for v in np.meshgrid((x + 1) * np.pi / 4, (x + 1) * np.pi / 2, indexing="ij"))
W = (np.outer(w, w) * np.pi**2 / 8).ravel() * np.sin(2 * P) / np.pi  # mean over the sphere, folded in q_z


def grad(q, y, z):
    """E, E_x, E_y by formula (4); polar coordinates about the direction of q."""
    r = np.hypot(*q.T)
    u = np.where(r[:, None] > 1e-12, q / np.maximum(r, 1e-300)[:, None], [1, 0])
    c, s = np.cos(2 * P), np.sin(2 * P)
    X, Y, Z = u[:, :1] * c - u[:, 1:] * s * np.cos(F), u[:, 1:] * c + u[:, :1] * s * np.cos(F), s * np.sin(F)
    vx, vy, k = X - q[:, :1], Y - q[:, 1:], 1 - q[:, :1] * X - q[:, 1:] * Y
    N2 = vx**2 + (y * vy) ** 2 + (z * Z) ** 2
    g = np.clip(k / np.sqrt(N2 * (X**2 + (Y / y) ** 2 + (Z / z) ** 2)), 0, 1)
    a, t = np.arccos(g), np.sqrt(1 - g * g)
    f, G = a * a, 2 * g * np.where(t > 1e-6, a / np.where(t > 1e-6, t, 1), 1)
    return (k * f) @ W, (X * (G - f) - k * vx / N2 * G) @ W, (Y * (G - f) - k * y * y * vy / N2 * G) @ W


def ends(y, z):
    e, one = 1e-3, np.eye(2)
    _, a, b = grad(e * one, y, z)
    _, c, d = grad(one, y, z)
    return a[0] / e, b[1] / e, c[0], d[1]


def run(q, y, z, sign, stop, steps, h):
    """Midpoint rule.  state 1: |q| < stop, 2: surface reached, 0: neither within the steps."""
    q, state = q.copy(), np.zeros(len(q), int)
    for _ in range(steps):
        i = np.where(state == 0)[0]
        if not len(i):
            break
        field = lambda p: -sign * np.stack(grad(p, y, z)[1:], 1) / [1, y * y]
        p = q[i]
        k = field(p)
        dt = np.minimum(h * np.minimum(1, 0.02 + np.hypot(*p.T)) / np.maximum(np.hypot(*k.T), 1e-9), 4)[:, None]
        q[i] = p = p + dt * field(p + dt / 2 * k)
        r = np.hypot(*p.T)
        state[i] = np.where(r >= 1, 2, np.where(r < stop, 1, 0))
    return q, state


SHAPES = [
    ("T_y > 0", 0.9, 1.5), ("short pair, T_x > 0", 0.5, 1.1), ("short pair, T_x = 0", 0.8, "Tx"), ("both pairs", 0.9, 3),
    ("A_y < 0 < A_x, middle pair", 0.6, 3), ("A_y < 0 < A_x, no pair", 0.45, 1.8), ("A_y = 0 (Z_1)", "Ay", 3), ("A_x < 0", 0.9, 5.8),
    ("y = 1, circle", 1, 3), ("T_y = 0 (d_1)", 0.8, "Ty"),
]
name, y, z = SHAPES[int(sys.argv[1])]
if z in ("Tx", "Ty"):
    z = brentq(lambda t: ends(y, t)[2 if z == "Tx" else 3], 1.2, 2.5)
if y == "Ay":
    y = brentq(lambda t: ends(t, z)[1], 0.7, 0.8)
q0 = np.array([[0.3, 0.5], [0.7, -0.2]])
diff = [(grad(q0 + d, y, z)[0] - grad(q0 - d, y, z)[0]) / 2e-5 for d in 1e-5 * np.eye(2)]
Ax, Ay, Tx, Ty = ends(y, z)
print("%s: y=%.4f z=%.4f  A_x=%+.4f A_y=%+.4f T_x=%+.4f T_y=%+.4f  (4) against differences of E: %.0e" % (name, y, z, Ax, Ay, Tx, Ty, max(abs(diff[i] - grad(q0, y, z)[i + 1]).max() for i in (0, 1))))
lams, radii, pts = np.linspace(-0.5 if y == 1 or abs(Ay) < 1e-6 else -2, 2.5, 7), np.linspace(0.1, 0.96, 9), []
for lam in lams:
    for r in radii:
        b = brentq(lambda b: y * y * np.log(r * np.sin(b)) - np.log(r * np.cos(b)) - lam, 1e-12, np.pi / 2 - 1e-12)
        pts.append([r * np.cos(b), r * np.sin(b)])
_, state = run(np.array(pts), y, z, 1, 0.02 if Ay > 1e-6 else 0, 9000, 0.05)
rows = state.reshape(len(lams), -1)
print("   %d off-axis starts: centre %d, surface %d, unfinished %d;" % (len(pts), *[(state == s).sum() for s in (1, 2, 0)]),
      "along r at fixed lambda at most one change centre -> surface:", all((np.diff(r) >= 0).all() for r in rows))
if Ay > 1e-6 and Ty < -1e-6 and y < 1:
    ry = brentq(lambda r: grad(np.array([[0, r]]), y, z)[2][0], 0.02, 0.9999)
    q, s = run(np.array([[1e-3, ry]]), y, z, -1, 0, 5000, 0.01)
    print("   branch backwards from the saddle r_y=%.4f: r=%.4f, angle %.3f deg, %s" % (ry, np.hypot(*q[0]), np.degrees(np.arctan2(q[0, 1], q[0, 0])), "surface reached" if s[0] == 2 else "surface not reached"))
    if Tx < -1e-6:
        print("   r_x = %.4f" % brentq(lambda r: grad(np.array([[r, 0]]), y, z)[1][0], 0.02, 0.9999))
