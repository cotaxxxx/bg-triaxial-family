import tempfile, subprocess, sys, ast, inspect
from audit import *


def lower_bound_regression():
    import angular, other, axis

    A, Z = angular.A, angular.Z
    v = (Z(A(0, 1), A(2) / 5), Z(0), Z(0))
    # Deliberate R1 negative control, never used for certification.
    old_re = sum(abs(x.real).lower() * abs(x.real).lower() for x in v)
    im = sum(abs(x.imag).upper() * abs(x.imag).upper() for x in v)
    assert 4 * im < old_re
    assert not angular.good(v)

    def production_lower(module, entry):
        # lower has no closure variables. Extract the actual definition
        # inside major from the frozen file, not a duplicated test formula.
        outer = ast.parse(inspect.getsource(entry)).body[0]
        (major,) = [n for n in outer.body
                    if isinstance(n, ast.FunctionDef) and n.name == "major"]
        (lower,) = [n for n in ast.walk(major)
                    if isinstance(n, ast.FunctionDef) and n.name == "lower"]
        ns = dict(vars(module))
        exec(compile(ast.Module(body=[lower], type_ignores=[]),
                     module.__file__, "exec"), ns)
        return ns["lower"]

    w = (Z(A(1, 2)), Z(0), Z(0))
    for module, entry in ((other, other.calc), (axis, axis.axis)):
        f = production_lower(module, entry)
        assert f(w) == A(0), module.__name__
        assert f((Z(A(2)), Z(0), Z(0))) == A(2), module.__name__
    print("R2 zero-crossing lower bounds: angular, other, axis PASS")


def run(out, *rest, rc=0):
    x = subprocess.run(
        [sys.executable, "-B", "run.py", "--mock", "--out", str(out), *rest]
    )
    assert x.returncode == rc


def deep_function(s, t, r, b):
    x = 2 * s.log() / a(S[-1]).log() - 1
    y = 2 * t.log() / A(6).log() - 1
    z = (2 * b).cos()
    return A(1) / 128 + A(52) / 1000 + (1 - x) * (1 - y) + (1 - x) + (1 - y) + (1 - z)


