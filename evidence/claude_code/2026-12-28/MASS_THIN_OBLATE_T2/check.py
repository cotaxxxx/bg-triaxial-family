"""Checker.  Standard library and exact rationals only; imports neither path.

    python3 -B check.py OUT          re-examines a finished folder

It does not trust a stored verdict.  It answers
  INVALID    a record breaks a rule (table, remainder, sums, coverage, the two paths disagree)
  PASS       left upper end < -2^-70, right lower end > 2^-70
  REFUTED    a certified sign is opposite to the one required
  UNDECIDED  valid records, but a line is missed.  Not evidence against the interval.
"""
from fractions import Fraction as Fr
from pathlib import Path
import hashlib, json, sys
import config as C


class Invalid(Exception):
    pass


def need(ok, msg):
    if not ok:
        raise Invalid(msg)


def num(d):
    need(isinstance(d, list) and len(d) == 2 and all(type(i) is int for i in d) and abs(d[1]) < 5000, "number format")
    return Fr(d[0]) * Fr(2) ** d[1]


def pair(p):
    need(isinstance(p, list) and len(p) == 2, "interval format")
    a, b = num(p[0]), num(p[1])
    need(a <= b, "interval order")
    return a, b


def legendre48():
    """P_48 from the closed sum, not from the recurrence used in path A"""
    from math import comb
    n = C.NODES
    c = [0] * (n + 1)
    for k in range(n // 2 + 1):
        c[n - 2 * k] = (-1) ** k * comb(n, k) * comb(2 * n - 2 * k, n)
    return [Fr(x, 2**n) for x in c]


def horner(c, x):
    v = Fr(0)
    for a in reversed(c):
        v = v * x + a
    return v


def check_table(nodes, weights):
    n = C.NODES
    need(len(nodes) == n and len(weights) == n, "table size")
    P = legendre48()
    need(sum(P) == 1, "normalisation")
    dP = [k * a for k, a in enumerate(P)][1:]
    d2 = Fr((n - 1) * n * (n + 1) * (n + 2), 8)          # max |P''| on [-1,1], attained at 1
    U = [pair(x) for x in nodes]
    W = [pair(x) for x in weights]
    prev = Fr(-1)
    for (a, b), (wl, wh) in zip(U, W):
        need(prev < a and b < 1, "nodes: brackets not disjoint and increasing")
        prev = b
        need(horner(P, a) * horner(P, b) < 0, "nodes: no sign change")
        mid, h = (a + b) / 2, (b - a) / 2
        d = abs(horner(dP, mid))
        lo, hi = d - d2 * h, d + d2 * h
        need(lo > 0, "nodes: derivative")
        smax = max(a * a, b * b)
        smin = min(a * a, b * b) if a * b > 0 else Fr(0)
        need(wl <= 2 / ((1 - smin) * hi * hi) and 2 / ((1 - smax) * lo * lo) <= wh, "weights: do not belong to the nodes")
        need(wh - wl < Fr(1, 2**150), "weights: width")
    for k in (0, 1, 2, 47, 94, 95):                       # exactness of the rule, end to end
        lo = hi = Fr(0)
        for (a, b), (wl, wh) in zip(U, W):
            v = [x * y for x in (wl, wh) for y in (a**k, b**k)] + ([Fr(0)] if a < 0 < b else [])
            lo, hi = lo + min(v), hi + max(v)
        want = Fr(2, k + 1) if k % 2 == 0 else Fr(0)
        need(lo <= want <= hi and hi - lo < Fr(1, 2**140), "table: moment %d" % k)


def ellipse(lam):
    """|integrand of (9)| on the ellipses, exact; design section 6, item 2"""
    H, d = (1 - lam * lam) / lam, 1 - lam * lam
    x, y = Fr(1025, 1024), Fr(3, 1024)
    s = H * x * y
    need(s < 1, "remainder: strip")
    T = (1 + x * x + y * y) / 2
    return T**2 / (1 - s * s) ** 2 * (abs(4 * lam * lam - 1) + 5 * d * T)


def check_A(rec, lam):
    need(rec["path"] == "A" and rec["lambda"] == [lam.numerator, lam.denominator], "A: shape")
    need(len(rec["panels"]) == C.PANELS and rec["evaluations"] == C.PANELS * C.NODES, "A: panels")
    M = ellipse(lam)
    need(M <= C.ELLIPSE_BOUND, "remainder: M")
    trunc = num(rec["trunc"])
    need(trunc == 8 * C.ELLIPSE_BOUND * Fr(1, 4**C.NODES), "remainder: not the 2^-86 of the design")
    P = [pair(p) for p in rec["panels"]]
    lo, hi = pair(rec["total"])
    need(lo == sum(a for a, _ in P) - trunc and hi == sum(b for _, b in P) + trunc, "A: total is not sum plus remainder")
    need((hi - lo) / 2 >= trunc, "remainder: missing from the total")
    return lo, hi


def check_B(rec, lam):
    need(rec["path"] == "B" and rec["lambda"] == [lam.numerator, lam.denominator], "B: shape")
    bits = rec["bits"]
    need(bits == C.FIX_BITS, "B: bits")
    at, lo, hi = Fr(0), 0, 0
    h2, d = ((1 - lam * lam) / lam) ** 2, 1 - lam * lam
    for row in rec["boxes"]:
        need(len(row) == 5 and all(type(i) is int for i in row), "B: row")
        k, j, a, b, t = row
        need(0 <= j <= C.DEPTH and Fr(k, 2**j) == at, "B: coverage")
        w = Fr(1, 2**j)
        l, r = at - w * 3 / 2, at + w * 5 / 2                 # real trace of the disc |s| <= 4
        top = max(l * l, r * r)
        low = (min(l * l, r * r) if l * r > 0 else Fr(0)) - 4 * w * w
        z = h2 * min(low - low * low, top - top * top)
        need(z >= Fr(-1, 2), "B: disc")
        c = min(Fr(1), 1 + z)
        M = r**2 * (1 + r**2) * (abs(4 * lam * lam - 1) + 5 * d * r**2) / c**2
        need(Fr(t, 2**bits) >= w * M * Fr(4, 3) / 4**C.TAYLOR, "B: remainder")
        need(b - a >= 2 * t, "B: remainder missing from the box")
        at, lo, hi = at + w, lo + a, hi + b
    need(at == 1, "B: coverage")
    x, y = pair(rec["total"])
    need((x, y) == (Fr(lo, 2**bits), Fr(hi, 2**bits)), "B: total")
    need((y - x) / 2 <= C.SECOND_HALF_WIDTH, "B: width")
    return x, y


def judge(cert, left, right):
    """-> (state, notes)"""
    try:
        need(0 < left < right < 1, "shapes: order")
        for key in ("nodes", "weights", "A", "B"):
            need(key in cert, "missing " + key)
        need(len(cert["A"]) == 2 and len(cert["B"]) == 2, "two endpoints expected")
        check_table(cert["nodes"], cert["weights"])
        A = [check_A(r, l) for r, l in zip(cert["A"], (left, right))]
        B = [check_B(r, l) for r, l in zip(cert["B"], (left, right))]
        for (a, b), (c, d), side in zip(A, B, ("left", "right")):
            need(max(a, c) <= min(b, d), "the two paths are disjoint at the %s end" % side)
    except Invalid as e:
        return "INVALID", [str(e)]
    except (KeyError, TypeError, ValueError, IndexError, ZeroDivisionError) as e:
        return "INVALID", ["malformed record: " + repr(e)]
    line = C.SIGN_LINE
    (a0, a1), (b0, b1) = A
    notes = ["%s end: P in [%.12e, %.12e], half-width 2^%.1f, B half-width 2^%.1f" % (s, x, y, _log2((y - x) / 2), _log2((v - u) / 2))
             for s, (x, y), (u, v) in zip(("left", "right"), A, B)]
    if a0 > 0 or b1 < 0:
        return "REFUTED", notes + ["a certified sign is opposite to the one required"]
    if any((y - x) / 2 > C.HALF_WIDTH for x, y in A):
        return "UNDECIDED", notes + ["half-width line missed"]
    if a1 < -line and b0 > line:
        return "PASS", notes
    return "UNDECIDED", notes + ["sign line missed"]


def _log2(x):
    from math import log2
    return log2(x.numerator) - log2(x.denominator) if x else float("-inf")


def load(out):
    out = Path(out)
    cert = json.loads((out / "table.json").read_text())
    cert["A"] = [json.loads((out / ("A_%s.json" % s)).read_text()) for s in ("left", "right")]
    cert["B"] = [json.loads((out / ("B_%s.json" % s)).read_text()) for s in ("left", "right")]
    return cert


def main(out):
    out = Path(out)
    for row in (out / "SHA256SUMS").read_text().splitlines():
        h, name = row.split("  ")
        if hashlib.sha256((out / name).read_bytes()).hexdigest() != h:
            print("INVALID\nfile hash " + name)
            return 1
    run = json.loads((out / "RUN.json").read_text())
    shapes = {"production": (C.LEFT, C.RIGHT), "test": (C.TEST_LEFT, C.TEST_RIGHT)}
    state, notes = judge(load(out), *shapes[run["mode"]])
    if state != run["state"]:
        state, notes = "INVALID", ["stored state differs: " + run["state"]]
    print("\n".join(notes + ["mode " + run["mode"], "CHECK " + state]))
    return {"PASS": 0, "UNDECIDED": 2, "REFUTED": 3}.get(state, 1)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
