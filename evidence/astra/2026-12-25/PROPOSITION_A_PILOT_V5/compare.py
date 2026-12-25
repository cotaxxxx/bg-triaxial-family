"""Development diagnostic. Cauchy coefficient extraction, no derivative recurrences."""

import numpy as np
from math import factorial
from bounds import *
import json


def compare(i):
    rec = json.load(open("dev/point%d.json" % i))
    a = rec["raw"]
    s, _, t, _ = map(lambda x: np.longdouble(F(x).numerator) / F(x).denominator, a["P"])
    c, X, Y, w = np.loadtxt("/tmp/v5nodes%d" % i, dtype=np.longdouble).T
    assert len(c) == a["nodes"]
    # Direct complex acos squared on circles, no use of f tables or h_j.
    pi = np.arccos(np.longdouble(-1))

    def derivative(x, y, r, j, rad):
        B, C = (x * x, (x * y) ** 2) if i == 1 else (y * y, 1 / x**2)
        den = B * X + C * Y
        norm = c * c + X / B + Y / C
        total = 0
        for k in range(48):
            z = np.exp(2j * pi * k / 48)
            u = r + rad * z
            h = 1 - u * c
            J = h * np.arccos(h / np.sqrt(((u - c) ** 2 + den) * norm)) ** 2
            total += np.sum(w * J) * z ** (-j)
        return float(total.real * factorial(j) / (48 * rad**j))

    result = {}
    for rad in (np.longdouble("0.09"), np.longdouble("0.11")):
        z = {
            "S0": derivative(s, t, 0, 4, rad),
            "R5": derivative(s, t, 0, 5, rad),
            "R6.0": derivative(s, t, 0, 6, rad),
            "R6.4": derivative(s, t, 1 / 32, 6, rad),
        }
        h = np.longdouble("0.0005")
        for key, dx, dy in [("Ds", h, 0), ("Dt", 0, h)]:

            def value(k):
                return derivative(s + k * dx, t + k * dy, 0, 4, rad)

            z[key] = (value(-2) - 8 * value(-1) + 8 * value(1) - value(2)) / (12 * h)
        result[str(rad)] = {}
        for k, v in z.items():
            v = float(v)
            lo, hi = iv(a[k] if "." not in k else a["R6"][int(k[-1])])
            result[str(rad)][k] = [v, float(lo), float(hi), bool(lo <= v <= hi)]
    return result


if __name__ == "__main__":
    for i in (1, 2):
        d = compare(i)
        print(i, d, flush=True)
        with open("dev/compare%d.json" % i, "x") as fp:
            json.dump(d, fp, indent=2)
