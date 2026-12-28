"""How close does every recorded number of the registered run come to the tests of the checker?  Nothing is integrated here.
python3 -B survey.py BUNDLE_DIR OUT      (OUT: the unpacked run)"""

import sys

sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from flint import ctx
import check_fixed as C
from config import F, LINE, MAX_LEAVES, OFF, ORDER, PI2, QUAD, RADIUS, SIZE, UNIT

OUT = Path(sys.argv[2])
BUNDLE = json.loads((OUT / "identity.json").read_text())["bundle"]
ONE = 1 << C.SHIFT


def cells_of(key):
    """Extremes over one ticket; every entry is (value, where)."""
    small, large, n = {}, {}, dict(points=0, leaves=0, certificates=0, at_half=[], within_4_steps=0, prec256=0, k_is_1=0)

    def low(name, v, where):
        if name not in small or v < small[name][0]:
            small[name] = (v, where)

    def high(name, v, where):
        if name not in large or v > large[name][0]:
            large[name] = (v, where)

    for r in C.ticket(OUT, BUNDLE, *key):
        p = [key[0]] + r["point"]
        leaves = [c for c in r["cells"] if len(c) > 2]
        n["points"] += 1
        n["leaves"] += len(leaves)
        n["prec256"] += r["prec"] != 128
        high("leaves of a point / 65535", len(leaves) / MAX_LEAVES, p)
        high("err / 2^-16", float(r["err"] / (QUAD * UNIT)), p)
        high("distance from the centre / 2^-14", float(max(r["hi"] - r["mid"], r["mid"] - r["lo"]) / (RADIUS * UNIT)), p)
        exact = F(0)
        area = F(1, (8 if key[0] in ("main", "offm") else 9) ** 2)
        for name, m, M, cert, a, w in leaves:
            at = p + [name]
            t = sum(C.scaled(v) for v in M)
            exact += 4 * C.PISQ * area * F(t, 4**m << (C.SHIFT + len(name) - 2))
            high("4 PI2 (M+M) 4^-m / 2^-16 at the chosen order", float(4 * PI2 * F(t, ONE) / 4**m / QUAD), at)
            if m > ORDER[0]:
                low("the same at the next lower order", float(4 * PI2 * F(t, ONE) / 4 ** (m - 4) / QUAD), at)
            low("M", min(C.scaled(v) for v in M) / ONE, at)
            low("exponent of M", min(v[1] for v in M), at)
            high("M", max(C.scaled(v) for v in M) / ONE, at)
            low("width of a cell value (units 2^-64)", w, at)
            for d, (A, B, g) in enumerate(cert):
                n["certificates"] += 1
                low("A", C.scaled(A) / ONE, at + [d])
                low("B", C.scaled(B) / ONE, at + [d])
                low("exponent of A, B, g", min(A[1], B[1], g[1]), at + [d])
                v = C.scaled(g)
                n["within_4_steps"] += v < -(ONE >> 1) + 5 * (ONE >> 17)
                n["k_is_1"] += v >= 0
                if v <= -(ONE >> 1):
                    n["at_half"].append([at + [d], g, v == -(ONE >> 1)])
                else:
                    low("Re g without the equal ones", v / ONE, at + [d])
        low("err minus the checker's remainder (units 2^-64)", float(r["err"] - exact * UNIT), p)
    return small, large, n


def meeting(key):
    """Smallest overlap of the two routes, relative to the shorter interval."""
    x, y = C.ticket(OUT, BUNDLE, *key), C.ticket(OUT, BUNDLE, dict(main="comp", offm="offc")[key[0]], *key[1:])
    return min(((min(a["hi"], b["hi"]) - max(a["lo"], b["lo"])) / min(a["hi"] - a["lo"], b["hi"] - b["lo"]), a["point"]) for a, b in zip(x, y))


def polynomial():
    ctx.prec = C.BITS
    t = C.ticket(OUT, BUNDLE, "coef")
    table = C.Table(t)
    a, b, c = SIZE
    mids = [0] * (a * b * c)
    for j in range(b):
        for k in range(c):
            for r in C.ticket(OUT, BUNDLE, "main", j, k):
                mids[(r["point"][1] * b + j) * c + k] = r["mid"]
    gap = sum(abs(u - v).upper() for u, v in zip(C.transform(mids), table.coef))
    print("coefficients: loss", t["loss"], " loss - gap", (t["loss"] - gap).str(5), " radius of gap", gap.rad().str(3))
    tree = C.ticket(OUT, BUNDLE, "tree")
    boxes = {"": ((F(-1), F(1)),) * 3}
    for name, lo, hi, state in tree["tree"]:
        box = boxes[name]
        l, h = table.bounds(box)
        print("tree %-3r %-5s recorded upper end %.6f, checker's own %.6f, line %.6f" % (name, state, hi / UNIT, float(h.upper()) / UNIT, LINE))
        if state == "SPLIT":
            boxes[name + "0"], boxes[name + "1"] = C.half(box, len(name) % 3)
    worst = []
    for n, (p, row) in enumerate(zip(OFF, tree["off"])):
        x = C.ball(p[3]), -1 - 2 * C.ball(p[1]).log() / C.ball(F(16, 5)).log(), -1 + 2 * C.ball(p[2]).log() / C.arb(6).log()
        v, e = table.value(x), C.ball(C.EPS) * UNIT + table.loss
        for route in ("offm", "offc"):
            r = C.ticket(OUT, BUNDLE, route, n)[0]
            worst.append((float(min((v + e).lower() - r["lo"], r["hi"] - (v - e).upper())) / UNIT, p, float(abs(v - r["mid"])) / UNIT))
    print("outside points: smallest overlap with the interval widened by eps = %.6f: %.6f at %s;" % (C.EPS, *min(worst)[:2]), "largest |polynomial - centre| %.2e" % max(w[2] for w in worst))


if __name__ == "__main__":
    keys = [(r, j, k) for r in ("main", "comp") for j in range(SIZE[1]) for k in range(SIZE[2])]
    keys += [(r, n) for r in ("offm", "offc") for n in range(len(OFF))]
    small, large, count = {}, {}, {}
    with ProcessPoolExecutor(4) as pool:
        for s, l, n in pool.map(cells_of, keys, chunksize=4):
            for k, v in s.items():
                small[k] = min(small.get(k, v), v, key=lambda x: x[0])
            for k, v in l.items():
                large[k] = max(large.get(k, v), v, key=lambda x: x[0])
            for k, v in n.items():
                count[k] = count[k] + v if k in count else v
        print("counts", count)
        for title, d in (("smallest", small), ("largest", large)):
            for k, (v, at) in sorted(d.items()):
                print("%s %s: %s at %s" % (title, k, "%.9g" % v if isinstance(v, float) else v, at))
        print("smallest overlap of the two routes / shorter interval: %.3f at %s" % min(pool.map(meeting, [k for k in keys if k[0] in ("main", "offm")], chunksize=4)))
    polynomial()
