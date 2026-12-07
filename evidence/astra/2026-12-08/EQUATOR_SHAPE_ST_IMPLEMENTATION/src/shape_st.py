"""Design 6526cfd: exact quadratic extrema and interior shape/position assembly.

All inputs to the extrema are exact rational endpoints of finite enclosures.
Only the final extrema and interval additions are rounded outwards to 128 bits.
Diagnostic widths never select a tree, an angular stage, a split or a budget.
"""

from fractions import Fraction as F
from itertools import product

from interval_math import add, arr, encode, intersect, ivjson, mul, ri, rounded

AXES = ("s", "t", "q1", "q2", "a")
ZERO = (F(0), F(0))


def width(iv):
    return encode(rounded(iv[1] - iv[0], True))


def interior_jobs(box):
    """Return the fixed, ordered integral specifications for one interior H box.

    Old-center jobs precede the additional shape jobs. Identical specifications
    are aliases, including the four corners of a degenerate shape rectangle.
    K_t is evaluated on all of S (no edge-only optimization).
    """
    if len(box) != 5 or any(lo > hi for lo, hi in box):
        raise ValueError("expected five ordered rational intervals")
    if box[0][0] < 1 or box[1][0] < 1 or box[4][0] < 0 or box[4][1] > F(1, 32):
        raise ValueError("shape enclosure requires the registered interior domain")
    if sum(max(abs(lo), abs(hi)) ** 2 for lo, hi in box[2:]) >= 1:
        raise ValueError("shape enclosure cannot be used on a contact box")
    jobs = {}

    def req(name, b, order=2, axis=-1):
        jobs[name] = tuple(["0", str(order), str(axis), *arr(b)])

    mid = tuple(((lo + hi) / 2,) * 2 for lo, hi in box)
    req("D", box)
    req("I0", mid)
    req("base", tuple(box[:4]) + (ZERO,))
    if box[4][1]:
        req("Haa", tuple(box[:4]) + ((F(0), box[4][1]),), 4)
    for i, name in enumerate(AXES):
        if box[i][0] < box[i][1]:
            req("I_" + name, box, 3 if i == 4 else 2, -1 if i == 4 else i)
    for i, j in product(range(2), repeat=2):
        req(f"C_{i}{j}", ((box[0][i],) * 2, (box[1][j],) * 2) + mid[2:])
    shape_box = tuple(box[:2]) + mid[2:]
    for i, name in enumerate(("s", "t")):
        if box[i][0] < box[i][1]:
            req("K_" + name, shape_box, 2, 5 + i)
    return jobs


def quadratic_coefficients(c, ks, kt, ds, dt):
    """Equation (4), ordered (constant, u, v, u², uv, v²)."""
    z00, z01, z10, z11 = (F(c[k]) for k in ("00", "01", "10", "11"))
    a, b = ds * ds * ks / 2, dt * dt * kt / 2
    return z00, z10 - z00 - a, z01 - z00 - b, a, z11 - z10 - z01 + z00, b


def quadratic_value(coefficients, u, v):
    c, d, e, a, b, f = coefficients
    return c + d * u + e * v + a * u * u + b * u * v + f * v * v


def quadratic_extrema(coefficients):
    """Exact extrema on [0,1]², including singular/flat boundary cases."""
    c, d, e, a, b, f = map(F, coefficients)
    candidates = {(F(u), F(v)) for u, v in product((0, 1), repeat=2)}
    if a:
        for v in (F(0), F(1)):
            u = -(d + b * v) / (2 * a)
            if 0 < u < 1:
                candidates.add((u, v))
    if f:
        for u in (F(0), F(1)):
            v = -(e + b * u) / (2 * f)
            if 0 < v < 1:
                candidates.add((u, v))
    det = 4 * a * f - b * b
    if det:
        u = (b * e - 2 * f * d) / det
        v = (b * d - 2 * a * e) / det
        if 0 < u < 1 and 0 < v < 1:
            candidates.add((u, v))
    # If det=0, an interior critical value extends to the boundary along
    # a null direction. Boundary candidates therefore still suffice.
    rows = [(u, v, quadratic_value((c, d, e, a, b, f), u, v))
            for u, v in sorted(candidates)]
    low, high = min(r[2] for r in rows), max(r[2] for r in rows)
    return (low, high), {
        "coefficients_exact": list(map(str, (c, d, e, a, b, f))),
        "determinant_exact": str(det), "singular_hessian": det == 0,
        "candidates_exact": [list(map(str, row)) for row in rows],
        "min_exact": str(low), "max_exact": str(high),
    }


