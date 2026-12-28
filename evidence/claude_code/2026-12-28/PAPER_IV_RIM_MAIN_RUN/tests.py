"""Development tests.  python3 -B tests.py NAME...   (math bounds gate tree toy damage states budget coarse; all of them without a name)

No integral at a node of the production table or at one of its 12 outside points is computed here.  Approvals are written only
into disposable repositories, whose gate.py carries other identities."""

import sys

sys.dont_write_bytecode = True
import hashlib, json, math, random, shutil, subprocess, tempfile, time, zlib
from pathlib import Path
from types import SimpleNamespace
from flint import arb, acb, ctx, fmpq
import config, entry, gate, primary, compare, poly
from config import F, UNIT
from gate import need, sha

# (group, y, z, c): neither production nodes (their y, z, c are irrational) nor any of config.OFF
POINTS = [("mid", "3/4", 2, "1/3"), ("mid", "1/3", 5, "-99/100"), ("mid", "1", 2, "1/2"), ("axis", "3/4", 2, 1), ("axis", "1/3", 5, -1), ("axis", "1", 2, 1)]
need(not {p[1:] for p in POINTS} & {p[1:] for p in config.OFF}, "forbidden point")


def rejected(label, f, kind=ValueError):
    try:
        f()
    except kind as e:
        print("  rejected:", label, "|", str(e).splitlines()[0][:70] if str(e) else kind.__name__, flush=True)
        return
    raise AssertionError("accepted: " + label)


def math_test():
    print("entry", entry.run())
    for p in POINTS:
        t = time.process_time()
        a = primary.point(p)
        u = time.process_time()
        b = compare.point(p)
        v = time.process_time()
        need(max(a["lo"], b["lo"]) <= min(a["hi"], b["hi"]), "routes")
        n = [sum(len(c) > 2 for c in r["cells"]) for r in (a, b)]
        print("  %s K = %.9f / %.9f  half-widths %.1e %.1e  cells %d %d  CPU %.2f %.2f s" % (p, a["mid"] / UNIT, b["mid"] / UNIT, (a["hi"] - a["lo"]) / 2 / UNIT, (b["hi"] - b["lo"]) / 2 / UNIT, *n, u - t, v - u), flush=True)
        import check

        ctx.prec = 256
        check.point(a, p, 8), check.point(b, p, 9)
    keep = config.MAX_LEAVES
    primary.MAX_LEAVES = config.MAX_LEAVES = 90
    rejected("leaf limit, main", lambda: primary.point(POINTS[1]) and primary.point(("mid", "1/3", 5, "1/5")), config.Undecided)
    rejected("leaf limit, comparison", lambda: compare.point(POINTS[1]), config.Undecided)
    primary.MAX_LEAVES = config.MAX_LEAVES = keep


