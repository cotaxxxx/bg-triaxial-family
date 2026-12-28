"""Tests of check_fixed.py.   python3 -B tests_fixed.py BUNDLE_DIR OUT NAME...      NAME: edges tree damage real

edges and tree: every test of the checker exactly on its boundary and one step beyond.  damage: the 11 broken tickets of the frozen
test suite, given to the corrected checker.  real: the registered run with the critical record lowered by one step."""

import sys

sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
import copy, hashlib, json, os, random, shutil, subprocess, tempfile, zlib
from pathlib import Path
from flint import arb, fmpq, ctx
import check, compare, gate, poly, primary, tests
import check_fixed as C
from config import F, LINE, ORDER, PI2, QUAD, RADIUS, SIZE, UNIT, need

BUNDLE, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
FIXED = Path(C.__file__).resolve()


def refused(label, f):
    try:
        f()
    except ValueError as e:
        return print("   refused :", label, "|", e, flush=True)
    raise AssertionError("accepted: " + label)


def accepted(label, f):
    f()
    print("   accepted:", label, flush=True)


def edges():
    ctx.prec = 256
    rnd, half = random.Random(1), F(-1, 2)
    hits = 0
    for n in range(20000):  # what both routes can write for a lower end just above -1/2, and for tiny positive A, B
        x = half + F(rnd.getrandbits(40) + 1, 2 ** rnd.randrange(43, 79))
        a = F(rnd.getrandbits(60) + 1, 2 ** rnd.randrange(60, 200))
        ball = lambda v: arb(fmpq(v.numerator, v.denominator))
        for low in (lambda v: primary.short(ball(v), False), lambda v: compare.compact(ball(v), -1)):
            d = low(x)
            need(half <= primary.value(d) <= x, "rounding")
            need(C.scaled(d) >= -(1 << (C.SHIFT - 1)), "corrected test")
            hits += C.scaled(d) == -(1 << (C.SHIFT - 1))
            need(0 < low(a)[0] and primary.value(low(a)) <= a, "positive stays positive")
    print("   40,000 lower ends above -1/2: none recorded below it, %d recorded as exactly -1/2 (the frozen test refuses these)" % hits)

    p = ("node", 16, 7, 10)
    r = C.ticket(OUT, json.loads((OUT / "identity.json").read_text())["bundle"], "comp", 7, 10)[16]
    at = next(i for i, c in enumerate(r["cells"]) if c[0] == "17")
    refused("frozen checker, registered record", lambda: check.point(r, p, 9))
    accepted("corrected checker, registered record", lambda: C.point(r, p, 9))

    def changed(edit):
        s = copy.deepcopy(r)
        edit(s, s["cells"][at])
        return lambda: C.point(s, p, 9)

    def cert(k, v):
        return changed(lambda s, c: c[3][0].__setitem__(k, v))

    refused("Re g one step lower, -65537/2^17", cert(2, [-65537, -17]))
    refused("Re g = -1/2 - 2^-300", cert(2, [-(2**299) - 1, -300]))
    accepted("Re g one step higher", cert(2, [-65535, -17]))
    accepted("A = 2^-300", cert(0, [1, -300]))
    refused("A = 0", cert(0, [0, 0]))
    refused("B = -2^-300", cert(1, [-1, -300]))

    for m in ORDER:  # least_order against the two inequalities as the routes write them
        edge = (QUAD * 4**m / (4 * PI2) * (1 << C.SHIFT)).__floor__()
        for t in (edge, edge + 1):
            total = F(t, 1 << C.SHIFT)
            one = next((k for k in ORDER if 4 * PI2 * total <= QUAD * 4**k), None)
            two = next((k for k in ORDER if 4 * PI2 * total / 4**k <= QUAD), None)
            need(C.least_order(t) == one == two and (one == m) == (t == edge), "order edge")
    print("   order: same choice as both routes at the largest admissible M and one step (2^-400) above, all six orders")

    def err(value):
        def edit(s, c):
            d = value(s) - s["err"]
            s["err"], s["lo"], s["hi"] = s["err"] + d, s["lo"] - d, s["hi"] + d

        return changed(edit)

    accepted("err = 2^-16", err(lambda s: 2**48))
    refused("err = 2^-16 + 2^-64", err(lambda s: 2**48 + 1))
    rest = sum(4 * C.PISQ * F(sum(C.scaled(v) for v in c[2]), (81 * 4 ** c[1]) << (len(c[0]) - 2 + C.SHIFT)) for c in r["cells"] if len(c) > 2)
    least = -((-rest * UNIT).__floor__())
    accepted("err = least integer above the remainder", err(lambda s: least))
    refused("err one unit less", err(lambda s: least - 1))
    accepted("distance from the centre = 2^-14", changed(lambda s, c: s.update(mid=s["hi"] - 2**50)))
    refused("distance from the centre = 2^-14 + 2^-64", changed(lambda s, c: s.update(mid=s["hi"] - 2**50 - 1)))


