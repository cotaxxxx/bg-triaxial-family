import tempfile, subprocess, sys
from audit import *


def run(out, *rest, rc=0):
    x = subprocess.run(
        [sys.executable, "-B", "run.py", "--mock", "--out", str(out), *rest]
    )
    assert x.returncode == rc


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


if __name__ == "__main__":
    assert __debug__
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
