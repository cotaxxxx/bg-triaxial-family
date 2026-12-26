"""Off-sample verification only. NumPy is only needed by this development comparison."""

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


def case(X, i, k, m, label, q, c1, seconds):
    outside(X)
    a = clock()
    res = evaluate(
        X, [0, 0, i, k, m], label, q, c1, [a[0] + seconds * NS, a[1] + seconds * 3 * NS]
    )
    times = [(z - b) / NS for z, b in zip(clock(), a)]
    out = dict(
        box=encode(X),
        i=i,
        kind=[k, m],
        label=label,
        q=q,
        c1=c1,
        limit=seconds,
        cpu_wall=times,
    )
    if "cut" in res or times[0] >= seconds:
        out["status"] = "timeout"
    else:
        lo, hi = span(res["assembly"]["interval"])
        out.update(
            status="complete",
            interval=fmt((lo, hi)),
            width=float(hi - lo),
            parts=len(res["rows"]),
        )
    print(dump(out), flush=True)
    return out


if __name__ == "__main__":
    A = "101/100"
    L = "3/10"
    for s, t, r, w in [
        (A, A, L, "1/3"),
        ("1", A, L, "1/3"),
        ("6/5", "5/2", "2/5", "1/3"),
        ("1", "5/2", "2/5", "1/3"),
        (A, A, L, "1/32"),
        (A, A, "1/8", "1/3"),
    ]:
        X = list(map(point, (s, t, r, w)))
        outside(X)
        for i in (1, 2):
            vals = cross(*(float(a) for a, b in X), i)
            err = max(abs(v - vals["direct"]) for k, v in vals.items() if k != "R")
            print(
                dump(dict(box=encode(X), i=i, comparison=vals, spread=err)), flush=True
            )
            need(err < 1e-6, "comparison")
    for args in [
        (A, A, L, "1/3", 1, 2, 2, "C", 10, False, 10),
        (A, A, L, "1/3", 2, 2, 2, "R", 10, False, 10),
        ("1", A, L, "1/3", 2, 2, 2, "C", 10, False, 10),
        (A, A, L, 0, 1, 2, 0, "C", 10, False, 10),
        (A, A, L, "1/32", 2, 2, 0, "C", 10, False, 10),
        (A, A, "1/8", "1/3", 1, 1, 0, "C", 6, False, 10),
        ("6/5", "5/2", 1, 0, 1, 5, 0, "C", 6, False, 10),
        ("6/5", "5/2", 1, "1/2", 2, 5, 3, "R", 6, False, 10),
    ]:
        case(list(map(point, args[:4])), *args[4:])
    X = [(F(a), F(a) + F(1, 1024)) for a in (A, A, L, "1/3")]
    for label, c1 in [
        ("C", False),
        ("C", True),
        ("R", True),
        ("C+R", True),
        ("C-R", True),
    ]:
        case(X, 1, 2, 2, label, 6, c1, 6 if c1 else 2)
