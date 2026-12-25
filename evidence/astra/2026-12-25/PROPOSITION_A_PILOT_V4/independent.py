"""Independent real-parameter probes via complex step on E in physical coordinates.
Floating diagnostics only. Gauss in theta and azimuth, not the certified kernel."""

import numpy as np
from verify_dev import *


def evaluate(i, params, n):
    x, w = np.polynomial.legendre.leggauss(n)
    th = (x[:, None] + 1) * np.pi / 2
    ph = (x[None, :] + 1) * np.pi / 4
    c = np.cos(th)
    xi = [np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph)]
    xi.insert(i - 1, c)
    s, t, r = params
    L = [1, s, s * t]
    D = sum(
        (l * (v - (r if j == i else 0))) ** 2 for j, (l, v) in enumerate(zip(L, xi), 1)
    )
    N = sum((v / l) ** 2 for l, v in zip(L, xi))
    k = 1 - r * c
    d1 = 2 * L[i - 1] ** 2 * (r - c)
    d2 = 2 * L[i - 1] ** 2
    a = (D * N) ** (-0.5)
    a1 = -a * d1 / (2 * D)
    a2 = a * (0.75 * (d1 / D) ** 2 - 0.5 * d2 / D)
    g = k * a
    g1 = k * a1 - c * a
    g2 = k * a2 - 2 * c * a1
    # f = 2 sum (2(1-g))^j / (j^2 binom(2j,j)).
    # First two derivatives by series to avoid removable 0/0.
    z = 1 - g
    c1 = c2 = 0
    from math import comb

    for j in range(100, 0, -1):
        coeff = 2 ** (j + 1) / (j * j * comb(2 * j, j))
        c1 = c1 * z - j * coeff
        if j > 1:
            c2 = c2 * z + j * (j - 1) * coeff
    E = -2 * c * c1 * g1 + k * (c2 * g1**2 + c1 * g2)
    return np.sum(E * np.sin(th) * w[:, None] * w[None, :]) * np.pi / 8


def main():
    for row in load():
        if row["part"] != "E":
            continue
        i = boxes[row["index"]]["root"][0]
        b = list(map(F, row["box"]))
        v = row["raw"]
        mid = [float((l + h) / 2) for l, h in zip(b[::2], b[1::2])]
        for r in [0.0, mid[2], float(b[5])]:
            p = mid[:2] + [r]
            for j, key in enumerate(["e2_s", "e2_t", "e2_r"]):
                u = p.copy()
                u[j] += 1e-16j
                vals = [float(evaluate(i, u, n).imag / 1e-16) for n in (64, 128)]
                l, h = map(float, interval(v[key]))
                ok = l <= vals[1] <= h and abs(vals[0] - vals[1]) < 1e-6
                if not r and j == 2:
                    ok &= l <= 0 <= h
                print(row["index"], r, key, l, h, *vals, ok)


if __name__ == "__main__":
    main()