def bounds_test():
    """|weighted integrand| <= M and Re g above its bound at random points of the certified complex boxes.
    Third expression of the integrand, f = acos(g)^2 for complex g and central differences: in beta of F = M (G - f) + P G inside,
    along the directions of (7) on the axes."""
    rnd = random.Random(5)
    q = lambda x: arb(fmpq(*F(x).as_integer_ratio()))
    e = arb(2) ** -40

    def F_of(A, B, M, sn):
        g = sn / (A.sqrt() * B.sqrt())
        w = g.acos()
        G = 2 * g * w / (1 - g * g).sqrt()
        return M * (G - w * w) + sn * sn / A * G, g

    for p in [POINTS[0], POINTS[1], ("mid", "4/5", 4, "-1/7"), POINTS[3], POINTS[4]]:
        ctx.prec = 200
        c, y, z = q(p[3]), q(p[1]), q(p[2])
        beta, d = c.acos() / 2, 1 / y**2 - 1

        def integrand(psi, phi):
            sn, cs, s2, c2 = psi.sin(), psi.cos(), (2 * psi).sin(), (2 * psi).cos()
            u, v = (c2, s2 * phi.cos(), s2 * phi.sin()), (-sn, cs * phi.cos(), cs * phi.sin())

            def abm(b):
                co, si = b.cos(), b.sin()
                X, Y = u[0] * co - u[1] * si, u[0] * si + u[1] * co
                A = (v[0] * co - v[1] * si) ** 2 + (y * (v[0] * si + v[1] * co)) ** 2 + (z * v[2]) ** 2
                return A, X**2 + (Y / y) ** 2 + (u[2] / z) ** 2, co * X + si * Y / y**2

            if p[0] == "mid":
                (a, _), (b, _) = F_of(*abm(beta + e), sn), F_of(*abm(beta - e), sn)
                val = (a - b) / (2 * e) / d / (2 * beta).sin()
            else:
                T = abm(beta)
                Dc = y**2 * (v[0] ** 2 - v[1] ** 2) / 2, (u[1] ** 2 - u[0] ** 2) / 2, -u[0] / 2
                Dw = -(y**2) * v[0] * v[1], u[0] * u[1], u[1] / 2
                at = lambda D, k: F_of(*[t + k * e * x for t, x in zip(T, D)], sn)[0]
                val = -(at(Dc, 1) - at(Dc, -1)) / e + 2 * c * d * (at(Dw, 1) - 2 * at(Dw, 0) + at(Dw, -1)) / e**2
            return val * s2 / arb.pi(), F_of(*abm(beta), sn)[1]

        worst = [0, 0]
        for route in (0, 1):
            cells = [c for c in (primary, compare)[route].point(p)["cells"] if len(c) > 2]
            for c_ in rnd.sample(cells, 40):
                n = 8 + route
                k = int(c_[0][:2])
                box = [F(k // n, n), F(k // n + 1, n), F(k % n, n), F(k % n + 1, n)]
                for bit in c_[0][2:]:
                    i = 0 if box[1] - box[0] >= box[3] - box[2] else 2
                    box[i + 1 - int(bit)] = (box[i] + box[i + 1]) / 2
                need(route or tuple(box) == primary.cell_of(c_[0]), "cell")
                ctx.prec = 200
                for direction in (0, 1):
                    M, low = [x[0] * 2.0 ** x[1] for x in (c_[2][direction], c_[3][direction][2])]
                    for _ in range(6):
                        t, r = rnd.uniform(0, 2 * math.pi), acb(rnd.uniform(-1, 1))
                        w = acb(1.25 * math.cos(t), 0.75 * math.sin(t))  # on the rho = 2 ellipse
                        a, b = (r, w) if direction else (w, r)
                        psi = (q((box[0] + box[1]) / 2) + q((box[1] - box[0]) / 2) * a) * arb.pi() / 2
                        phi = (q((box[2] + box[3]) / 2) + q((box[3] - box[2]) / 2) * b) * arb.pi()
                        val, g = integrand(psi, phi)
                        need(val.is_finite() and abs(val).rad() < 1e-6, "sample")
                        size = float(abs(val).mid())
                        need(size <= M and float(g.real.mid()) >= low, "certificate")
                        worst[route] = max(worst[route], size / M)
        need(min(worst) > 0.05, "empty test")
        print("  ", p, "largest |integrand| / M: main %.3f, comparison %.3f" % tuple(worst), flush=True)


def tree_test():
    """Limits and other states of the tree, on polynomials of low degree."""
    import check

    def table(f):
        co = [0] * (config.SIZE[0] * config.SIZE[1] * config.SIZE[2])
        for (i, j, k), v in f.items():
            co[(i * config.SIZE[1] + j) * config.SIZE[2] + k] = int(v * UNIT)
        return dict(size=list(config.SIZE), coef=co, loss=7)

    for name, f, cap in (
        ("negative", {(0, 0, 0): -0.3, (1, 0, 0): 0.1, (0, 2, 1): 0.15}, 999),
        ("touches zero", {(0, 0, 0): -0.1, (1, 0, 0): 0.1}, 301),
        ("crosses zero", {(0, 0, 0): 0.1, (0, 1, 0): 0.3, (2, 0, 1): 0.05}, 301),
    ):
        t = table(f)
        rows = poly.tree(poly.Poly(t), cap=cap)
        ctx.prec = 256
        count = check.leaves(check.Table(t), rows, cap)
        print("  ", name, len(rows), count, flush=True)
        bad = [list(r) for r in rows]
        for r in bad:
            if r[3] in ("OPEN", "ABOVE"):
                r[2], r[3] = -UNIT, "PASS"
        if bad != rows:
            rejected("open or positive leaf called PASS", lambda: check.leaves(check.Table(t), bad, cap))
        rejected("missing leaf", lambda: check.leaves(check.Table(t), rows[:-1], cap))
        rejected("another polynomial", lambda: check.leaves(check.Table(table({**f, (0, 0, 0): 0.2})), rows, cap))


def gate_test():
    a, b = "a" * 40, "b" * 64
    good = "\n".join(gate.lines(a, b))
    gate.approved(good, a, b)
    for r in good.splitlines():
        rejected("line " + r.split()[0], lambda: gate.approved(good.replace(r, "x"), a, b))
    rejected("line twice", lambda: gate.approved(good + "\n" + gate.TITLE, a, b))
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "a").write_text("1")
        (root / "FROZEN.sha256").write_text(gate.manifest(root))
        pin = sha(root / "FROZEN.sha256")
        gate.freeze(pin, root)
        (root / "a").write_text("2")
        rejected("changed file", lambda: gate.freeze(pin, root))
        (root / "a").write_text("1")
        (root / "b").write_text("1")
        rejected("extra file", lambda: gate.freeze(pin, root))
    r = subprocess.run([sys.executable, "-B", str(gate.HOME / "run.py"), "--bundle", a, "--approval", a, "--ruling", "x", "--frozen", b, "--out", "/nonexistent/x"], capture_output=True, text=True)
    need(r.returncode == 1 and "Judge switch" in r.stderr, "switch")
    print("  rejected: no Judge switch", flush=True)


# ------------------------------------------------------------------ whole runs in disposable repositories
def fixture(root, profile, workers=(4,), extra="", limit=gate.LIMIT):
    repo = root / "repo"
    repo.mkdir()
    git = lambda *a: subprocess.check_output(["git", "-C", str(repo), *a], text=True).strip()
    git("init", "-q")
    git("config", "user.name", "fixture")
    git("config", "user.email", "fixture@example.invalid")

    def commit():
        git("add", ".")
        git("commit", "-qm", "synthetic only")
        return git("rev-parse", "HEAD")

    (repo / "design").write_text("synthetic")
    base = commit()
    home = repo / gate.PREFIX
    shutil.copytree(gate.HOME, home, ignore=shutil.ignore_patterns("__pycache__", "FROZEN.sha256"))
    import flint, platform

    text = (home / "gate.py").read_text().replace(gate.SCOPE, base).replace(gate.DESIGN, base)
    text = text.replace(gate.DESIGN_PATH, "design").replace(gate.DESIGN_SHA, sha(repo / "design"))
    text += "\nPROFILE, VERSIONS, DISK, MEM, LIMIT = %r, %r, 10**8, 10**8, %d\n" % (profile, (platform.python_version(), flint.__version__), limit)
    (home / "gate.py").write_text(text)
    (home / "config.py").write_text((home / "config.py").read_text() + extra)
    (home / "FROZEN.sha256").write_text(gate.manifest(home))
    pin = sha(home / "FROZEN.sha256")
    bundle = commit()
    git("checkout", "-qb", "rulings", base)
    flags = {}
    for w in workers:
        ruling = "evidence/chat/2026-12-28/JUDGE_FIXTURE_%d.md" % w
        (repo / ruling).parent.mkdir(parents=True, exist_ok=True)
        (repo / ruling).write_text("\n".join(gate.lines(bundle, pin)).replace(gate.DESIGN_SHA, sha(repo / "design")).replace("CPU_SECONDS %d" % gate.LIMIT, "CPU_SECONDS %d" % limit) + "\n")
        approval = commit()
        flags[w] = [sys.executable, "-B", "run.py", "--judge-execution", "--bundle", bundle, "--approval", approval, "--ruling", ruling, "--frozen", pin, "--workers", str(w), "--out", str(root / ("out%d" % w))]
    git("update-ref", gate.CHAT, "HEAD")
    git("checkout", "-q", bundle)
    return home, flags


def call(home, args, code=0, quiet=True):
    r = subprocess.run(args, cwd=home, capture_output=True, text=True)
    need(r.returncode == code, "exit %d instead of %d\n%s" % (r.returncode, code, r.stderr[-1500:]))
    return r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""


def verify(home, flag, path, code=0):
    return call(home, [sys.executable, "-B", "check.py", flag, str(path)], code)


def interrupt(home, args, out, name):
    p = subprocess.Popen(args, cwd=home, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    while p.poll() is None and not list((out / "tickets").glob(name + "*.sha")):
        time.sleep(0.002)
    p.terminate()
    need(p.wait() == 130, "interruption in " + name)
    return {x: x.stat().st_mtime_ns for x in (out / "tickets").glob("*.sha")}


def toy_test():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        home, flags = fixture(root, "toy", (1, 4))
        twin = root / "twin"
        shutil.copytree(root / "repo", twin)
        serial = subprocess.Popen(flags[1], cwd=twin / gate.PREFIX, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, saved = root / "out4", {}
        for n, name in enumerate(("main", "comp", "offm")):
            old = saved
            saved = interrupt(home, flags[4] + (["--resume", "termination"] if n else []), out, name)
            need(old.items() <= saved.items(), "a finished ticket was computed again")
            print("   interrupted in", name, len(saved), "tickets kept", flush=True)
        print("  ", call(home, flags[4] + ["--resume", "power"]))
        need(serial.wait() == 0, "serial run")
        for q in list((out / "tickets").iterdir()) + [out / "summary.json", out / "inventory.json", out / "entry.json"]:
            need(q.read_bytes() == (root / "out1" / q.relative_to(out)).read_bytes(), "bytes " + q.name)
        print("   1 worker = 4 workers with 3 interruptions, byte for byte", flush=True)
        r = subprocess.run(flags[4] + ["--resume", "power"], cwd=home, capture_output=True, text=True)
        need(r.returncode == 1 and "terminal state" in r.stderr, "resume after the end")
        r = subprocess.run(flags[4][:-1] + [str(root / "again")], cwd=home, capture_output=True, text=True)
        need(r.returncode == 1 and "File exists" in r.stderr, "second run")
        print("   rejected: resume after the end, second run")
        print("  ", verify(home, "--full", out))
        call(home, [sys.executable, "-B", "register.py", str(out), str(root / "zip")])
        out.rename(root / "hidden")
        print("  ", verify(home, "--zip", root / "zip"))
        print("  ", call(home, [sys.executable, "-B", "replay.py", str(root / "zip"), "97"]))


SMALL = "\nSIZE = (8, 5, 6)\n"


def damage_test():
    """Wrong contents with all outer hashes recomputed: only the arithmetic can notice."""
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        home, flags = fixture(root, "toy", extra=SMALL)
        call(home, flags[4])
        print("  ", verify(home, "--full", root / "out4"), flush=True)
        damage(home, root / "out4")


def damage(home, out):
    enc = lambda x: json.dumps(x, sort_keys=True, separators=(",", ":")).encode()
    digest = lambda b: hashlib.sha256(b).hexdigest()

    def cells(r):
        return r[4]["cells"]

    def edit(name, change):
        p = out / "tickets" / name
        files = [p, out / "inventory.json", out / "FINISHED"]
        old = [f.read_bytes() for f in files]
        head, body = old[0].split(b"\n", 1)
        head, data = json.loads(head), json.loads(zlib.decompress(body))
        change(data, head)
        body = enc(data)
        head[2] = digest(body)
        p.write_bytes(enc(head) + b"\n" + zlib.compress(body))
        for f, key in ((files[1], name), (files[2], "inventory.json")):
            table = json.loads(f.read_bytes())
            table[key] = sha(p if key == name else files[1])
            f.write_bytes(enc(table))
        r = subprocess.run([sys.executable, "-B", "check.py", "--full", str(out)], cwd=home, capture_output=True, text=True)
        need(r.returncode == 1 and "ValueError" in r.stderr, "accepted damage in " + name)
        print("   rejected:", change.__doc__, "|", r.stderr.strip().splitlines()[-1][:70], flush=True)
        for f, v in zip(files, old):
            f.write_bytes(v)

    def lost(d, h):
        "missing cell"
        cells(d).pop(7)

    def twice(d, h):
        "cell twice"
        cells(d).insert(7, cells(d)[7])

    def small(d, h):
        "remainder too small"
        d[4]["err"] -= 200
        d[4]["lo"] += 200
        d[4]["hi"] -= 200

    def moved(d, h):
        "sum changed"
        d[4]["lo"] += 1

    def order(d, h):
        "order not allowed by M"
        cells(d)[7][2][0] = [1, 9]

    def shift(d, h):
        "main value shifted"
        for c in cells(d):
            c[4] += UNIT // 10**5
        for k in ("lo", "hi", "mid"):
            d[4][k] += 64 * (UNIT // 10**5)

    def foreign(d, h):
        "ticket of another bundle"
        h[0] = "f" * 40

    def swap(d, h):
        "two points exchanged"
        d[4], d[5] = d[5], d[4]

    def coefficient(d, h):
        "one coefficient changed"
        d["coef"][100] += 10**5

    def prune(d, h):
        "tree without its last leaf"
        d["tree"].pop()

    def outside(d, h):
        "outside point renamed"
        d["off"][0][0][1] = "1/3"

    for f in (lost, twice, small, moved, order, shift, foreign, swap):
        edit("main_3_5.bin", f)
    edit("coef.bin", coefficient)
    edit("tree.bin", prune)
    edit("tree.bin", outside)


def states_test():
    """UNDECIDED, ABOVE and a broken run are three different endings."""
    for profile, code in (("open", 2), ("above", 2), ("mismatch", 1)):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            home, flags = fixture(root, profile, extra=SMALL)
            r = subprocess.run(flags[4], cwd=home, capture_output=True, text=True)
            need(r.returncode == code, "exit %d: %s" % (r.returncode, r.stderr[-800:]))
            if code == 2:
                s = json.loads((root / "out4" / "summary.json").read_text())
                need(s["status"] == {"open": "UNDECIDED", "above": "ABOVE"}[profile], "status")
                print("  ", profile, "->", s["status"], "open", s["open"], "|", verify(home, "--full", root / "out4", 2), flush=True)
            else:
                need((root / "out4" / "STOP").exists() and "routes disagree" in (root / "out4" / "STOP").read_text(), "STOP")
                print("   mismatch -> STOP |", r.stderr.strip().splitlines()[-1], flush=True)


def budget_test():
    """The CPU limit ends the run as EXHAUSTED, without FINISHED, and cannot be resumed."""
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        home, flags = fixture(root, "coarse", extra=COARSE, limit=300 + 95 * 4 + 25)
        r = subprocess.run(flags[4], cwd=home, capture_output=True, text=True)
        out = root / "out4"
        need(r.returncode == 1 and (out / "EXHAUSTED").exists() and not (out / "FINISHED").exists(), "budget")
        print("  ", r.stderr.strip().splitlines()[-1], "| charge", (out / "charge").read_text())
        r = subprocess.run(flags[4] + ["--resume", "power"], cwd=home, capture_output=True, text=True)
        need(r.returncode == 1 and "terminal state" in r.stderr, "resume")
        print("   rejected: resume after EXHAUSTED", flush=True)


COARSE = """
SIZE = (8, 5, 6)  # none of these roots is a root of the production table
OFF = tuple(("axis", y, z, c) for y in ("1/3", "1") for z in (2, 5) for c in (-1, 1)) + (
    ("mid", "1/3", 5, 0), ("mid", "3/5", 3, 0), ("mid", "1", 2, 0), ("mid", "1", 5, 0))
"""


def coarse_test():
    """Real kernels through the whole machinery on a small table without production nodes."""
    x = lambda n: [F(2 * i + 1, 2 * n) for i in range(n)]
    need(not set(x(8)) & set(x(32)) and not set(x(5)) & set(x(14)) and not set(x(6)) & set(x(19)), "production node")
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        home, flags = fixture(root, "coarse", extra=COARSE)
        t = time.time()
        print("  ", call(home, flags[4]))
        ev = [json.loads(r) for r in (root / "out4" / "metrics.jsonl").read_text().splitlines()]
        for name, n in (("main", 240), ("comp", 240), ("off", 24)):
            c = [e["cpu_ns"] / 1e9 for e in ev if e.get("ticket", [""])[0].startswith(name)]
            print("   %s: %.2f CPU s per point, longest ticket %.1f s" % (name, sum(c) / n, max(c)))
        print("   charge", (root / "out4" / "charge").read_text(), "wall %.0f s" % (time.time() - t), "largest RSS %d MB" % (max(e.get("rss_kib", 0) for e in ev) // 1024))
        size = sum(p.stat().st_size for p in (root / "out4" / "tickets").glob("*.bin"))
        print("   tickets %.2f MB, i.e. %.0f MB for 8,512 points" % (size / 1e6, size / 1e6 * 8512 / 240))
        t = time.time()
        print("  ", verify(home, "--full", root / "out4"), "%.0f s" % (time.time() - t), flush=True)


TESTS = dict(math=math_test, bounds=bounds_test, gate=gate_test, tree=tree_test, toy=toy_test, damage=damage_test, states=states_test, budget=budget_test, coarse=coarse_test)
if __name__ == "__main__":
    for name in sys.argv[1:] or TESTS:
        print(name, flush=True)
        TESTS[name]()
        print(name, "PASS", flush=True)