def shape_range(corners, ks, kt, ds, dt):
    """Shape part of equation (3); omitted zero-width curvature is exact zero."""
    if ds < 0 or dt < 0:
        raise ValueError("negative shape width")
    if ds == 0:
        if corners["00"] != corners["10"] or corners["01"] != corners["11"]:
            raise ValueError("zero-width s must reuse identical corner enclosures")
        ks = ZERO
    if dt == 0:
        if corners["00"] != corners["01"] or corners["10"] != corners["11"]:
            raise ValueError("zero-width t must reuse identical corner enclosures")
        kt = ZERO
    if ks is None or kt is None:
        raise ValueError("missing nonzero-direction curvature")
    lower_coeff = quadratic_coefficients({k: v[0] for k, v in corners.items()}, ks[1], kt[1], ds, dt)
    upper_coeff = quadratic_coefficients({k: v[1] for k, v in corners.items()}, ks[0], kt[0], ds, dt)
    lr, lp = quadratic_extrema(lower_coeff)
    ur, up = quadratic_extrema(upper_coeff)
    if lr[0] > ur[1]:
        raise RuntimeError("INCONSISTENT: quadratic enclosure is reversed")
    return ri(lr[0], ur[1]), {"lower": lp, "upper": up}


DIAGNOSTIC_FIELDS = (
    "eq5_s_width", "eq5_t_width", "eq5_bound_exact", "eq5_bound_width_up",
    "corner_hull_width", "eq3_shape_width", "eq3_width", "old_center_width",
    "shape_after_direct_width", "shape_after_direct_even_width",
    "old_center_after_direct_width", "old_center_after_direct_even_width",
    "new_cumulative_width", "old_cumulative_width", "extrema",
)


def partial_diagnostics(box, get):
    """Keep missing fields and every available C/K in an incomplete stage."""
    result = {key: None for key in DIAGNOSTIC_FIELDS}
    result.update(status="MISSING_PARTIAL", reason="stage not completely evaluated",
                  C_ij={}, K_s=None, K_t=None,
                  position_widths={a: None for a in AXES[2:]},
                  flags={"zero_width_axes": [a for a, (lo, hi) in zip(AXES, box) if lo == hi],
                         "curvature_crosses_zero": {"s": None, "t": None},
                         "curvature_contains_zero": {"s": None, "t": None},
                         "singular_lower_hessian": None, "singular_upper_hessian": None})
    for key in ("00", "01", "10", "11"):
        iv = get("C_" + key)
        result["C_ij"][key] = {"status": "MEASURED" if iv is not None else "MISSING_PARTIAL",
                                "interval": None if iv is None else ivjson(iv)}
    for i, name in enumerate(("s", "t")):
        iv = get("K_" + name)
        skipped = box[i][0] == box[i][1]
        result["K_" + name] = {
            "status": "NOT_APPLICABLE_ZERO_WIDTH" if skipped else "MEASURED" if iv is not None else "MISSING_PARTIAL",
            "interval": None if iv is None else ivjson(iv), "domain": "S x {m}",
        }
        if iv is not None:
            result["flags"]["curvature_crosses_zero"][name] = iv[0] < 0 < iv[1]
            result["flags"]["curvature_contains_zero"][name] = iv[0] <= 0 <= iv[1]
        if skipped:
            result["eq5_" + name + "_width"] = encode(F(0))
    for i, name in enumerate(AXES[2:], 2):
        lo, hi = box[i]
        if lo == hi:
            result["position_widths"][name] = encode(F(0))
        else:
            iv = get("I_" + name)
            if iv is not None:
                mid = (lo + hi) / 2
                result["position_widths"][name] = width(mul(ri(lo - mid, hi - mid), iv))
    return result


