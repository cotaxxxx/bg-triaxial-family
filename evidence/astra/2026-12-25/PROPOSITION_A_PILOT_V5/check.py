"""Structural replay in exact rational arithmetic. Does not approximate surface integrals."""

import policy
import argparse
import json
from collections import defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from pathlib import Path
from geometry import (
    HOME_DIR,
    NGRID,
    V57,
    CURVES,
    ALL,
    region,
    daughters,
    geometry,
    sign_rows,
    rectangle_cover,
    rect,
    jobid,
    jobs,
    key,
    label_id,
)
from run import file_hash, write_json, fixed_inputs, MODES, BAD


def require(test, why):
    if not test:
        raise ValueError(why)


def interval(pair):
    require(isinstance(pair, list) and len(pair) == 2, "interval arity")
    a, b = map(F, pair)
    require(a <= b, "inverted interval")
    return a, b


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[1], a[1] - b[0]


def mul(a, b):
    terms = [x * y for x in a for y in b]
    return min(terms), max(terms)


def scale(a, k):
    return mul(a, (k, k))


def symmetric(a):
    m = max(abs(a[0]), abs(a[1]))
    return -m, m


def common(a, b):
    v = max(a[0], b[0]), min(a[1], b[1])
    require(v[0] <= v[1], "empty claimed intersection")
    return v


def contains(outer, inner):
    return outer[0] <= inner[0] <= inner[1] <= outer[1]


def elementary(fn, q):
    """Decimal sqrt/ln round correctly to nearest. Inflate both input and output."""
    with localcontext() as ctx:
        ctx.prec = 75
        v = D(q.numerator) / D(q.denominator)
        left = v.next_minus()
        right = v.next_plus()
        return F(getattr(left, fn)().next_minus()), F(getattr(right, fn)().next_plus())


def constants(row, axis, b):
    r = {k: interval(v) for k, v in row.items()}
    K = F(1) if axis == 1 else b[1]
    require(
        contains(r["K"], (K, K)) and r["m"] == (1, 1) and r["b"] == r["K"],
        "shape constants",
    )
    # Known rational brackets, finer than a 128-bit ulp; box K is recomputed.
    pi0 = F(
        "3.141592653589793238462643383279502884197169399375105820974944592307816406"
    )
    pi = (pi0, pi0 + F(1, 10**72))
    rt = elementary("sqrt", F(3))
    a = add((2, 2), mul(scale(pi, 2), (1 / rt[1], 1 / rt[0])))
    values = [
        add(scale(mul(pi, pi), F(1, 4)), scale(pi, K)),
        add(scale(pi, 2 * K), scale(a, K * K)),
        add(scale(a, 3 * K * K), scale(add(scale(pi, 4), scale(rt, 4)), K**3)),
    ]
    for j, v in enumerate(values, 1):
        require(contains(r["C" + str(j)], v), "incorrect C" + str(j))
    r["_formula_C2"] = values[1]
    r["_formula_C3"] = values[2]
    return r


def replay_integrals(raw, stats, q):
    require(bool(stats), "missing quadrature record")
    for key, m in stats.items():
        tag, name = key.rsplit("_", 1)
        require(
            m["q"] == q
            and 0 <= m["fallback_panels"] <= m["panels"]
            and m["panels"] > 0,
            "quadrature stage",
        )
        require(
            m["nodes"] == (m["panels"] - m["fallback_panels"]) * q * q,
            "quadrature nodes",
        )
        require(0 <= m["ellipse_cpu_s"] <= m["integral_cpu_s"], "angular clocks")
        partial = raw[tag + "_outside_" + name]
        cap = raw[tag + "_cap_" + name]
        val = interval(m["value"])
        require(contains(val, add(partial, symmetric(cap))), "integral assembly")
        widths = [interval(x) for x in m["widths"].values()]
        require(all(x[0] >= 0 for x in widths), "negative width")
        total = sum(x[1] for x in widths)
        # Different outward additions of the same endpoint widths can differ by ulps.
        size = max(F(1), abs(val[0]), abs(val[1]), total)
        require(abs(val[1] - val[0] - total) <= size / F(2**112), "width balance")


