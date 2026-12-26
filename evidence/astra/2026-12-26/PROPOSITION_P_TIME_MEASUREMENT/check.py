import os, sys

if not __debug__:
    raise RuntimeError("assertions required")
for key in (
    "OPENBLAS_NUM_THREADS",
    "OMP_NUM_THREADS",
    "MKL_NUM_THREADS",
    "BLIS_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
):
    os.environ[key] = "1"
from measure import *


def cost(cells, groups):
    terms = []
    for i, c in enumerate(cells):
        for j, n in enumerate(c["N"]):
            ns = max(
                d["ns"]
                for g in groups[i]
                for (k, t), d in g.items()
                if k == j and t not in ("old", "cut")
            )
            terms.append([i, j, n, ns])
    total = 115 * sum(n * t for _, _, n, t in terms) + 100 * round(base["cpu"] * 1e9)
    return dict(
        terms=terms,
        hours=total / 360000000000000,
        decision=(
            "NEXT"
            if total <= 72 * 360000000000000
            else "JUDGE" if total <= 96 * 360000000000000 else "STOP"
        ),
    )


def replay(cells, rows):
    groups = [[{} for _ in range(3)] for _ in cells]
    prev = 0
    for (rep, i, j, t, r, b), d in zip(schedule(cells), rows, strict=True):
        assert (rep, i) == (d["rep"], d["i"]) and prev + d["ns"] <= d[
            "clock"
        ] < 14400 * 10**9
        prev = d["clock"]
        validate(d, cells[i], j, t, r, b)
        groups[i][rep][j, t] = d
    for gs in groups:
        for g in gs:
            pairs(g)
    return cost(cells, groups)


def dev(cells):
    rows = list(map(json.loads, open("dev.jsonl")))
    sec = rows.pop()["seconds"]
    c = dict(cells[4], shape=["12/5", "24/5"])
    g = {}
    for d, (j, t, r, b) in zip(rows, positions(c), strict=True):
        validate(d, c, j, t, r, b)
        g[j, t] = d
    pairs(g)
    print(
        "dev",
        len(g),
        "max half",
        max(d["width"] for d in rows),
        "seconds",
        sec,
        "x27",
        27 * sec,
        "x81",
        81 * sec,
        "reference hours",
        cost(cells, [[g]] * 9)["hours"],
    )


def authorization(text, bundle, pin):
    for line in [
        "APPROVE PROPOSITION_P_TIME_MEASUREMENT ONCE",
        "BUNDLE " + bundle,
        "FROZEN " + pin,
    ]:
        assert line in text.splitlines()


if __name__ == "__main__":
    cells = verify()
    if len(sys.argv) == 1:
        dev(cells)
    else:
        root = Path(sys.argv[1])
        meta = json.loads((root / "meta.json").read_text())
        pin = hashlib.sha256(Path("FROZEN.sha256").read_bytes()).hexdigest()
        assert meta["frozen"] == pin
        authorization((root / "approval.md").read_text(), meta["bundle"], pin)
        rows = list(map(json.loads, (root / "rows.jsonl").read_text().splitlines()))
        out = replay(cells, rows)
        rec = json.loads((root / "result.json").read_text())
        assert (
            not (root / "STOP.json").exists()
            and rec["cost"] == out
            and rows[-1]["clock"] <= rec["clock"] < 14400 * 10**9
        )
        print(out["hours"], out["decision"])