def assemble_interior(box, value, previous=None, old_previous=None):
    """Return the adopted new interval and same-stage old/new diagnostics.

    Old center never tightens the adopted interval. Both independently valid
    intervals are checked for consistency; their widths are only reported.
    """
    terms, old_center, position = [], value("I0"), ZERO
    for i, (lo, hi) in enumerate(box):
        term = ZERO
        if lo < hi:
            mid = (lo + hi) / 2
            term = mul(ri(lo - mid, hi - mid), value("I_" + AXES[i]))
            old_center = add(old_center, term)
        terms.append(term)
        if i >= 2:
            position = add(position, term)
    direct = value("D")
    alo, ahi = box[4]
    correction = ZERO if not ahi else mul(ri(alo * alo / 2, ahi * ahi / 2), value("Haa"))
    even = add(value("base"), correction)
    corners = {key: value("C_" + key) for key in ("00", "01", "10", "11")}
    ds, dt = (hi - lo for lo, hi in box[:2])
    ks, kt = value("K_s") if ds else None, value("K_t") if dt else None
    shape, extrema = shape_range(corners, ks, kt, ds, dt)
    equation3 = add(shape, position)
    new_direct = intersect(equation3, direct)
    new_stage = intersect(new_direct, even)
    old_direct = intersect(old_center, direct)
    old_stage = intersect(old_direct, even)
    intersect(new_stage, old_stage)  # consistency only; not the adopted enclosure
    result = new_stage if previous is None else intersect(previous, new_stage)
    old_result = old_stage if old_previous is None else intersect(old_previous, old_stage)
    intersect(result, old_result)
    raw = {"direct": direct, "shape_pos": equation3, "even": even}
    scheduled = interior_jobs(box)
    diag = partial_diagnostics(box, lambda key: value(key) if key in scheduled else None)
    eq5_terms = [F(0) if k is None else d * d / 8 * (max(F(0), k[1]) - min(F(0), k[0]))
                 for k, d in ((ks, ds), (kt, dt))]
    corner_span = max(v[1] for v in corners.values()) - min(v[0] for v in corners.values())
    eq5 = corner_span + sum(eq5_terms) + position[1] - position[0]
    diag.update(
        status="MEASURED", reason=None,
        eq5_s_width=encode(rounded(eq5_terms[0], True)),
        eq5_t_width=encode(rounded(eq5_terms[1], True)),
        eq5_bound_exact=str(eq5), eq5_bound_width_up=encode(rounded(eq5, True)),
        corner_hull_width=encode(rounded(corner_span, True)),
        eq3_shape_width=width(shape), eq3_width=width(equation3),
        old_center_width=width(old_center),
        shape_after_direct_width=width(new_direct),
        shape_after_direct_even_width=width(new_stage),
        old_center_after_direct_width=width(old_direct),
        old_center_after_direct_even_width=width(old_stage),
        new_cumulative_width=width(result), old_cumulative_width=width(old_result),
        position_widths={name: width(term) for name, term in zip(AXES[2:], terms[2:])},
        position_terms={name: ivjson(term) for name, term in zip(AXES[2:], terms[2:])},
        position_interval=ivjson(position), shape_interval=ivjson(shape),
        eq3_interval=ivjson(equation3), old_center_interval=ivjson(old_center),
        old_stage_interval=ivjson(old_stage), old_cumulative_interval=ivjson(old_result),
        extrema=extrema,
    )
    diag["flags"]["singular_lower_hessian"] = extrema["lower"]["singular_hessian"]
    diag["flags"]["singular_upper_hessian"] = extrema["upper"]["singular_hessian"]
    r2 = {
        "status": "MEASURED", "axis_order": AXES,
        "parameter_widths": [width(iv) for iv in terms],
        "parameter_terms": [ivjson(iv) for iv in terms],
        "angle_width": width(value("I0")), "center_width_before_intersection": width(old_center),
        "intersection_width": width(result),
        "omitted_zero_width_axes": [a for a, (lo, hi) in zip(AXES, box) if lo == hi],
    }
    nonpositive = None
    for source, interval in (("old_center", old_center), ("old_stage", old_stage),
                             ("old_cumulative", old_result)):
        if interval[1] <= 0:
            nonpositive = {"source": source, "interval": ivjson(interval)}
            break
    return result, {"shape_st": diag, "R2": r2, "nonpositive_witness": nonpositive,
                    "components": {name: ivjson(iv) for name, iv in raw.items()},
                    "stage_interval": ivjson(new_stage), "interval": ivjson(result)}
