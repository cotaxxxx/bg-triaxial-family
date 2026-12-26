import angular as a, other
from angular import A, F, time
from axis import axis
from grid import fake
import math

native = a.vectors


def calc(j, s, t, r, beta, sector, mock, central=False):
    start = time.process_time_ns()
    if mock:
        v = fake(s, t, r, beta)
        return dict(
            lo=float(v.lower()),
            hi=float(v.upper()),
            panels=1,
            ns=time.process_time_ns() - start,
        )
    if sector:
        row = axis(s, s * t, r, sector)
        row["ns"] = time.process_time_ns() - start
        return row
    K = s * t
    a.s = other.s = s
    a.K = other.K = K
    if j in (0, 1, 3):
        row = other.calc(j, r, beta, [24, 20, 16, 16][j])
    else:
        a.vectors = native
        factor = A(1)
        if not central:
            co0, f = beta.cos(), beta.sin()

            def vectors(d, co, sn):
                x, y, h, b = d[:4]
                return (
                    (co0 * h - f * b * co),
                    s * (f * h + co0 * b * co),
                    K * b * sn,
                ), ((co0 * x - f * y * co), (f * x + co0 * y * co) / s, y * sn / K)

            a.vectors = vectors
            factor = (2 * beta).sin()
        alt = False
        cut = F(1, 3) + F(int(alt), 1024)
        a.quad = 0
        vals = [a.integrate(r, k, cut, alt) for k in (True, False)]
        out = (
            (sum(x for x, m, n in vals) + A(0, 8 * sum(m for x, m, n in vals) / 4**16))
            * 2
            / r**2
            / factor
        )
        row = dict(
            lo=float(out.lower()),
            hi=float(out.upper()),
            width=float(out.rad()),
            panels=[n for x, m, n in vals],
            quad=a.quad,
        )
        a.vectors = native
    row["ns"] = time.process_time_ns() - start
    return row
