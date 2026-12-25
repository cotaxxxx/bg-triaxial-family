"""Regression of the combined controller on archived receipts and fabricated status events.
No integration, no calls to the real production launcher.
"""

import tempfile, contextlib, copy
from unittest.mock import patch
from pilot_data import *
from coverage_report import *
import main_run as main
import verify


def fixture(z4, z6, out, examples):
    out.mkdir()
    (out / "build").mkdir()
    for name in z4.namelist():
        if name.startswith("out/reproduction/") and not name.endswith("/"):
            (out / "reproduction").mkdir(exist_ok=True)
            (out / "reproduction" / Path(name).name).write_bytes(z4.read(name))
    save(
        out / "start.json",
        dict(
            frozen=digest(HOME / "FROZEN.sha256"),
            scope=SCOPE,
            workers=1,
            resume=False,
            grade="DIAGNOSTIC_ONLY",
            limits=[COST, LIMITS],
            execution="fixture-only",
            bundle="fixture",
        ),
    )
    save(
        out / "entry.json",
        dict(
            centre=plan.gate(),
            seams=geometry_gate(),
            outer=digest(out / "reproduction/summary.json"),
        ),
    )
    save(
        out / "identity.json",
        dict(
            start=digest(out / "start.json"),
            entry=digest(out / "entry.json"),
            plan=digest(HOME / "jobs.json"),
            build={},
        ),
    )
    ident = digest(out / "identity.json")

    def stub(x, folder, started, identity):
        file = folder / basename(x)
        if len(x) == 3:
            lines = z6.read("out/" + "".join(map(str, x)) + ".jsonl").splitlines()
            it = iter(
                json.loads(l)["row"] for l in lines if json.loads(l)["type"] == "node"
            )
            with file.open("x") as f:

                def request(idx):
                    if x == (2, 3, 7) and idx[1] == 1:
                        raise c6.Cut
                    return next(it)

                return engine.record_shape(
                    x,
                    contextlib.nullcontext(request),
                    lambda v: print(run.dump(v), file=f),
                    lambda: None,
                    c6.Cut,
                    ident,
                )
        kind = "retry" if x == (1, 0, 3, 5) else "parent"
        rows = list(
            map(
                json.loads,
                z4.read(
                    "out/result/" + geometry.jobid(x, kind) + ".jsonl"
                ).splitlines(),
            )
        )
        rows[0].update(kind="parent", identity=identity)
        file.write_text("".join(run.dump(v) + "\n" for v in rows))
        return rows[-1]

    records = {x: unstarted(x) for x in ALL}
    with patch.object(main, "task", stub), patch.object(main, "UNITS", examples):
        require(
            main.process(out, c6.clocks(), ident, records) == "FINISHED",
            "did not continue",
        )
    require(
        all(records[(1, 3, 7, k)]["closed"] for k in range(4)), "centre attribution"
    )
    for k in range(4):
        r = records[(2, 3, 7, k)]
        require(
            r["issues"] == ["BUDGET"]
            and r["remaining"][0]["box"] == boxstr(geometry.geometry((2, 3, 7, k))),
            "budget slab",
        )
    r = records[(1, 0, 3, 5)]
    require(
        "BUDGET" in r["issues"] and any(v["last"]["H"] for v in r["remaining"]),
        "last interval",
    )
    info = write_reports(out, records)
    require(
        info["counts"]["COVERED"] == 5 and info["counts"]["BUDGET"] == 5, "inventory"
    )
    save(
        out / "end.json",
        dict(
            state="GLOBAL_BUDGET",
            counts=info["counts"],
            elapsed=LIMITS[2:],
            coverage_complete=False,
            root_count=None,
        ),
    )
    main.seal(out)
    with patch.object(verify, "UNITS", examples):
        verify.verify(out)
    print(
        "Integrated replay of prior centre/middle/pole, partial centre, continuation after outer timeout, sealed reports OK"
    )


def alarm(z6, out):
    out.mkdir()
    example = (1, 3, 7)
    node = json.loads(z6.read("out/137.jsonl").splitlines()[1])["row"]
    lo, hi = map(F, node["value"])
    node["value"] = [str(-hi), str(-lo)]  # synthetic sign reversal

    def simulate(x, folder, started, identity):
        require(x == example, "continued after candidate")
        with (folder / basename(x)).open("x") as fp:
            return engine.record_shape(
                x,
                contextlib.nullcontext(lambda idx: node),
                lambda r: print(run.dump(r), file=fp),
                lambda: None,
                c6.Cut,
                identity,
            )

    records = {}
    with patch.object(main, "task", simulate), patch.object(
        main, "UNITS", [example, (2, 3, 7)]
    ):
        require(
            main.process(out, c6.clocks(), "alarm", records) == "CANDIDATE"
            and len(records) == 4,
            "candidate stop",
        )
    require(all(not r["closed"] for r in records.values()), "counterexample credit")
    require(c6.record_shape is engine.record_shape, "engine identity")
    print("Synthetic fourth-order alert stops before next task OK")


def test(z4, z6, tmp):
    fixture(z4, z6, tmp / "mock", [(1, 3, 7), (2, 3, 7), (1, 0, 3, 5), (1, 2, 5, 13)])
    alarm(z6, tmp / "alarm")
    require(
        engine.p.classify((0, 1), 0) == "COUNTEREXAMPLE_CANDIDATE"
        and engine.p.classify((-1, 0), 11) == "UNRESOLVED",
        "U endpoint",
    )
    file = tmp / "mock" / "ledgers" / basename((1, 2, 5, 13))
    d = list(read(file))
    for label in ("DEPTH_LIMIT", "BOX_LIMIT"):
        # Summary unit only. The raw checker separately enforces legal depth/box limits.
        trial = copy.deepcopy(d)
        trial[-2]["status"] = label
        trial[-1]["statuses"] = [label]
        f = tmp / label
        f.write_text("".join(run.dump(v) + "\n" for v in trial))
        require(
            outer_rows((1, 2, 5, 13), f, trial[-1])[0]["issues"] == [label], "label"
        )
        try:
            verify_task((1, 2, 5, 13), f, d[0]["identity"])
        except ValueError:
            pass
        else:
            raise AssertionError("invalid stop accepted")
    print("Strict U boundary, depth/box limit categories and tamper rejection OK")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        test(*archives(*sys.argv[1:]), Path(d))