def stage_check(raw, root, b, n):
    stats = raw["_integrals"]
    R = constants({k: v for k, v in raw.items() if k != "_integrals"}, root[0], b)
    replay_integrals(R, stats, n)
    for tag, rec in stats.items():
        prefix, name = tag.rsplit("_", 1)
        if prefix == "zero":
            radius = (F(0), F(0))
        elif prefix == "center":
            radius = (F(0), b[5])
        elif prefix == "end":
            radius = (F(1), F(1))
        elif prefix == "box":
            radius = b[4:]
        else:
            raise ValueError("unknown ordinary integral")
        require(contains(interval(rec["radius"]), radius), "integral radius " + tag)

    def includes(name, a):
        require(contains(R[name], a), "stage formula " + name)

    z = region(root[3])
    lo, hi = b[4:]
    u = (lo * lo, hi * hi)
    require("H" in R, "missing H")

    def linked(field, tag):
        require(R[field] == interval(stats[tag]["value"]), "integral linkage " + field)

    if z == 0:
        require(lo > 0 or "H_direct" not in R, "division at zero")
        linked("A", "zero_e2")
        linked("I40", "zero_e4")
        linked("I4", "zero_e4" if hi == 0 else "center_e4")
        require(contains(R["expanded_r"], (0, hi)), "missing center extension")
        includes("B", scale(R["I40"], F(1, 6)))
        includes("Hu_center", scale(R["I4"], F(1, 6)))
        includes("remainder", scale(mul(u, symmetric(sub(R["I4"], R["I40"]))), F(1, 6)))
        includes("H_center", add(R["A"], mul(u, R["Hu_center"])))
        includes("H_taylor", add(add(R["A"], mul(u, R["B"])), R["remainder"]))
        includes(
            "E_ext_formula", add(R["A"], scale(mul((0, hi * hi), R["I4"]), F(1, 2)))
        )
        includes("E_box_formula", add(R["A"], scale(mul(u, R["I4"]), F(1, 2))))
        ext = interval(stats["zero_e2" if hi == 0 else "center_e2"]["value"])
        require(R["E_star"] == common(ext, R["E_ext_formula"]), "extended E")
        H = common(common(R["H_center"], R["H_taylor"]), R["E_star"])
        if "H_direct" in R:
            linked("g_direct", "box_g")
            require(R["g"] == R["g_direct"], "center direct g")
            H = common(H, R["H_direct"])
        if "e2" in R:
            expanded = common(R["E_star"], R["E_box_formula"])
            if "e2_direct" in R:
                linked("e2_direct", "box_e2")
                expanded = common(expanded, R["e2_direct"])
            require(R["e2"] == expanded, "center E2 intersection")
        require(R["H"] == H, "center intersection")
        if "Hu_direct" in R:
            require(
                R["Hu"] == common(R["Hu_direct"], R["Hu_center"]), "Hu intersection"
            )
        else:
            require(R["Hu"] == R["Hu_center"], "Hu center")
    if z == 2:
        linked("g_direct", "box_g")
        linked("T", "box_g" if lo == 1 else "end_g")
        eta = (
            F(0)
            if lo == 1
            else dict(zip(NGRID, (F(1, 16), F(1, 64), F(1, 256), F(1, 1024))))[n]
        )
        delta = 1 - lo
        require(
            contains(R["eta"], (eta, eta))
            and contains(R["r0"], (lo, lo))
            and contains(R["delta"], (delta, delta)),
            "cap geometry",
        )
        for tag, pos, gn in [("box", lo, "g_direct"), ("end", F(1), "T")]:
            if tag == "end" and lo == 1:
                tag = "box"
            cap_eta = eta if tag == "box" else F(0)
            includes(tag + "_cap_g", scale(R["C1"], cap_eta**2 / 4))
            includes(gn, add(R[tag + "_outside_g"], symmetric(R[tag + "_cap_g"])))
        includes("g_transfer", add(R["T"], symmetric(scale(R["C2"], delta))))
        require(
            R["g"] == common(R["g_direct"], R["g_transfer"]),
            "gradient transfer intersection",
        )
        if "e2_direct" not in R:
            require(R["H"][0] > 0 or R["H"][1] < 0, "omitted E2 without H sign")
        else:
            linked("e2_direct", "box_e2")
            linked("N", "box_e2" if lo == 1 else "end_e2")
            for tag, pos, hn in [("box", lo, "e2_direct"), ("end", F(1), "N")]:
                if tag == "end" and lo == 1:
                    tag = "box"
                cap_eta = eta if tag == "box" else F(0)
                rt = elementary("sqrt", pos) if pos != 1 else (F(1), F(1))
                ideal = mul(
                    scale(R["_formula_C2"], cap_eta / 2), (1 / rt[1], 1 / rt[0])
                )
                require(contains(R[tag + "_cap_e2"], ideal), "cap Hessian bound")
                includes(hn, add(R[tag + "_outside_e2"], symmetric(R[tag + "_cap_e2"])))
            if delta:
                rt = elementary("sqrt", lo)
                lg = elementary("ln", 2 / delta)
                cap = mul(
                    scale(R["_formula_C2"], delta / 2), (1 + 1 / rt[1], 1 + 1 / rt[0])
                )
                outer = mul(scale(R["_formula_C3"], delta / (2 * lo)), lg)
                for name, vals in (("transfer_cap", cap), ("transfer_outer", outer)):
                    require(contains(R[name], vals), "transfer component " + name)
            else:
                require(
                    R["transfer_cap"] == R["transfer_outer"] == (0, 0),
                    "endpoint transfer",
                )
            includes("M_pole", add(R["transfer_cap"], R["transfer_outer"]))
            includes("e2_transfer", add(R["N"], symmetric(R["M_pole"])))
            require(
                R["e2"] == common(R["e2_direct"], R["e2_transfer"]),
                "Hessian transfer intersection",
            )
    if z == 1:
        linked("g_direct", "box_g")
        if "e2_direct" in R:
            linked("e2_direct", "box_e2")
        require(
            R["g"] == R["g_direct"] and ("e2" not in R or R["e2"] == R["e2_direct"]),
            "middle inputs",
        )
    if "H_direct" in R:
        includes("H_direct", mul(R["g"], (1 / hi, 1 / lo)))
        if z:
            require(R["H"] == R["H_direct"], "direct H")
    if "Hu_direct" in R:
        includes(
            "Hu_direct", mul(sub(R["e2"], R["H"]), (1 / (2 * hi**2), 1 / (2 * lo**2)))
        )
        if z:
            require(R["Hu"] == R["Hu_direct"], "direct slope")
    if z:
        require("H_direct" in R, "direct H absent")
        if "Hu" in R:
            require("Hu_direct" in R, "unlinked slope")
        if "e2" in R:
            require("e2_direct" in R, "unlinked E")
    return R


