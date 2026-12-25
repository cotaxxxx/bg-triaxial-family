"""Exact assembly on rational endpoints. No differentiated quadrature errors."""

from fractions import Fraction as F

R = F(1, 16)


def iv(pair):
    a, b = map(F, pair)
    if a > b:
        raise ArithmeticError("reversed endpoints")
    return a, b


def strings(p):
    return list(map(str, p))


def add(*terms):
    return tuple(map(sum, zip(*terms)))


def mul(x, y):
    z = [a * b for a in x for b in y]
    return min(z), max(z)


def scale(x, f):
    return mul(x, (f, f))


def meet(x, y):
    return iv((max(x[0], y[0]), min(x[1], y[1])))


def sub(x, y):
    return add(x, scale(y, -1))


def width(x):
    return x[1] - x[0]


def tail(z):
    # v=z+u. (1-v^2)u^2 integrated over 0 <= u <= 1-z.
    h = 1 - z
    return R**2 * ((1 - z * z) * h**3 / 3 - z * h**4 / 2 - h**5 / 5) / 8


def assemble(raw, axis, b, q, n):
    if not (
        raw["complete"] is True
        and raw["axis"] == axis
        and raw["P"] == strings(b[:4])
        and raw["q"] == q
        and raw["R"] == str(R)
        and 0 <= b[4] <= b[5] <= R
        and raw["panels"] > 0
        and raw["nodes"] == raw["panels"] * q * q
        and raw["fallback"] == 0
        and len(raw["R6"]) == n
    ):
        raise ValueError("wrong leading ticket")
    w = iv(raw["W"])[1] / 2
    if w < 0:
        raise ValueError("angular width")
    s, t = (b[1] - b[0]) / 2, (b[3] - b[2]) / 2
    core = add(
        iv(raw["S0"]), mul((-s, s), iv(raw["Ds"])), mul((-t, t), iv(raw["Dt"])), (-w, w)
    )
    weights = [tail(F(j, n)) - tail(F(j + 1, n)) for j in range(n)]
    if min(weights) < 0 or sum(weights) != R**2 / 60:
        raise ValueError("moment")
    new = add(
        scale(core, F(1, 6)),
        mul((0, R / 16), iv(raw["R5"])),
        *(mul((0, h), iv(v)) for h, v in zip(weights, raw["R6"]))
    )
    old = scale(iv(raw["old"]), F(1, 6))
    return dict(
        C=strings(core),
        weights=strings(weights),
        new=strings(new),
        old=strings(old),
        Hu=strings(meet(new, old)),
    )
