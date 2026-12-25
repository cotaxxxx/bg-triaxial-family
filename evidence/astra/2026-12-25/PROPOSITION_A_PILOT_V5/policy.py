"""Pure scheduling and exact postprocessing. No clocks or numerical kernel."""

from fractions import Fraction as F

CAP = {6: 1, 10: 2, 14: 3, 16: 4}


def cap(q, b):
    return 1 if b[5] == 1 else CAP[q]


def phases(z, q, b):
    if q == 6 or b[5] == 1:
        return ["direct"]
    if z == 0 and q == 10:
        return ["E"] + (["C1"] if b[4] > 0 else [])
    return ["C1"]


def refine(old, raw, b, method):
    a = {k: tuple(map(F, v)) for k, v in old.items()}

    def get(k):
        return tuple(map(F, raw[k]))

    def meet(k, v):
        x, y = a.get(k, v)
        a[k] = max(x, v[0]), min(y, v[1])
        if a[k][0] > a[k][1]:
            raise ArithmeticError(k)

    def mul(p, q):
        v = [x * y for x in p for y in q]
        return min(v), max(v)

    for k in ("H", "e2", "Hu"):
        if k in raw:
            meet(k, get(k))
    lo, hi = b[4:]
    if method == "E":
        for k in ("H", "e2"):
            meet(k, get("E_star"))
    if hi == 1 and "e2" in raw:
        l, h = mul((0, 1 - lo), a["e2"])
        x, y = get("T")
        meet("H", mul((x - h, y - l), (1, 1 / lo)))
    if lo and "e2" in a and (method == "E" or hi == 1):
        x, y = a["e2"]
        l, h = a["H"]
        meet("Hu", mul((x - h, y - l), (1 / (2 * hi**2), 1 / (2 * lo**2))))
    return {k: list(map(str, v)) for k, v in a.items()}


def gate(q, b, prev, now, raw):
    tests = {}
    send = False
    ratio = None
    for k, pair in now.items():
        l, h = map(F, pair)
        w = h - l
        d = min(-l, h) if k == "H" else h
        old = None
        if k in prev:
            x, y = map(F, prev[k])
            old = y - x
        near = w > 0 and 4 * d <= w
        gain = old is not None and 4 * w <= 3 * old
        tests[k] = [str(w), str(d), str(old), near, gain]
        send |= near and (q == 6 or gain)
    if b[5] == 1:
        if q == 6:
            m = [raw["_integrals"][k] for k in ("box_g", "box_e2")]
            if all(r["panels"] > 0 for r in m):
                ratio = max(F(r["fallback_panels"], r["panels"]) for r in m)
            send = send and ratio is not None and ratio < F(1, 2)
        else:
            send = False
    elif q == 6:
        send = True
    elif b[4] == 0 or q == 16:
        send = False
    return dict(tests=tests, fallback=str(ratio), advance=send)