def c1_check(raw, root, b, q):
    require(q in (10, 14, 16) and 0 < b[4] <= b[5] < 1, "C1 domain")
    stats = raw["_integrals"]
    R = {k: interval(v) for k, v in raw.items() if k != "_integrals"}
    C = constants(
        {
            "m": ["1", "1"],
            "b": raw["K"],
            "K": raw["K"],
            **{f"C{k}": raw[f"C{k}_constant"] for k in (1, 2, 3)},
        },
        root[0],
        b,
    )

    def inc(name, target):
        require(contains(R[name], target), "C1 assembly " + name)

    def link(name, tag):
        require(R[name] == interval(stats[tag]["value"]), "C1 integral link " + name)

    normal = {k: v for k, v in stats.items() if not k.startswith("joint_derivatives_")}
    replay_integrals(R, normal, q)
    lo, hi = b[4:]
    m = [(b[2 * j] + b[2 * j + 1]) / 2 for j in range(3)]
    d = [(b[2 * j + 1] - b[2 * j]) / 2 for j in range(3)]
    rinv = (1 / hi, 1 / lo)
    uinv = (1 / (2 * hi**2), 1 / (2 * lo**2))
    link("g_direct", "box_g")
    link("e2_direct", "box_e2")
    inc("H_direct", mul(R["g_direct"], rinv))
    g = R["g_direct"]
    e = R["e2_direct"]
    for tag, radius, eta in (
        (
            "box",
            (lo, hi),
            (
                dict(zip(NGRID, (F(1, 16), F(1, 64), F(1, 256), F(1, 1024))))[q]
                if lo >= F(3, 4)
                else F(0)
            ),
        ),
        ("center", (m[2], m[2]), F(0)),
    ):
        for channel in ("g", "e2"):
            rec = stats[tag + "_" + channel]
            require(
                contains(interval(rec["radius"]), radius)
                and contains(interval(rec["eta"]), (eta, eta)),
                "C1 ordinary integral geometry",
            )
            if not eta:
                require(R[tag + "_cap_" + channel] == (0, 0), "noncap error")
    if lo >= F(3, 4):
        eta = dict(zip(NGRID, (F(1, 16), F(1, 64), F(1, 256), F(1, 1024))))[q]
        delta = 1 - lo
        require(contains(R["eta"], (eta, eta)), "eta")
        inc("box_cap_g", scale(C["C1"], eta**2 / 4))
        rt = elementary("sqrt", lo)
        lg = elementary("ln", 2 / delta)
        require(
            contains(
                R["box_cap_e2"],
                mul(scale(C["_formula_C2"], eta / 2), (1 / rt[1], 1 / rt[0])),
            ),
            "C1 cap E2",
        )
        for ch in ("g", "e2"):
            rec = stats["end_" + ch]
            require(
                interval(rec["radius"]) == (1, 1)
                and interval(rec["eta"]) == (0, 0)
                and R["end_cap_" + ch] == (0, 0),
                "endpoint integral geometry",
            )
        link("T", "end_g")
        link("N", "end_e2")
        require(
            contains(
                R["transfer_cap"],
                mul(scale(C["_formula_C2"], delta / 2), (1 + 1 / rt[1], 1 + 1 / rt[0])),
            ),
            "C1 transfer cap",
        )
        require(
            contains(
                R["transfer_outer"], mul(scale(C["_formula_C3"], delta / (2 * lo)), lg)
            ),
            "C1 transfer outer",
        )
        inc("g_transfer", add(R["T"], symmetric(scale(C["C2"], delta))))
        inc("H_transfer", mul(R["g_transfer"], rinv))
        inc(
            "e2_transfer",
            add(R["N"], symmetric(add(R["transfer_cap"], R["transfer_outer"]))),
        )
        g = common(g, R["g_transfer"])
        e = common(e, R["e2_transfer"])
    inc("H_old", mul(g, rinv))
    require(R["e2_old"] == e, "old E2")
    inc("Hu_direct", mul(sub(e, R["H_old"]), uinv))
    inc("H_center", scale(interval(stats["center_g"]["value"]), 1 / m[2]))
    link("e2_center", "center_e2")
    names = ("H_s", "H_t", "H_r", "e2_s", "e2_t", "e2_r")
    dim = {10: 0, 14: 2, 16: 3}[q]
    nsub = 2**dim
    require(
        set(stats) - set(normal) == {f"joint_derivatives_{i}" for i in range(nsub)},
        "derivative partition",
    )
    hull = {k: [] for k in names}
    for j in range(nsub):
        rec = stats[f"joint_derivatives_{j}"]
        require(rec["complete"] and rec["q"] == q, "incomplete C1 derivative")
        subbox = list(b)
        for a in range(dim):
            subbox[2 * a + (0 if (j >> (dim - 1 - a)) & 1 else 1)] = m[a]
        require(len(rec["physical_box"]) == 3, "derivative box arity")
        for a in range(3):
            require(
                contains(
                    interval(rec["physical_box"][a]), tuple(subbox[2 * a : 2 * a + 2])
                ),
                "derivative subbox",
            )
        require(
            rec["nodes"] == (rec["panels"] - rec["fallback_panels"]) * q * q
            and rec["panels"] > 0,
            "joint nodes",
        )
        require(set(rec["channels"]) == set(names), "joint channels")
        for k in names:
            ch = rec["channels"][k]
            val = interval(ch["value"])
            hull[k].append(val)
            require(
                contains(interval(ch["width"]), (val[1] - val[0], val[1] - val[0])),
                "joint width",
            )
            require(
                all(interval(x)[0] >= 0 for x in ch["widths"].values()),
                "joint negative width",
            )
            require(
                ch["panels"] == rec["panels"] and ch["nodes"] == rec["nodes"],
                "joint counts",
            )
    for j, k in enumerate(names):
        target = min(x[0] for x in hull[k]), max(x[1] for x in hull[k])
        require(R[k] == target, "derivative hull " + k)
        inc(k + "_term", mul((-d[j % 3], d[j % 3]), R[k]))
    for n in ("H", "e2"):
        target = R[n + "_center"]
        for a in ("s", "t", "r"):
            target = add(target, R[n + "_" + a + "_term"])
        inc(n + "_C1", target)
        require(R[n] == common(R[n + "_old"], R[n + "_C1"]), "C1 final " + n)
    inc("Hu_C1", mul(sub(R["e2_C1"], R["H_C1"]), uinv))
    # Reconstruct exact rational slope; separately check final rounded intersection.
    ideal = common(common(R["Hu_direct"], R["Hu_C1"]), mul(sub(R["e2"], R["H"]), uinv))
    require(
        contains(R["Hu"], ideal)
        and contains(common(R["Hu_direct"], R["Hu_C1"]), R["Hu"]),
        "C1 final Hu",
    )
    return R


