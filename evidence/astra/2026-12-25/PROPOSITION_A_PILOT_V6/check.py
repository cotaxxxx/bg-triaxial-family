"""Offline replay. No angular kernel calls."""

from plan import *
from replay import read_ledger
import sys


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def verify(out):
    def data(n):
        return json.loads((out / (n + ".json")).read_text())

    start, ident, run = data("start"), data("identity"), data("run")
    require(
        sha(HOME / "FROZEN.sha256") == start["frozen"]
        and ident["start"] == sha(out / "start.json")
        and ident["gate"] == sha(out / "gate.json")
        and data("gate")["ok"] is True
        and ident["grade"] == "DIAGNOSTIC_ONLY",
        "identity",
    )
    require(
        ident["build"] == {p.name: sha(p) for p in (out / "build").iterdir()}, "build"
    )
    require(ident["shapes"] == list(map(list, sample())), "sample")
    if (out / "SHA256SUMS").exists():
        m = out / "SHA256SUMS"
        require(
            m.read_text()
            == "".join(
                sha(p) + "  " + str(p.relative_to(out)) + "\n"
                for p in sorted(out.rglob("*"))
                if p.is_file() and p != m
            ),
            "result inventory",
        )
    jobs = run["rows"]
    require(
        len(jobs) <= 23 and (len(jobs) == 23 or run["state"] != "FINISHED"),
        "missing shape",
    )
    require(
        {p.stem for p in out.glob("*.jsonl")}
        == {"".join(map(str, x)) for x in sample()[: len(jobs)]},
        "ledger inventory",
    )
    summary = data("summary")
    require(len(summary) == len(jobs), "summary count")
    for x, row, info in zip(sample(), jobs, summary):
        file = out / ("".join(map(str, x)) + ".jsonl")
        end = read_ledger(file, x, sha(out / "identity.json"))
        times = row["seconds"]
        require(dict(**end, seconds=times) == row and min(times) >= 0, "report")
        require(
            info
            == dict(
                shape=list(x),
                state=row["state"],
                parents=row["parents"],
                nodes=row["nodes"],
                fallback=bool(row["fallback_panels"]),
                fallback_panels=row["fallback_panels"],
                max_half=row["delta_max"],
                fourth_flags=row["fourth_candidates"],
                seconds=times,
            ),
            "table",
        )
        if row["state"] == "COUNTEREXAMPLE_CANDIDATE":
            require(row is jobs[-1] and run["state"] == "STOPPED", "counterexample")
    print(
        "Replay OK",
        len(jobs),
        "shapes",
        sum(len(r["parents"]) for r in jobs),
        "parents credited",
    )


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
