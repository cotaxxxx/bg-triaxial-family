import sqlite3
from tree import *


def table_ids(first):
    return (3, 4) if first else (0, 1, 2)


def collection(db, first, ds, mock):
    expected = {k for j in table_ids(first) for k in keys(ds[j])}
    nodes = {}
    extra = {}
    for name, raw, seal in db.execute(
        "select id,data,seal from ledger where stage=?", (int(first),)
    ):
        d = json.loads(raw)
        k = tuple(d["key"])
        assert sha(d) == seal and name == dump(k)
        readrow(k, d)
        if k[0] < 0:
            extra[k] = d
        else:
            expected.remove(k)
            nodes[k] = d
    assert not expected
    return nodes, extra


def obj(db, name):
    raw, seal = db.execute(
        "select data,seal from artifact where id=?", (name,)
    ).fetchone()
    x = json.loads(raw)
    assert seal == sha(x)
    return x


def commitment(db, first, extra):
    h = hashlib.sha256()
    for k, seal in db.execute(
        "select id,seal from ledger where stage=? order by id", (int(first),)
    ):
        if k.startswith("[-1,") == extra:
            h.update((k + seal).encode())
    return h.hexdigest()


def audit(db, first, ds, mock, tick=lambda: None):
    for extra in [False, True]:
        assert obj(db, "seal" + str(int(first)) + str(int(extra))) == commitment(
            db, first, extra
        )
    nodes, extra = collection(db, first, ds, mock)
    P = {}
    for j in ([3, 4] if first else range(5)):
        tick()
        c = obj(db, "C" + str(j))
        if first or j < 3:
            certify(ds[j], nodes, c)
        P[j] = Poly(j, c, True)
    un = audit_tree(P, first, obj(db, "tree" + str(int(first))), tick)
    n = len(list(probes(first, mock)))
    assert len(extra) == n
    probe_check(P, [extra[-1, int(first), i] for i in range(n)], first, mock, True)
    return un


def replay(path):
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    assert db.execute("pragma integrity_check").fetchone() == ("ok",)
    info = obj(db, "info")
    assert info["run_id"] == "PROPOSITION_P_MAIN_RUN_R2"
    mock = info["mock"]
    assert not db.execute(
        "select 1 from artifact where id in ('failed','return')"
    ).fetchone()
    final = obj(db, "finished")
    assert 0 <= final["cpu_ns"] <= 540000 * 10**9
    ds = tables(mock)
    assert obj(db, "degrees") == ds
    if not mock:
        assert (
            info["frozen"]
            == hashlib.sha256(Path("FROZEN.sha256").read_bytes()).hexdigest()
        )
        assert info["versions"] == ["3.11.16", "2.3.5", "0.9.0"]
        for line in [
            "APPROVE PROPOSITION_P_MAIN_RUN_R2 ONCE",
            "BUNDLE " + info["bundle"],
            "FROZEN " + info["frozen"],
        ]:
            assert line in info["ruling"].splitlines()
    assert db.execute(
        "select count(*) from ledger where stage is null or stage not in (0,1)"
    ).fetchone() == (0,)
    for first in (True, False):
        un = audit(db, first, ds, mock)
        assert obj(db, "done" + str(int(first))) == un
        if first:
            assert not un
        else:
            assert final["status"] == ("UNRESOLVED" if un else "COVERED")
        print(
            "synthetic" if mock else "production", first, "unresolved leaves", len(un)
        )


if __name__ == "__main__":
    import sys

    if not __debug__:
        raise RuntimeError
    replay(Path(sys.argv[1]))