def e_check(raw, root, b, q):
    stats = raw["_integrals"]
    R = {k: interval(v) for k, v in raw.items() if k != "_integrals"}
    require(
        set(stats) == {"center_e2", "expanded"} and q == 10 and b[5] <= F(1, 4),
        "E unit",
    )
    require(not ({"H", "e2", "Hu"} & R.keys()), "foreign channel")
    m = stats["expanded"]
    v = stats["center_e2"]
    replay_integrals(R, {"center_e2": v}, q)
    require(
        m["complete"]
        and m["q"] == 10
        and m["panels"] > 0
        and m["nodes"] == 100 * (m["panels"] - m["fallback_panels"]),
        "E panels",
    )
    require(set(m["channels"]) == {"e2_s", "e2_t", "e2_r"}, "E derivative channels")
    target = R["e2_center"]
    require(target == interval(v["value"]) and interval(v["eta"]) == (0, 0), "E center")
    for j, k in enumerate(("e2_s", "e2_t", "e2_r")):
        l, h = b[2 * j : 2 * j + 2]
        c = (l + h) / 2
        require(contains(interval(m["physical_box"][j]), (l, h)), "E domain")
        require(contains(R["mid_" + k], (c, c)), "E midpoint")
        if j == 2:
            require(contains(interval(v["radius"]), (c, c)), "E center radius")
        require(R[k] == interval(m["channels"][k]["value"]), "E derivative")
        term = R[k + "_term"]
        require(contains(term, mul((l - c, h - c), R[k])), "E term")
        target = add(target, term)
    require(contains(R["E_star"], target), "E sum")
    return R


def winner(vals):
    for name in ("H", "e2", "Hu"):
        if name in vals:
            a, b = vals[name]
            if name == "H" and a > 0:
                return name, a
            if b < 0:
                return name, -b
    return None, None


def component(d, root, b, q, name):
    if name == "direct":
        return stage_check(d, root, b, q)
    if name == "C1":
        return c1_check(d, root, b, q)
    if name in ("two", "E"):
        return e_check(d, root, b, q)
    stats = d["_integrals"]
    vals = {k: interval(x) for k, x in d.items() if k != "_integrals"}
    replay_integrals(vals, stats, q)
    m = (b[4] + b[5]) / 2
    tags = {"center_e2": ("e2", (m, m))}
    if name == "point-C1":
        tags["center_g"] = ("g", (m, m))
        require(b[4] > 0, "invalid H point")
    if name == "Q":
        tags = {"zero_e2": ("A", (0, 0)), "center_e4": ("I4", (0, b[5]))}
    require(set(stats) == set(tags), "extra integral")
    for k, (v, r) in tags.items():
        require(
            vals[v] == interval(stats[k]["value"])
            and interval(stats[k]["eta"]) == (0, 0)
            and contains(interval(stats[k]["radius"]), r),
            "point or Q linkage",
        )


