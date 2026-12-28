"""Entry checks of section 3.2.  Integers where possible, otherwise outward Arb intervals."""

from flint import arb, ctx
from config import F, EPS, PI2, need

SIZE = (32, 14, 19)  # the design's table, written out here on purpose


def q(x):
    x = F(x)
    return arb(x.numerator) / x.denominator


def bound_B(sigma, chi, w, h):
    """The four terms of (B) in the order of the design; g = 1/chi, u = w/chi."""
    g, u, pi = 1 / chi, w / chi, arb.pi()
    return (
        2 * pi * g * w * u * sigma
        + 3 * pi * g * sigma * u / (2 * chi)
        + pi * g * g * g * h / 2
        + (2 * pi * g + pi * pi / 4) * h
    )


def run():
    ctx.prec = 192
    pi, half = arb.pi(), arb.pi() / 2
    need(pi * pi < q(PI2), "pi^2")
    # angle, rho = 5/3: sinh^2(eta) = (rho + 1/rho - 2)/4, everything rational
    rho = F(5, 3)
    sh2 = (rho + 1 / rho - 2) / 4
    s2 = F(16, 5) ** 2
    chi, w, h, low = 1 - (s2 - 1) * sh2, 1 + sh2 + s2 * sh2, 1 + 2 * sh2, (rho - 1 / rho) / 2
    need((sh2, chi, w, h, low) == (F(1, 15), F(48, 125), F(656, 375), F(17, 15), F(8, 15)), "angle ellipse")
    angle = bound_B(q(F(16, 5)), q(chi), q(w), q(h)) / q(low)
    # shapes: overshoot of the real part (rho + 1/rho - 2)/4, imaginary part (rho - 1/rho)/4, times the length
    over, im = lambda r: (r + 1 / r - 2) / 4, lambda r: (r - 1 / r) / 4
    rs, rt = F(4), F(14, 5)
    need((over(rs), im(rs), over(rt), im(rt)) == (F(9, 16), F(15, 16), F(81, 280), F(171, 280)), "shape ellipses")
    need(16**25 * 1000**16 <= 6156**16 * 5**25, "sigma for s")  # (16/5)^(1 + 9/16) <= 6.156
    need(6**81 * 5**140 < 16**140, "sigma for t")  # 6^(2*81/280) < 16/5
    a, b = q(im(rs)) * q(F(16, 5)).log(), q(im(rt)) * arb(6).log()
    need(a < q(F(10905, 10000)) and b < q(F(10943, 10000)) and a < half and b < half, "alpha")
    node = (pi / (2 * SIZE[0])).sin()
    one = arb(1)
    shape_s = bound_B(q(F(6156, 1000)), a.cos(), one, one) / node
    shape_t = bound_B(q(F(16, 5)), b.cos(), one, one) / node
    lam = [1 + 2 / pi * arb(n).log() for n in SIZE]
    rows = []
    for n, r, bound, cap, outer in (
        (SIZE[0], rho, angle, 2**11, one),
        (SIZE[1], rs, shape_s, 2**14, lam[0]),
        (SIZE[2], rt, shape_t, 2**13, lam[0] * lam[1]),
    ):
        need(bound <= cap, "bound (B)")
        need(512 * outer * 4 * cap <= q(r ** (n - 1) * (r - 1)), "interpolation remainder")
        rows.append([n, str(r), bound.str(12), cap, (512 * outer * 4 * cap / q(r ** (n - 1) * (r - 1))).str(12)])
    need(lam[0] * lam[1] * lam[2] <= q(F(24702, 1000)), "Lebesgue product")
    need(EPS < F(737, 100000) < F(1, 128), "total error")
    return dict(rows=rows, product=(lam[0] * lam[1] * lam[2]).str(12), epsilon=str(EPS))


if __name__ == "__main__":
    print(run())