def tree():
    def table(f):
        co = [0] * (SIZE[0] * SIZE[1] * SIZE[2])
        for (i, j, k), v in f.items():
            co[(i * SIZE[1] + j) * SIZE[2] + k] = v
        return dict(size=list(SIZE), coef=co, loss=0)

    line = int(LINE * UNIT)

    def both(f, cap):
        t = table(f)
        rows = poly.tree(poly.Poly(t), cap=cap)
        ctx.prec = 256
        return rows, lambda: C.leaves(C.Table(t), rows, cap)

    rows, go = both({(0, 0, 0): line - 1}, 9)
    need([r[3] for r in rows] == ["PASS"], "one unit below the line")
    accepted("constant one unit (2^-64) below -1/128: PASS", go)
    rows, go = both({(0, 0, 0): line}, 9)
    need("PASS" not in [r[3] for r in rows], "on the line")
    accepted("constant exactly -1/128: no leaf passes", go)
    rows[0][3] = "PASS"
    refused("the same, called PASS", lambda: C.leaves(C.Table(table({(0, 0, 0): line})), rows[:1], 9))
    # One leaf c in [-1, 0] of const + 0.1 T_5(c): maximum inside.  The run's range is sharp, the checker's re-expansion is not.
    a, box = UNIT // 10, ((F(-1), F(0)), (F(-1), F(1)), (F(-1), F(1)))
    for margin in (1e-1, 3e-2, 1e-2, 1e-3, 1e-6):
        t = table({(0, 0, 0): line - a - int(margin * UNIT), (5, 0, 0): a})
        need(poly.Poly(t).range(box)[1] < line, "the run passes this leaf")
        ctx.prec = 256
        ok = C.signed(C.Table(t), box, lambda lo, hi: hi < C.ball(LINE) * UNIT, 1)
        print("   sharp leaf %.0e below the line: run PASS, checker %s" % (margin, "PASS" if ok else "stops, although the leaf is right"))


def damage():
    """The frozen functions, with check.py replaced by the corrected checker."""
    real = subprocess.run

    def run(args, cwd=None, **kw):
        if "check.py" in args:
            i = args.index("check.py")
            args = args[:i] + [str(FIXED), str(cwd)] + args[i + 1 :]
        return real(args, cwd=cwd, **kw)

    subprocess.run = run
    try:
        tests.damage_test()
    finally:
        subprocess.run = real


def real_run():
    enc = lambda x: json.dumps(x, sort_keys=True, separators=(",", ":")).encode()
    with tempfile.TemporaryDirectory() as d:
        root = Path(d) / "run"
        shutil.copytree(OUT, root, copy_function=os.link)
        p, name = root / "tickets" / "comp_7_10.bin", "comp_7_10.bin"
        head, body = p.read_bytes().split(b"\n", 1)
        head, data = json.loads(head), json.loads(zlib.decompress(body))
        next(c for c in data[16]["cells"] if c[0] == "17")[3][0][2] = [-65537, -17]
        body = enc(data)
        head[2] = hashlib.sha256(body).hexdigest()
        new = {p: enc(head) + b"\n" + zlib.compress(body)}
        inv = json.loads((root / "inventory.json").read_bytes())
        inv[name] = hashlib.sha256(new[p]).hexdigest()
        new[root / "inventory.json"] = enc(inv)
        seal = json.loads((root / "FINISHED").read_bytes())
        seal["inventory.json"] = hashlib.sha256(new[root / "inventory.json"]).hexdigest()
        new[root / "FINISHED"] = enc(seal)
        for f, v in new.items():  # replace the links, never the originals
            f.unlink()
            f.write_bytes(v)
        r = subprocess.run([sys.executable, "-B", str(FIXED), str(BUNDLE), "--full", str(root)], capture_output=True, text=True)
        need(r.returncode == 1 and "certificate 17" in r.stderr, "accepted")
        print("   refused : registered run with Re g = -65537/2^17 and all hashes renewed |", r.stderr.strip().splitlines()[-1])


if __name__ == "__main__":
    for name in sys.argv[3:]:
        print(name, flush=True)
        dict(edges=edges, tree=tree, damage=damage, real=real_run)[name]()
        print(name, "PASS", flush=True)