def replay(root, path, b, cache, events):
    from schedule import program

    seq = program(root, path, b, cache)
    index = 0
    acc = {}
    stages = 0
    lastq = None
    lastcost = 0
    mid = None
    try:
        task = next(seq)
        while True:
            require(index < len(events), "missing stage")
            row = events[index]
            index += 1
            require(
                row["task"] == task and row["path"] == path,
                "reservation or source mismatch",
            )
            op = task["method"]
            if op in ("gate", "reuse"):
                require(row == dict(type=op, path=path, task=task), "control event")
                if op == "reuse":
                    for ticket in row["task"]["tickets"]:
                        require(
                            ticket["source"] == task["source"]
                            and ticket["source"] < path
                            and ticket["complete"] is True
                            and ticket["axis"] == root[0]
                            and ticket["P"] == list(map(str, b[:4]))
                            and ticket["R"] == "1/16"
                            and b[5] <= F(1, 16)
                            and ticket["n"] in (10, 14),
                            "unusable leading ticket",
                        )
                task = seq.send(None)
                continue
            q = task["n"]
            if q != lastq:
                lastcost = 0
                mid = None
                lastq = q
            cost = row["stage_cpu"]
            cap = policy.CAP[q]
            require(
                row["limit"] == cap
                and row["before"] == acc
                and row["reuse_mid"] == (mid is not None and op == "C1")
                and lastcost - 1e-7 <= cap - row["stage_remaining"] <= cost + 1e-7,
                "stage budget",
            )
            if row["type"] in ("failure", "cut"):
                require(index == len(events), "continued after cut")
                if row["type"] == "cut":
                    require(
                        min(row["remaining"]) > 0
                        and (
                            row["status"] == "STAGE_LIMIT"
                            or (
                                op == "lead"
                                and row["status"] == "FALLBACK"
                                and json.loads(row["stdout"])["fallback"] > 0
                            )
                        ),
                        "invalid cut",
                    )
                else:
                    require(row["status"] in BAD | {"BUDGET"}, "failure state")
                seq.close()
                return acc, stages, row["status"] if row["type"] == "failure" else None
            raw = row["raw"]
            require(
                row["type"] == "stage"
                and cost < cap
                and min(row["parent_remaining"]) > 0
                and len(row["seconds"]) == len(raw)
                and all(min(t) >= 0 for t in row["seconds"])
                and sum(t[0] for t in row["seconds"]) <= cost - lastcost + 1e-6,
                "invalid stage",
            )
            lastcost = cost
            if op == "lead":
                require(len(raw) == 1, "one leading receipt")
                result = seq.send(raw[0])
            else:
                require(len(raw) == len(task["boxes"]), "unit count")
                for d, x in zip(raw, task["boxes"]):
                    component(d, root, tuple(map(F, x)), q, op)
                if op == "point-C1":
                    mid = raw[0]
                if row["reuse_mid"]:
                    for tag in ("center_e2", "center_g"):
                        require(
                            raw[0]["_integrals"][tag] == mid["_integrals"][tag],
                            "wrong reused midpoint",
                        )
                result = seq.send(raw)
            require(result == row["result"], "assembly mismatch")
            acc = result["after"]
            stages += 1
            task = seq.send(None)
    except StopIteration as done:
        require(index == len(events), "trailing stage")
        return done.value, stages, None


