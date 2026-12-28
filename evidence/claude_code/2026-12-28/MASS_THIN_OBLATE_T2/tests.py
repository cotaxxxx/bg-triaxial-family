"""python3 -B tests.py [part]     the four parts run side by side.  Only the shapes 1/200, 1/100 and 1/3 are evaluated.

Part 1  the honest records pass.
Part 2  damage done inside the programs: the damaged program really runs, and the checker must refuse.
Part 3  damage done to finished records.
Part 4  the lock and the approval.
"""
from contextlib import contextmanager
from copy import deepcopy
from fractions import Fraction as Fr
from pathlib import Path
import os, subprocess, sys, tempfile
from flint import arb, ctx, fmpq
import config as C
import check, gate, primary, second

if len(sys.argv) == 1:
    jobs = [subprocess.Popen([sys.executable, "-B", __file__, k], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for k in "1234"]
    texts = [j.communicate()[0] for j in jobs]
    print("".join(texts) + ("ALL OK" if not any(j.returncode for j in jobs) else "FAILED"))
    sys.exit(any(j.returncode for j in jobs))
PART = sys.argv[1]
L, R = C.TEST_LEFT, C.TEST_RIGHT
failed = []


def show(ok, name, info=""):
    print(("ok    " if ok else "FAIL  ") + name + ("   -> " + str(info) if info != "" else ""))
    if not ok:
        failed.append(name)


@contextmanager
def patch(mod, name, new):
    old = getattr(mod, name)
    setattr(mod, name, new)
    try:
        yield
    finally:
        setattr(mod, name, old)


def make_A(tab, left=L, right=R):
    return [primary.enclose(left, tab), primary.enclose(right, tab)]


def cert(tab, A, B):
    return {"nodes": tab[0], "weights": tab[1], "A": A, "B": B}


def refused(name, c, want=None, state="INVALID", left=L, right=R):
    """the state must be the expected one, for the expected reason"""
    s, n = check.judge(c, left, right)
    show(s == state and (want is None or any(want in x for x in n)), name, s + ": " + n[-1])


TAB = primary.table()
A0, B0 = make_A(TAB), [second.enclose(L), second.enclose(R)]
GOOD = cert(TAB, A0, B0)

# ---------------------------------------------------------------- 1
if PART == "1":
    print("1  honest records")
    state, notes = check.judge(GOOD, L, R)
    show(state == "PASS", "shapes 1/200 (left) and 1/100 (right)", state)
    for n in notes:
        print("        " + n)
    for a, b, l in zip(A0, B0, (L, R)):
        (x, y), (u, v) = check.pair(a["total"]), check.pair(b["total"])
        core = (x + y) / 2 - (u + v) / 2
        show(abs(core) < Fr(1, 2**150), "centres of A and B at %s" % l, "difference %.1e" % float(core))
    a, b = primary.enclose(Fr(1, 3), TAB), second.enclose(Fr(1, 3))
    (x, y), (u, v) = check.pair(a["total"]), check.pair(b["total"])
    show(max(x, u) <= min(y, v), "A and B overlap at 1/3")
    ctx.prec = 192
    for w in (Fr(49, 100), Fr(1, 10**6)):
        q = arb(fmpq(w.numerator, w.denominator))
        wide = arb(0).union(q)
        show(primary.atan_ratio(wide).contains(q.atan() / q) and primary.atan_ratio(wide).contains(arb(1)), "series branch contains arctan(w)/w on [0,%s]" % w)
    ctx.prec = 53
    show(all(primary.ellipse_bound(l) == check.ellipse(l) <= 128 for l in (L, R)), "remainder bound M at the test shapes",
         ", ".join("%.2f" % float(check.ellipse(l)) for l in (L, R)))
    show(all(0 < 1 / l - l < 128 and check.ellipse(l) <= 128 for l in (C.LEFT, C.RIGHT)),
         "hypotheses of the remainder at the production shapes (no integral evaluated)", "%.2f" % float(check.ellipse(C.LEFT)))

# ---------------------------------------------------------------- 2
if PART == "2":
    print("2  damaged programs")
    f0 = primary.integrand


    def flipped(v, H, al, be):
        return -f0(v, H, al, be)


    def delta_sign(v, H, al, be):
        return f0(v, H, al, -be)


    def same_weight(v, H, al, be):        # the two points of a pair weighted equally: mean of x^2 is 1/2, not t
        T = (1 - v * v) / 2
        w = H * T
        return T * T * w.atan() / w / (1 + w * w) * (al + be / 2)


    for name, f in (("sign of the integrand reversed", flipped), ("sign of delta reversed", delta_sign),
                    ("pair averaged with equal weights", same_weight)):
        with patch(primary, "integrand", f):
            refused(name + " in A", cert(TAB, make_A(TAB), B0), "disjoint")
    with patch(primary, "integrand", flipped):
        neg = make_A(TAB)
    negB = deepcopy(B0)
    for r in negB:
        r["boxes"] = [[k, j, -y, -x, t] for k, j, x, y, t in r["boxes"]]
        (m0, e0), (m1, e1) = r["total"]
        r["total"] = [[-m1, e1], [-m0, e0]]
    refused("sign reversed in both paths alike", cert(TAB, neg, negB), "opposite", "REFUTED")
    refused("endpoints exchanged in the records", cert(TAB, A0[::-1], B0[::-1]), "shape")
    refused("endpoints exchanged in the request", cert(TAB, make_A(TAB, R, L), B0[::-1]), "order", left=R, right=L)

    with patch(C, "TRUNC", Fr(0)):
        refused("remainder left out of the sum in A", cert(TAB, make_A(TAB), B0), "not sum plus remainder")
    with patch(C, "TRUNC", Fr(1, 2**90)):
        refused("remainder too small in A", cert(TAB, make_A(TAB), B0), "not sum plus remainder")
    with patch(second, "tail_bound", lambda *a, t=second.tail_bound: None if t(*a) is None else Fr(0)):
        refused("remainder left out in B", cert(TAB, A0, [second.enclose(L), second.enclose(R)]), "B: remainder")
    with patch(C, "TAYLOR", 8):
        short = [second.enclose(L), second.enclose(R)]
    refused("series cut at 8 terms in B", cert(TAB, A0, short), "B: ")

    t = deepcopy(TAB)
    t[0][10], t[0][11] = t[0][11], t[0][10]
    refused("two nodes exchanged", cert(t, make_A(t), B0), "nodes")
    t = deepcopy(TAB)
    t[1][10], t[1][11] = t[1][11], t[1][10]
    refused("two weights exchanged", cert(t, make_A(t), B0), "weights")
    refused("  the same, with the honest table written down", cert(TAB, make_A(t), B0), "disjoint")
    t = deepcopy(TAB)
    t[0][20], t[1][20] = deepcopy(t[0][21]), deepcopy(t[1][21])
    refused("one node used twice, one missing", cert(t, make_A(t), B0), "nodes")
    refused("  the same, with the honest table written down", cert(TAB, make_A(t), B0), "disjoint")
    t = deepcopy(TAB)
    t[0][5] = [[m + 2 ** (C.BRACKET_BITS - 60), e] for m, e in t[0][5]]
    refused("one node moved by 2^-60", cert(t, make_A(t), B0), "no sign change")
    with patch(C, "NODES", 47):
        t = primary.table()
        A47 = make_A(t)
    refused("47 nodes instead of 48", cert(t, A47, B0), "table size")
    refused("  the same, with the honest table written down", cert(TAB, A47, B0), "A: panels")

# ---------------------------------------------------------------- 3
if PART == "3":
    print("3  damaged records")


    def damaged(name, want, f):
        c = deepcopy(GOOD)
        f(c)
        refused(name, c, want)


    damaged("one panel deleted", "panels", lambda c: c["A"][0]["panels"].pop())
    damaged("one panel replaced by its neighbour", "not sum", lambda c: c["A"][0]["panels"].__setitem__(100, c["A"][0]["panels"][101]))
    damaged("recorded remainder set to zero", "2^-86", lambda c: c["A"][1].__setitem__("trunc", [0, 0]))
    damaged("total shifted", "not sum", lambda c: c["A"][1]["total"][0].__setitem__(0, c["A"][1]["total"][0][0] + 1))
    damaged("one box of B deleted", "coverage", lambda c: c["B"][0]["boxes"].pop(20))
    damaged("tail of one box of B set to zero", "B: remainder", lambda c: c["B"][0]["boxes"][20].__setitem__(4, 0))
    damaged("path B missing", "missing B", lambda c: c.pop("B"))
    damaged("path A recorded twice instead of B", "malformed", lambda c: c.__setitem__("B", [dict(r, path="B") for r in c["A"]]))
    for r_, name in ((Fr(1, 2**60), "wide but honest interval is UNDECIDED, not PASS"),):
        c = deepcopy(GOOD)
        for r in c["A"]:                    # one panel widened, total recomputed honestly
            lo, hi = check.pair(r["panels"][0])
            r["panels"][0] = [primary._out(lo - r_), primary._out(hi + r_)]
            lo, hi = check.pair(r["total"])
            r["total"] = [primary._out(lo - r_), primary._out(hi + r_)]
        refused(name, c, "line missed", "UNDECIDED")
    with patch(C, "SIGN_LINE", Fr(1)):
        refused("sign line missed is UNDECIDED, not PASS", GOOD, "sign line", "UNDECIDED")

# ---------------------------------------------------------------- 4
if PART == "4":
    print("4  lock and approval")
    for mod in (primary, second):
        for lam in (C.LEFT, C.RIGHT):
            try:
                mod.enclose(lam)
                show(False, "production shape locked in " + mod.__name__)
            except PermissionError as e:
                show(True, "production shape locked in " + mod.__name__, e)
    b, z = "a" * 40, "b" * 64
    text = "# ruling\n\n" + "\n".join(gate.lines(b, z)) + "\n"


    def refuses(name, f, *args):
        try:
            f(*args)
            show(False, name)
        except (ValueError, FileExistsError) as e:
            show(True, name, type(e).__name__ + " " + str(e).split(":")[0])


    gate.approved(text, b, z)
    show(True, "complete approval text accepted")
    for i, line in enumerate(gate.lines(b, z)):
        refuses("approval without line %d" % (i + 1), gate.approved, text.replace(line + "\n", ""), b, z)
    refuses("approval with a line twice", gate.approved, text + gate.TITLE + "\n", b, z)
    refuses("approval of another bundle", gate.approved, text, "c" * 40, z)
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "x.py").write_text("1\n")
        (d / "FROZEN.sha256").write_text(gate.manifest(d))
        pin = gate.sha((d / "FROZEN.sha256").read_bytes())
        gate.freeze(pin, d)
        show(True, "frozen folder accepted")
        (d / "x.py").write_text("2\n")
        refuses("changed file in the frozen folder", gate.freeze, pin, d)
        (d / "x.py").write_text("1\n")
        (d / "y").write_text("")
        refuses("extra file in the frozen folder", gate.freeze, pin, d)
        gate.once(d / "mark", "x")
        refuses("second use of the once-only marker", gate.once, d / "mark", "x")
        for extra in ([], ["--bundle", b, "--approval", b, "--ruling", "x.md", "--frozen", z]):
            r = subprocess.run([sys.executable, "-B", str(gate.HOME / "run.py"), "--judge-execution", "--out", str(d / "no")] + extra,
                               capture_output=True, text=True, cwd=gate.HOME)
            show(r.returncode == 1 and not (d / "no").exists(), "run.py refuses %s approval" % ("a false" if extra else "a missing"),
                 r.stderr.strip().splitlines()[-1])
        r = subprocess.run([sys.executable, "-B", str(gate.HOME / "run.py"), "--test", "--out", str(d / "t")], capture_output=True, text=True, cwd=gate.HOME)
        c = subprocess.run([sys.executable, "-B", str(gate.HOME / "check.py"), str(d / "t")], capture_output=True, text=True, cwd=gate.HOME)
        show(r.returncode == 0 and c.returncode == 0 and "CHECK PASS" in c.stdout, "run.py --test, then check.py on its folder")
        print("        files: " + " ".join("%s(%d)" % (f.name, f.stat().st_size) for f in sorted((d / "t").iterdir()) if f.name != "RUN.json") + " RUN.json")
        f = d / "t" / "A_left.json"
        f.write_text(f.read_text().replace("1", "2", 1))
        c = subprocess.run([sys.executable, "-B", str(gate.HOME / "check.py"), str(d / "t")], capture_output=True, text=True, cwd=gate.HOME)
        show(c.returncode == 1 and "file hash" in c.stdout, "check.py refuses a changed output file")

if failed:
    print("FAILED %d: %s" % (len(failed), "; ".join(failed)))
sys.exit(bool(failed))