def polynomial():
    d = tables(True)[0]
    rows = {}
    for k in keys(d):
        j, i, f, h, l = k
        _, ne, _, nz, _ = d["rows"][i]
        v = (
            1
            + theta(3, i).cos()
            * theta(3, f).cos()
            * (2 * theta(ne, h)).cos()
            * theta(nz, l).cos()
            / 4
        )
        rows[k] = receipt(
            k, dict(lo=float(v.lower()), hi=float(v.upper()), panels=1, ns=0)
        )
    c = coeff(d, rows)
    certify(d, rows, c)
    for ix, v in zip(np.ndindex(*c[0]), c[1]):
        expected = {(0, 0, 0, 0): D, (1, 1, 2, 1): D // 4}.get(ix, 0)
        assert abs(expected - v) < D // 10**12
    for check in (True, False):
        p = Poly(0, c, check)
        B = [(F(2), F(5, 2)), (F(3), F(4)), (F(1, 8), F(3, 16)), (F(1, 4), F(1, 2))]
        l, h = p(B, 1)
        assert h - l < F(1, 10)
        for s, t, r, w in itertools.product(*B):
            x = 2 * a(s).log() / a(S[-1]).log() - 1
            y = 2 * a(t).log() / A(6).log() - 1
            u = a(r).atanh() / a(F(1, 4)).atanh()
            val = 1 + x * y * (2 * u * u - 1) * a((1 - w * w) / (1 + w * w)) / 4
            assert a(l) < val < a(h)
        P = {j: lambda B, i, j=j: point(F(j)) for j in (2, 3, 4)}
        assert cap(P, radius(B, EDGE, F(1)), 1, check) == (F(2), F(97, 24))
    print("known tensor, restrictions and signed cap PASS")


def tamper(db):
    for fault in ["missing", "swap", "narrow", "box", "coefficient"]:
        db.execute("savepoint corrupt")
        (i, x), (j, y) = db.execute(
            "select id,data from ledger where stage=1 order by id desc limit 2"
        ).fetchall()
        if fault == "missing":
            db.execute("delete from ledger where id=?", (i,))
        elif fault == "swap":
            db.execute(
                "update ledger set data=?,seal=? where id=?", (y, sha(json.loads(y)), i)
            )
        elif fault == "narrow":
            d = json.loads(x)
            d["lo"] += 1
            db.execute(
                "update ledger set data=?,seal=? where id=?", (dump(d), sha(d), i)
            )
        else:
            name = "tree1" if fault == "box" else "C3"
            d = obj(db, name)
            if fault == "box":
                d.pop()
            else:
                d[1][0] += 4
            db.execute(
                "update artifact set data=?,seal=? where id=?", (dump(d), sha(d), name)
            )
        try:
            audit(db, True, tables(True), True)
        except (AssertionError, StopIteration, KeyError):
            print("rejected", fault)
        else:
            raise AssertionError(fault)
        db.execute("rollback to corrupt")
        db.execute("release corrupt")


def limits():
    # Only the very first parent is indecisive, at every depth.
    def constant(B, i):
        if i == 1 and all(pair[1] <= grid[1] for pair, grid in zip(B, (S, T, R, W))):
            return point(F(0))
        return point(F(1))

    P = dict.fromkeys(range(5), constant)
    rows = list(tree(P, False, lambda: None))
    assert len(rows) == 65535 + 1919
    assert rows[65534][0] == rows[0][0] != rows[65535][0]
    assert all(row[-1] == "COVERED" for row in rows[65535:])
    assert max(len(row[1]) for row in rows) == 28
    un = audit_tree(P, False, rows, lambda: None)
    assert len(un) == 32768
    pending = next(n for n, row in enumerate(rows) if row[2] is None)
    assert all(row[2:] == [None, None, "UNRESOLVED"] for row in rows[pending:65535])
    print(
        "65535 boxes accepted, unresolved",
        len(un),
        "pending",
        65535 - pending,
        "next parents covered",
        1919,
    )

    def reject(name, bad):
        try:
            audit_tree(P, False, bad, lambda: None)
        except (AssertionError, StopIteration):
            print("rejected", name)
        else:
            raise AssertionError(name)

    def extra_split(index):
        key, path = rows[index][:2]
        return (
            rows[:index]
            + [[key, path, "0", "0", "SPLIT"]]
            + [[key, path + d, None, None, "UNRESOLVED"] for d in "01"]
            + rows[index + 1 :]
        )

    reject("65537 boxes", extra_split(65534))
    reject("truncated first parent", rows[:65534])
    reject("depth 29", extra_split(28))
    reject(
        "premature unresolved",
        [[rows[0][0], "", None, None, "UNRESOLVED"]] + rows[65535:],
    )


def deep(out):
    run(out, "--deep")
    db = sqlite3.connect(out / "run.db")
    assert obj(db, "finished")["status"] == "COVERED"
    rows = obj(db, "tree0")
    depth = max(len(row[1]) for row in rows if row[-1] == "COVERED")
    assert 12 < depth <= 28 and len({tuple(row[0]) for row in rows}) == 1920
    replay(out / "run.db")
    print("deep run PASS, maximum closed depth", depth, "boxes", len(rows))


if __name__ == "__main__":
    assert __debug__
    lower_bound_regression()
    polynomial()
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "a"
        q = Path(td) / "b"
        run(p, "--interrupt", rc=130)
        db = sqlite3.connect(p / "run.db")
        before = dict(db.execute("select id,seal from ledger"))
        assert 20 <= len(before) < 108
        run(p, "--resume", "termination")
        assert before.items() <= dict(db.execute("select id,seal from ledger")).items()
        print("resume retained", len(before))
        replay(p / "run.db")
        run(q, "--workers", "1")
        second = sqlite3.connect(q / "run.db")
        for k in ["C0", "C1", "C2", "C3", "C4", "tree0", "tree1"]:
            assert obj(db, k) == obj(second, k)
        print("1 vs 12 workers PASS")
        tamper(db)
        deep(Path(td) / "deep")
    limits()