def old_job_check(file, root, kind, parent, mode, identity, samples, holes):
    data = [json.loads(x) for x in file.read_text().splitlines()]
    header = data[0]
    end = data[-1]
    require(
        header
        == dict(
            type="begin",
            root=list(root),
            kind=kind,
            box=list(map(str, parent)),
            identity=identity,
        ),
        "job header",
    )
    require(end["type"] == "end", "incomplete journal")
    stack = [("", parent)]
    acc = {}
    levels = 0
    stage_count = 0
    states = set()
    nodes = 0
    opened = 0
    failed = None
    phase = 0
    state = "ready"
    last = 0
    prior = {}
    frontier = None
    for row in data[1:-1]:
        require(stack, "extraneous node")
        path, b = stack[-1]
        require(row.get("path") == path, "DFS path or interrupted journal")
        typ = row["type"]
        if typ == "gate":
            require(state == "gate" and row["n"] == q, "unexpected gate")
            test = policy.gate(q, b, prior, post, original)
            require(row == dict(type="gate", path=path, n=q, **test), "gate mismatch")
            state = "ready" if test["advance"] else "split"
            levels += 1
            phase = 0
            last = 0
            continue
        if typ in ("stage", "cut", "failure"):
            require(
                not frontier and state == "ready" and levels < len(NGRID),
                "unexpected computation",
            )
            q = NGRID[levels]
            parts = policy.phases(region(root[3]), q, b)
            part = parts[phase]
            limit = policy.cap(q, b)
            require(
                row["n"] == q and row["method"] == part and row["limit"] == limit,
                "wrong stage",
            )
            require(
                {k: interval(v) for k, v in row["before"].items()} == acc,
                "prior stages",
            )
            if not phase:
                prior = row["before"]
            require(
                0 <= last <= row["stage_cpu"]
                and row["stage_remaining"] <= limit - last + 1e-8,
                "clock",
            )
            if typ == "cut":
                require(
                    row["status"] == "STAGE_LIMIT"
                    and min(row["remaining"]) > 0
                    and (
                        row["stage_cpu"] >= limit
                        or (
                            row["stage_remaining"] < row["parent_remaining"][0]
                            and row["reason"]
                            in ("4", "-27", "-24", "deadline before stage")
                        )
                    ),
                    "invalid stage cutoff",
                )
                state = "split"
                continue
            if typ == "failure":
                failed = row["status"]
                state = "failed"
                require(failed in BAD | {"BUDGET"}, "failure type")
                if failed == "BUDGET":
                    require(
                        min(row["remaining"]) <= 0
                        or "wall" in row["reason"]
                        or row["parent_remaining"][0] <= row["stage_remaining"],
                        "budget priority",
                    )
                continue
            last = row["stage_cpu"]
            require(
                row["stage_remaining"] > 0
                and last < limit
                and min(row["seconds"]) >= 0
                and min(row["parent_remaining"]) > 0,
                "overtime",
            )
            original = row["raw"]
            domain = (*b[:4], F(0), b[5]) if part == "E" else b
            {"C1": c1_check, "E": e_check, "direct": stage_check}[part](
                original, root, domain, q
            )
            post = policy.refine(row["before"], original, b, part)
            require(post == row["after"], "accepted enclosure")
            acc = {k: interval(v) for k, v in post.items()}
            phase += 1
            stage_count += 1
            if winner(acc)[0]:
                state = "covered"
            elif phase == len(parts):
                state = "gate"
            continue
        require(
            typ == "node"
            and tuple(map(F, row["box"])) == b
            and row["depth"] == len(path),
            "wrong physical box",
        )
        require(row["shape_label"] == label_id(root, b), "shape coordinates")
        meta = (
            None
            if row.get("reason") == "unopened frontier"
            else constants(row["constants"], root[0], b)
        )
        status = row["status"]
        rule, margin = winner(acc)
        stack.pop()
        nodes += 1
        unopened = row.get("reason") == "unopened frontier"
        if frontier:
            require(unopened and status == frontier, "resumed stopped parent")
        if unopened:
            require(
                (status != "PARTIAL" or frontier == "PARTIAL")
                and state == "ready"
                and levels == phase == 0
                and status in ("BUDGET", "BOX_LIMIT", "PARTIAL"),
                "frontier",
            )
            frontier = status
        elif status in BAD | {"BUDGET"}:
            require(failed == status, "unstated failure")
            frontier = "BUDGET" if status == "BUDGET" else "PARTIAL"
        if not unopened and status != "INHERITED":
            require("accepted" in row, "missing final intervals")
        if "accepted" in row:
            require(
                acc == {k: interval(v) for k, v in row["accepted"].items()},
                "node accepted interval",
            )
        if status == "INHERITED":
            require(
                levels == phase == 0 and state == "ready" and row["source"] == V57,
                "inheritance source",
            )
            if row["scope"] == "sphere":
                upper = b[1] * b[3]
                if upper != 1:
                    require(
                        contains(meta["log_st"], elementary("ln", upper)), "log bound"
                    )
                else:
                    require(meta["log_st"] == (0, 0), "sphere")
                require(meta["log_st"][1] <= F(1, 100000), "sphere inclusion")
            else:
                require(
                    row["scope"] == "strip"
                    and 1 < b[0]
                    and b[1] <= 1 + F(1, 2**39)
                    and 2 <= b[2] <= b[3] <= 5,
                    "open strip",
                )
        elif status == "COVERED":
            require(
                rule is not None and row["rule"] == rule and state == "covered",
                "leaf rule",
            )
            require(
                row["inequality"]
                == ("H>0" if rule == "H" and acc["H"][0] > 0 else rule + "<0"),
                "leaf inequality",
            )
        elif status == "SPLIT":
            require(
                not rule and state == "split" and len(path) < 24 and mode != "entry",
                "invalid split",
            )
            col, mid, left, right = daughters(b, parent)
            require(
                row["direction"] == col // 2 and F(row["mid"]) == mid, "split location"
            )
            stack.extend([(path + "1", right), (path + "0", left)])
        else:
            require(
                status in {"BUDGET", "BOX_LIMIT", "DEPTH_LIMIT", "UNRESOLVED", *BAD},
                "unknown status",
            )
            require(
                not rule and (failed is None or failed == status),
                "failed stage used or relabeled",
            )
            if status == "DEPTH_LIMIT":
                require(len(path) == 24 and state == "split", "depth")
            if status == "UNRESOLVED":
                require(
                    state == "split"
                    and (mode == "entry" or daughters(b, parent) is None),
                    "unfinished decision",
                )
            if status == "BOX_LIMIT":
                require(opened >= 4095, "premature box limit")
            holes[root[0]].add(b[:4])
        if status != "SPLIT":
            states.add(status)
        if status in ("COVERED", "INHERITED"):
            info = (margin if margin is not None else F(0), b, tuple(root), path)
            main = (root[0], region(root[3]), rule or "inherit/" + row["scope"])
            for tag in (
                [main]
                + ([("pole",)] if b[5] == 1 else [])
                + ([("edge-s1",)] if b[0] == 1 else [])
                + (
                    [("corner-short",)]
                    if root[0] == 1 and b[1] == F(16, 5) and b[3] == 6
                    else []
                )
            ):
                samples[tag].append(info)
        if row.get("reason") != "unopened frontier":
            opened += 1
        acc = {}
        levels = 0
        failed = None
        phase = 0
        state = "ready"
        last = 0
    require(
        not stack and set(end["statuses"]) == states and stage_count == end["stages"],
        "frontier or summary mismatch",
    )
    require(opened == end["opened"] and opened <= 4095, "box budget")
    return end


