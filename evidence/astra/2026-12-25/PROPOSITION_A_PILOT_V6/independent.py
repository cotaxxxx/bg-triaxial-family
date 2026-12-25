"""Off-sample floating comparison only. Direct surface integral of J on Cauchy circles."""

from development import probes
from plan import DEV, HOME, dims, shape, gate, json
from math import pi, cos
import numpy as np
from scipy.special import roots_legendre


def fourth(axis, s, t, x, n, rho):
    y, w = roots_legendre(n)
    theta = (pi / 2) * (1 + y[:, None])
    phi = (pi / 4) * (1 + y[None, :])
    d = np.cos(theta)
    wt = (pi / 8) * np.sin(theta) * w[:, None] * w[None, :]
    u, v = np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi)
    if axis == 1:
        A, B, C = 1, s, s * t
    else:
        A, B, C = s, s * t, 1
    normal = (d / A) ** 2 + (u / B) ** 2 + (v / C) ** 2
    cross = (B * u) ** 2 + (C * v) ** 2
    total = 0j
    for j in range(48):
        z = np.exp((2j * pi / 48) * j)
        r = x + rho * z
        k = 1 - r * d
        J = k * np.arccos(k / np.sqrt((((d - r) * A) ** 2 + cross) * normal)) ** 2
        total += np.sum(wt * J) * z ** (-4)
    return float(total.real * 24 / (48 * rho**4))


def location(x, idx):
    s, t, u, v, *_ = map(float, shape(x))
    ns, nt, n = dims(x)
    a, b, c = idx
    return (
        (s + t - (t - s) * cos(pi * (a + 0.5) / ns)) / 2,
        (u + v - (v - u) * cos(pi * (b + 0.5) / nt)) / 2,
        -cos(pi * (c + n // 2 + 0.5) / n) / 4,
    )


if __name__ == "__main__":
    gate()
    with (HOME / "dev/independent.jsonl").open("x") as fp:
        for x in DEV:
            for idx in probes(x):
                p = location(x, idx)
                row = dict(
                    tile=x,
                    index=idx,
                    location=p,
                    estimates=[
                        fourth(x[0], *p, n, h) for n, h in [(160, 0.09), (288, 0.11)]
                    ],
                )
                print(json.dumps(row), file=fp, flush=True)
