from worker import *
import numpy as np


def cross(s, t, r, w, i, order=96):
    # Fixed Cartesian sphere. Polar variable is xi3; independent gradient formula.
    z, d = np.polynomial.legendre.leggauss(order)
    z = z[:, None]
    phi = np.arange(4 * order) * np.pi / (2 * order)
    v = np.sqrt(1 - z * z)
    xi = np.stack(np.broadcast_arrays(v * np.cos(phi), v * np.sin(phi), z), axis=-1)
    L = np.array([1, s, s * t])

    def fields(w, axis):
        q = r * np.array([1, w, 0] if axis == 1 else [w, 1, 0]) / np.hypot(1, w)
        a = (xi - q) * L
        u = a / np.linalg.norm(a, axis=-1, keepdims=True)
        n = xi / L
        S = np.linalg.norm(n, axis=-1, keepdims=True)
        n = n / S
        g = np.clip((u * n).sum(axis=-1), 0, 1)
        th = np.arccos(g)
        P = 2 / np.sinc(th / np.pi)
        W = (1 - xi @ q) * g * P

        def mean(f):
            return float(np.sum(d[:, None] * f) / (8 * order))

        shear = mean(W * (u[:, :, 0] * u[:, :, 1] - n[:, :, 0] * n[:, :, 1]))
        diag = mean(
            W * (u[:, :, 0] ** 2 - u[:, :, 1] ** 2 - n[:, :, 0] ** 2 + n[:, :, 1] ** 2)
        )
        E = [
            mean(
                xi[:, :, l] * (g * P - th**2)
                - S[:, :, 0] * L[l] * u[:, :, l] * g * g * P
            )
            for l in range(2)
        ]
        return q, E, shear, diag

    q, E, T, _ = fields(w, i)
    ans = {"direct": T / (q[0] * q[1]), "R": np.dot(E, q[:2]) / r**2}
    if s == 1:
        ans["diagonal"] = fields(0, 1)[3] / r**2
    else:
        ans["gradient"] = (E[1] / q[1] - E[0] / q[0]) / (s - 1 / s)
    # dT/dz by a centered difference in the rotated position (fixed sphere integration)
    nodes, weights = np.polynomial.legendre.leggauss(8)
    h = 1.0e-5
    ans["rotation"] = (
        sum(
            wt
            * (fields(w * (a + 1) / 2 + h, i)[2] - fields(w * (a + 1) / 2 - h, i)[2])
            / (4 * h)
            for a, wt in zip(nodes, weights)
        )
        * (1 + w * w)
        / r**2
    )
    return {k: float(v) for k, v in ans.items()}


if __name__ == "__main__":
    for s, t in [("8/5", "11/10"), ("1", "5/2")]:
        X = list(map(point, [s, t, "3/10", "1/3"]))
        outside(X)
        for i in (1, 2):
            v = cross(*(float(mid(x)) for x in X), i)
            gap = max(abs(u - v["direct"]) for k, u in v.items() if k != "R")
            print(dump(dict(X=encode(X), i=i, v=v, gap=gap)), flush=True)
            need(gap < 1e-7, "formula comparison")
    X = [(F(x), F(x) + F(1, 1024)) for x in ["8/5", "11/10", "3/10", "1/3"]]
    outside(X)
    for c1, cpu in [(False, 8), (True, 24)]:
        a = clock()
        res = evaluate(
            X, [-1, -1, 1, 2, 2], "C", 10, c1, [a[0] + cpu * NS, a[1] + 825 * NS]
        )
        print(
            dump(
                dict(c1=c1, elapsed=[(v - u) / NS for v, u in zip(clock(), a)], res=res)
            ),
            flush=True,
        )