def job_check(file, root, kind, parent, mode, identity, samples, holes):
    if region(root[3]):
        return old_job_check(file, root, kind, parent, mode, identity, samples, holes)
    data = [json.loads(x) for x in file.read_text().splitlines()]
    header = data[0]
    end = data[-1]
    require(
        header
        == dict(
            type="begin",
            root=list(root),
            kind=kind,
            box=list(map(str, parent)),
            identity=identity,
        ),
        "job header",
    )
    require(end["type"] == "end", "incomplete journal")
    stack = [("", parent)]
    acc = {}
    levels = 0
    stage_count = 0
    states = set()
    nodes = 0
    opened = 0
    failed = None
    phase = 0
    state = "ready"
    last = 0
    prior = {}
    frontier = None
    cache = {}
    events = []
    for row in data[1:-1]:
        require(stack, "extraneous node")
        path, b = stack[-1]
        require(row.get("path") == path, "DFS order")
        typ = row["type"]
        if typ != "node":
            events.append(row)
            continue
        if row.get("reason") == "unopened frontier" or row["status"] == "INHERITED":
            require(not events, "numerics on unopened box")
        else:
            values, count, failed = replay(root, path, b, cache, events)
            acc = {k: interval(v) for k, v in values.items()}
            stage_count += count
            state = "covered" if winner(acc)[0] else "split"
            if failed:
                require(row["status"] == failed, "ignored failure")
        events = []
        require(
            typ == "node"
            and tuple(map(F, row["box"])) == b
            and row["depth"] == len(path),
            "wrong physical box",
        )
        require(row["shape_label"] == label_id(root, b), "shape coordinates")
        meta = (
            None
            if row.get("reason") == "unopened frontier"
            else constants(row["constants"], root[0], b)
        )
        status = row["status"]
        rule, margin = winner(acc)
        stack.pop()
        nodes += 1
        unopened = row.get("reason") == "unopened frontier"
        if frontier:
            require(unopened and status == frontier, "resumed stopped parent")
        if unopened:
            require(
                (status != "PARTIAL" or frontier == "PARTIAL")
                and state == "ready"
                and levels == phase == 0
                and status in ("BUDGET", "BOX_LIMIT", "PARTIAL"),
                "frontier",
            )
            frontier = status
        elif status in BAD | {"BUDGET"}:
            require(failed == status, "unstated failure")
            frontier = "BUDGET" if status == "BUDGET" else "PARTIAL"
        if not unopened and status != "INHERITED":
            require("accepted" in row, "missing final intervals")
        if "accepted" in row:
            require(
                acc == {k: interval(v) for k, v in row["accepted"].items()},
                "node accepted interval",
            )
        if status == "INHERITED":
            require(
                levels == phase == 0 and state == "ready" and row["source"] == V57,
                "inheritance source",
            )
            if row["scope"] == "sphere":
                upper = b[1] * b[3]
                if upper != 1:
                    require(
                        contains(meta["log_st"], elementary("ln", upper)), "log bound"
                    )
                else:
                    require(meta["log_st"] == (0, 0), "sphere")
                require(meta["log_st"][1] <= F(1, 100000), "sphere inclusion")
            else:
                require(
                    row["scope"] == "strip"
                    and 1 < b[0]
                    and b[1] <= 1 + F(1, 2**39)
                    and 2 <= b[2] <= b[3] <= 5,
                    "open strip",
                )
        elif status == "COVERED":
            require(
                rule is not None and row["rule"] == rule and state == "covered",
                "leaf rule",
            )
            require(
                row["inequality"]
                == ("H>0" if rule == "H" and acc["H"][0] > 0 else rule + "<0"),
                "leaf inequality",
            )
        elif status == "SPLIT":
            require(
                not rule and state == "split" and len(path) < 24 and mode != "entry",
                "invalid split",
            )
            col, mid, left, right = daughters(b, parent)
            require(
                row["direction"] == col // 2 and F(row["mid"]) == mid, "split location"
            )
            stack.extend([(path + "1", right), (path + "0", left)])
        else:
            require(
                status in {"BUDGET", "BOX_LIMIT", "DEPTH_LIMIT", "UNRESOLVED", *BAD},
                "unknown status",
            )
            require(
                not rule and (failed is None or failed == status),
                "failed stage used or relabeled",
            )
            if status == "DEPTH_LIMIT":
                require(len(path) == 24 and state == "split", "depth")
            if status == "UNRESOLVED":
                require(
                    state == "split"
                    and (mode == "entry" or daughters(b, parent) is None),
                    "unfinished decision",
                )
            if status == "BOX_LIMIT":
                require(opened >= 4095, "premature box limit")
            holes[root[0]].add(b[:4])
        if status != "SPLIT":
            states.add(status)
        if status in ("COVERED", "INHERITED"):
            info = (margin if margin is not None else F(0), b, tuple(root), path)
            main = (root[0], region(root[3]), rule or "inherit/" + row["scope"])
            for tag in (
                [main]
                + ([("pole",)] if b[5] == 1 else [])
                + ([("edge-s1",)] if b[0] == 1 else [])
                + (
                    [("corner-short",)]
                    if root[0] == 1 and b[1] == F(16, 5) and b[3] == 6
                    else []
                )
            ):
                samples[tag].append(info)
        if row.get("reason") != "unopened frontier":
            opened += 1
        acc = {}
        levels = 0
        failed = None
        phase = 0
        state = "ready"
        last = 0
    require(
        not events
        and not stack
        and set(end["statuses"]) == states
        and stage_count == end["stages"],
        "frontier or summary mismatch",
    )
    require(opened == end["opened"] and opened <= 4095, "box budget")
    return end


