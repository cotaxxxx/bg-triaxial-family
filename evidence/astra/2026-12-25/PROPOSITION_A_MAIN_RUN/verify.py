"""Verify sealed ledgers without an integration call or a kernel build."""

from main_run import freeze, unstarted, write_reports, collect
from routes import *
import tempfile


def verify(out):
    def load(name):
        return json.loads((out / name).read_text())

    m = out / "SHA256SUMS"
    require(
        m.read_text()
        == "".join(
            digest(p) + "  " + str(p.relative_to(out)) + "\n"
            for p in sorted(out.rglob("*"))
            if p.is_file() and p != m
        ),
        "run hashes",
    )
    start = load("start.json")
    freeze(start["frozen"])
    require(
        start["scope"] == SCOPE
        and start["workers"] == 1
        and not start["resume"]
        and start["grade"] == "DIAGNOSTIC_ONLY"
        and start["execution"] not in (start["bundle"], SCOPE, V4, V6)
        and start["limits"] == [list(COST), list(LIMITS)],
        "approval or budgets",
    )
    ident = load("identity.json")
    require(
        ident["build"]
        == {
            str(p.relative_to(out)): digest(p)
            for p in (out / "build").rglob("*")
            if p.is_file()
        }
        and ident["start"] == digest(out / "start.json")
        and ident["entry"] == digest(out / "entry.json")
        and ident["plan"] == digest(HOME / "jobs.json"),
        "environment",
    )
    entry = load("entry.json")
    require(
        entry["seams"] == geometry_gate()
        and entry["centre"]["ok"]
        and entry["centre"]["ellipses"] == 64
        and set(map(int, entry["centre"]["lambda_upper"]))
        == {n for x in plan.ALL for n in plan.dims(x)}
        and all(1 <= F(v) <= F(7, 2) for v in entry["centre"]["lambda_upper"].values()),
        "entrance check",
    )
    rep = load("reproduction/summary.json")
    require(
        digest(out / "reproduction/summary.json") == entry["outer"]
        and rep["exact_match"]
        and len(rep["records"]) == 8,
        "reproduction receipt",
    )
    for r, b in zip(
        rep["records"],
        json.loads((HOME / "outer/reference/boxes.json").read_text()),
        strict=True,
    ):
        name = b["id"]
        require(
            r["id"] == name
            and r["rc"] == 0
            and r["exact"]
            and c4.stable(load("reproduction/" + name + ".stdout.jsonl"))
            == c4.stable(
                json.loads(
                    (HOME / f"outer/reference/{name}_q10.stdout.jsonl").read_text()
                )
            ),
            "entry mismatch",
        )
    identity = digest(out / "identity.json")
    records = {x: unstarted(x) for x in ALL}
    folder = out / "ledgers"
    ledger_names = []
    journal = list(map(json.loads, (out / "journal.jsonl").read_text().splitlines()))
    require(len(journal) % 2 == 0 and len(journal) <= 2 * len(UNITS), "unfinished job")
    stopped = None
    for i in range(0, len(journal), 2):
        x = UNITS[i // 2]
        a, b = journal[i : i + 2]
        require(
            not stopped
            and a["event"] == "start"
            and b["event"] == "verified"
            and a["unit"] == b["unit"] == list(x),
            "sequence",
        )
        require(
            all(0 <= v < lim for v, lim in zip(a["elapsed"], LIMITS[2:], strict=True)),
            "started after deadline",
        )
        require(
            min(b["seconds"]) >= 0 and b["sha256"] == digest(folder / basename(x)),
            "job record",
        )
        end, rows = collect(x, folder, identity)
        require(end == b["end"], "receipt")
        ledger_names.append(basename(x))
        for r in rows:
            records[tuple(r["parent"])] = r
        if stop(end):
            stopped = (
                "CANDIDATE"
                if "COUNTEREXAMPLE_CANDIDATE" in end.get("statuses", [end.get("state")])
                else "INVALID"
            )
    require(
        sorted(ledger_names) == sorted(p.name for p in folder.glob("*.jsonl")),
        "ledger inventory",
    )
    with tempfile.TemporaryDirectory() as d:
        check = write_reports(Path(d), records)
        for name in ["summary.json", "parents.jsonl", "parents.csv"]:
            require(
                digest(out / name) == digest(Path(d) / name), "report mismatch: " + name
            )
    final = load("end.json")
    require(
        final["root_count"] is None
        and check["counts"] == final["counts"]
        and check["coverage_complete"] == final["coverage_complete"],
        "summary",
    )
    require(
        final["state"]
        == (
            stopped
            or (
                "GLOBAL_BUDGET"
                if any(v >= t for v, t in zip(final["elapsed"], LIMITS[2:]))
                else "FINISHED"
            )
        ),
        "completion",
    )
    if final["state"] == "FINISHED":
        require(len(ledger_names) == 832, "missing task")
    return final


if __name__ == "__main__":
    print(run.dump(verify(Path(sys.argv[1]))))
