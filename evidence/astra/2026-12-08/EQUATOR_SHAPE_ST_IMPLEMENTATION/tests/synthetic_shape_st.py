"""Tiny artificial algebra checks only; no ellipsoid integral or numbered test."""
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from interval_math import ivjson, ri, unpack
from shape_st import (assemble_interior, interior_jobs, partial_diagnostics,
                      quadratic_extrema, quadratic_value, shape_range)


def check_extrema():
    cases = [
        ("constant", (3, 0, 0, 0, 0, 0), (3, 3), True),
        ("bilinear", (1, 2, -3, 0, 4, 0), (-2, 4), False),
        ("interior minimum", (F(5, 9), -F(2, 3), -F(4, 3), 1, 0, 1), (0, F(8, 9)), False),
        ("interior maximum", (-F(5, 9), F(2, 3), F(4, 3), -1, 0, -1), (-F(8, 9), 0), False),
        ("singular valley", (1, -2, -2, 1, 2, 1), (0, 1), True),
        ("flat direction", (F(1, 9), -F(2, 3), 0, 1, 0, 0), (0, F(4, 9)), True),
        ("saddle", (0, 0, 0, 1, 0, -1), (-1, 1), False),
    ]
    for name, coefficients, expected, singular in cases:
        bounds, record = quadratic_extrema(coefficients)
        assert bounds == tuple(map(F, expected)), (name, bounds, expected)
        assert record["singular_hessian"] is singular
        for u, v in product((F(0), F(1, 3), F(1, 2), F(1)), repeat=2):
            assert bounds[0] <= quadratic_value(coefficients, u, v) <= bounds[1]
    print("PASS exact extrema: constant, bilinear, convex, concave, singular, flat, saddle")


def check_curvature_and_degeneracy():
    convex = lambda u, v: (u - F(1, 3)) ** 2 + (v - F(2, 3)) ** 2
    corners = {f"{i}{j}": (convex(i, j),) * 2 for i, j in product(range(2), repeat=2)}
    bounds, proof = shape_range(corners, (F(2), F(2)), (F(2), F(2)), F(1), F(1))
    assert bounds == ri(0, F(8, 9))
    uncertain = {k: (v[0] - F(1, 100), v[1] + F(1, 100)) for k, v in corners.items()}
    bounds, _ = shape_range(uncertain, (F(-1), F(3)), (F(-2), F(4)), F(1), F(1))
    for u, v in product((F(0), F(1, 3), F(1, 2), F(1)), repeat=2):
        assert bounds[0] <= convex(u, v) <= bounds[1]
    zero_s = {"00": (F(2), F(3)), "10": (F(2), F(3)),
              "01": (F(4), F(5)), "11": (F(4), F(5))}
    bounds, proof = shape_range(zero_s, None, (F(0), F(0)), F(0), F(2))
    assert bounds == (F(2), F(5)) and proof["lower"]["singular_hessian"]
    point = {k: (F(1, 3), F(2, 3)) for k in ("00", "01", "10", "11")}
    assert shape_range(point, None, None, F(0), F(0))[0] == ri(F(1, 3), F(2, 3))
    malformed = dict(zero_s, **{"10": (F(20), F(30))})
    try:
        shape_range(malformed, None, (F(0), F(0)), F(0), F(2))
    except ValueError:
        pass
    else:
        raise AssertionError("inconsistent zero-width corner aliases accepted")
    print("PASS signed curvature, zero crossing, zero-width directions, exact outward conversion")


def check_assembly():
    # Artificial polynomial P=5+s*t+q1+2*q2+a²; not the research integrand.
    box = ((F(1), F(3, 2)), (F(1), F(5, 4)), (F(0), F(1, 32)),
           (F(0), F(1, 64)), (F(0), F(1, 64)))
    mids = tuple((lo + hi) / 2 for lo, hi in box)
    def poly(p):
        s, t, q1, q2, a = p
        return 5 + s * t + q1 + 2 * q2 + a * a
    lows, highs = tuple(p[0] for p in box), tuple(p[1] for p in box)
    values = {"D": ri(poly(lows), poly(highs)), "I0": ri(poly(mids), poly(mids)),
              "base": ri(poly(lows[:4] + (F(0),)), poly(highs[:4] + (F(0),))),
              "Haa": (F(2), F(2)), "I_s": box[1], "I_t": box[0],
              "I_q1": (F(1), F(1)), "I_q2": (F(2), F(2)), "I_a": (F(0), F(1, 32)),
              "K_s": (F(0), F(0)), "K_t": (F(0), F(0))}
    for i, j in product(range(2), repeat=2):
        v = poly((box[0][i], box[1][j]) + mids[2:])
        values[f"C_{i}{j}"] = ri(v, v)
    jobs = interior_jobs(box)
    assert len(jobs) == 15 and jobs["K_s"][2] == "5" and jobs["K_t"][2] == "6"
    assert jobs["K_s"][3:7] == ("1", "3/2", "1", "5/4")
    assert jobs["K_s"][7:] == ("1/64", "1/64", "1/128", "1/128", "1/128", "1/128")
    bound, data = assemble_interior(box, values.__getitem__)
    for p in product(*[(lo, (lo + hi) / 2, hi) for lo, hi in box]):
        assert bound[0] <= poly(p) <= bound[1]
    diagnostic = data["shape_st"]
    assert set(diagnostic["position_widths"]) == {"q1", "q2", "a"}
    assert diagnostic["eq5_s_width"] == diagnostic["eq5_t_width"] == ["0", 0]
    assert diagnostic["flags"]["curvature_contains_zero"] == {"s": True, "t": True}
    bound2, data2 = assemble_interior(box, values.__getitem__, bound,
                                     unpack(diagnostic["old_cumulative_interval"]))
    assert bound == bound2 and data2["interval"] == ivjson(bound)
    partial = partial_diagnostics(box, lambda name: values.get(name) if name in ("C_00", "K_s", "I_q1") else None)
    assert partial["status"] == "MISSING_PARTIAL" and partial["C_ij"]["00"]["status"] == "MEASURED"
    assert partial["C_ij"]["01"]["interval"] is None and partial["K_t"]["interval"] is None
    assert partial["position_widths"]["q1"] is not None and partial["position_widths"]["q2"] is None
    zero_box = tuple((x, x) for x in mids)
    assert "K_s" not in interior_jobs(zero_box) and "K_t" not in interior_jobs(zero_box)
    print("PASS 15-integral plan and artificial polynomial assembly; partial rows retained")


if __name__ == "__main__":
    check_extrema()
    check_curvature_and_degeneracy()
    check_assembly()
    print("SYNTHETIC_ONLY: no H33 angular integral and no E1-E4 execution")