def verify(mode, folder, out):
    sums = (folder / "RESULT_SHA256SUMS").read_text().splitlines()
    signed = {}
    for l in sums:
        h, name = l.split("  ")
        require(Path(name).name == name and name not in signed, "hash list")
        signed[name] = h
    require(
        set(signed)
        == {p.name for p in folder.iterdir() if p.name != "RESULT_SHA256SUMS"},
        "file inventory",
    )
    for n, h in signed.items():
        require(file_hash(folder / n) == h, "result hash " + n)
    env = json.loads((folder / "environment.json").read_text())
    require(
        env["grade"] == "DIAGNOSTIC_ONLY"
        and env["mode"] == mode
        and env["inputs"] == fixed_inputs()
        and tuple(env["limits"]) == MODES[mode],
        "input identity",
    )
    require(
        env["frozen_sha256"] == file_hash(HOME_DIR / "FROZEN.sha256"), "frozen manifest"
    )
    require(
        env["approval"] and env["approval"] != env["implementation_approval"],
        "execution approval",
    )
    from campaign import stable

    rep = folder.parent / "reproduction"
    require(
        file_hash(rep / "summary.json") == env["reproduction"], "reproduction receipt"
    )
    receipt = json.loads((rep / "summary.json").read_text())
    boxes = json.loads((HOME_DIR / "reference/boxes.json").read_text())
    require(
        receipt["exact_match"] and len(receipt["records"]) == len(boxes) == 8,
        "reproduction incomplete",
    )
    for row, b in zip(receipt["records"], boxes):
        require(
            row["id"] == b["id"] and row["rc"] == 0 and row["exact"],
            "reproduction receipt row",
        )
        fname = b["id"]
        require(
            stable(json.loads((rep / (fname + ".stdout.jsonl")).read_text()))
            == stable(
                json.loads(
                    (HOME_DIR / "reference" / (fname + "_q10.stdout.jsonl")).read_text()
                )
            ),
            "reproduction endpoints " + fname,
        )
    run = json.loads((folder / "run.json").read_text())
    expected = jobs(mode)
    samples = defaultdict(list)
    holes = {1: set(), 2: set()}
    selected = set()
    finished = set()
    labels = set()
    status = set()
    for root, kind, b in expected:
        fid = jobid(root, kind)
        if kind in ("parent", "retry", "arc"):
            selected.add(root)
        if fid not in run["jobs"]:
            if kind in ("parent", "retry", "arc"):
                holes[root[0]].add(b[:4])
            require(run["state"] != "finished", "missing job in completed run")
            continue
        result = job_check(
            folder / (fid + ".jsonl"),
            root,
            kind,
            b,
            mode,
            signed["environment.json"],
            samples,
            holes,
        )
        require(result == run["jobs"][fid], "root summary mismatch")
        finished.add(fid)
        status.update(result["statuses"])
        if kind in ("parent", "retry", "arc"):
            labels.add(root[:3])
    require(finished == set(run["jobs"]), "extraneous job")
    require({p.stem for p in folder.glob("*.jsonl")} == finished, "ledger inventory")
    for root in ALL:
        if root not in selected:
            holes[root[0]].add(geometry(root)[:4])
    # Tile overlays are referenced by every shape_label via exact y=1/s.
    label_summary = {}
    if mode != "entry":
        for i, j, l in sorted(labels):
            root = i, j, l, 0
            b = geometry(root)
            by = defaultdict(list)
            for q, clip, ident, predicate in sign_rows(root, b):
                by[q].append(clip)
            for q in CURVES[i]:
                require(
                    rectangle_cover(rect(b), by[q]),
                    "endpoint atlas gap: " + str((i, j, l, q)),
                )
            label_summary[str((i, j, l))] = [len(by[q]) for q in CURVES[i]]
    audit = {}
    for tag, items in samples.items():
        first = min(items)
        rest = [x for x in items if x != first]
        pair = [first] + (
            [min(rest, key=lambda x: (key(x[2], x[3]), x))] if rest else []
        )
        audit[str(tag)] = [
            {"root": root, "path": path, "margin": str(m)} for m, b, root, path in pair
        ]
    return {
        "grade": "DIAGNOSTIC_ONLY",
        "mode": mode,
        "states": sorted(status),
        "jobs": len(finished),
        "partial": run["state"] != "finished" or bool(status & BAD),
        "tile_overlays": label_summary,
        "axis_domain": "D minus union of closed projected holes (conservative at shared faces)",
        "holes": {i: [list(map(str, b)) for b in sorted(v)] for i, v in holes.items()},
        "both_axes": "intersection of the two axis domains; conditional on accepted endpoint atlas",
        "root_count": None,
        "full_domain": mode == "production"
        and not any(holes.values())
        and not (status & BAD)
        and run["state"] == "finished",
        "draw": audit,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=MODES)
    ap.add_argument("result", type=Path)
    ap.add_argument("report", type=Path)
    args = ap.parse_args()
    report = verify(args.mode, args.result, args.report)
    with args.report.open("x") as f:
        json.dump(report, f, sort_keys=True, indent=2)
        f.write("\n")
    print("structural replay complete; full_domain =", report["full_domain"])
