"""Tiny artificial schedule/ledger checks. Never run an H integral or E1--E4."""
import argparse
import copy
import json
import sys
import tempfile
import threading
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import run_intervals as run
from interval_math import ivjson


def raw_stage(args, panels, number, value):
    calls = (32 + 4 * ((panels - 32) // 3)) * 5
    return dict(panels=panels, interval=ivjson((value, value)),
                outer=ivjson((value, value)), legacy_outer=ivjson((value, value)),
                grids={"contact": 0, "1x4": 0, "2x2": panels, "4x1": 0},
                panel_calls=calls, integrand_calls=7 * calls,
                integrand_wall_ns=100 * calls, integrand_cpu_ns=90 * calls,
                process_cpu_ns=120 * calls,
                coarse_2R_sum=["0", 0], composite_2R_sum=["0", 0])


def main():
    # Explicit artificial input prevents access to the registered sample list.
    box = [(F(1), F(17, 16)), (F(1), F(9, 8)), (F(0), F(1, 64)),
           (F(0), F(1, 128)), (F(0), F(1, 1024))]
    point = [((lo + hi) / 2,) * 2 for lo, hi in box]
    jobs, cases = run.tasks(e1_box=box, h_points=[point],
                            h_boxes=[("artificial_box", box)], haa_indices=[0], contact_cases=[])
    assert len(cases) == 5
    assert {case["kind"] for case in cases} == {"E1", "H", "Haa"}
    wide = next(case for case in cases if case["id"] == "artificial_box")
    assert "K_s" in wide["jobs"] and "K_t" in wide["jobs"]
    degenerate = next(case for case in cases if case["id"] == "V62_0")
    assert "K_s" not in degenerate["jobs"] and "K_t" not in degenerate["jobs"]
    assert len({degenerate["jobs"][name] for name in ("C_00", "C_01", "C_10", "C_11")}) == 1

    outcomes = {}
    for key, args in jobs.items():
        value = F(1) if args[1:3] == ["2", "-1"] else F(0)
        stages = []
        for index, panels in enumerate(run.MAXSTAGES):
            stages.append(run.validate_stage(raw_stage(args, panels, index, value), args, index,
                                             stages[-1] if stages else None, 1_000_000 * (index + 1)))
        outcomes[key] = dict(status="COMPLETE", stages=stages)
    rows = run.aggregate_cases(cases, outcomes)
    assert len(rows) == 5 and all(r["status"] == "ENCLOSED_PENDING_CHAT" for r in rows)
    assert all(len(r["stages"]) == 3 for r in rows)
    wide_row = next(row for row in rows if row["id"] == "artificial_box")
    assert wide_row["stages"][-1]["shape_st"]["eq3_interval"] == ivjson((F(1), F(1)))
    assert wide_row["stages"][-1]["measurements"]["curvature"]["planned_unique_jobs"] == 2

    incomplete = copy.deepcopy(outcomes)
    del incomplete[wide["jobs"]["K_s"]]
    missing_rows = run.aggregate_cases(cases, incomplete)
    missing = next(row for row in missing_rows if row["id"] == "artificial_box")
    assert missing["status"] == "MISSING_PARTIAL" and len(missing["stages"]) == 3
    assert all(r["interval"] is None and "K_s" in r["missing_integrals"] for r in missing["stages"])
    assert missing["stages"][0]["shape_st"]["C_ij"]["00"]["status"] == "MEASURED"
    assert missing["stages"][0]["shape_st"]["K_s"]["interval"] is None
    assert missing["stages"][0]["measurements"]["curvature"]["new_integrand_wall_ns"] is None

    c_failure = copy.deepcopy(outcomes)
    c_failure[wide["jobs"]["K_s"]] = dict(status="INCONSISTENT", stages=[],
                                          error="artificial C failure before first stage")
    c_failed = next(row for row in run.aggregate_cases(cases, c_failure)
                    if row["id"] == "artificial_box")
    assert c_failed["status"] == "INCONSISTENT"
    assert all(row["status"] == "INCONSISTENT" and row["interval"] is None
               and row["inconsistent_jobs"] == [wide["jobs"]["K_s"]] for row in c_failed["stages"])

    inconsistent = copy.deepcopy(outcomes)
    for stage in inconsistent[wide["jobs"]["D"]]["stages"]:
        stage["interval"] = ivjson((F(2), F(2)))
    failed = next(r for r in run.aggregate_cases(cases, inconsistent) if r["id"] == "artificial_box")
    assert failed["status"] == "INCONSISTENT"
    assert failed["stages"][0]["integrals"]["D"]["row"]["interval"] == ivjson((F(2), F(2)))

    for approval in (
        argparse.Namespace(bundle_audit="1" * 40, judge_execution_approval=run.SCOPE_COMMIT, reference_registration="3" * 40),
        argparse.Namespace(bundle_audit="1" * 40, judge_execution_approval="1" * 40, reference_registration="3" * 40),
        argparse.Namespace(bundle_audit="1" * 7, judge_execution_approval="2" * 40, reference_registration="3" * 40),
    ):
        try:
            run.approval_ids(approval)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid approval identity accepted")

    # A short fake process prints artificial constant intervals and counters.
    # It does not import or invoke any numerical kernel.
    with tempfile.TemporaryDirectory(prefix="shape-st-artificial-schedule-") as temporary:
        root = Path(temporary)
        summary = run.persist_aggregates(root, cases, c_failure,
                                         {"kernel_sha256": "0" * 64, "reference_registration": "3" * 40,
                                          "planned_integrals": len(jobs)})
        assert summary["status"] == "INCONSISTENT"
        cache = root / "integrals"
        cache.mkdir()
        spec = ["0", "2", "-1", *run.arr(point)]
        key = run.idigest(spec)
        raw = [raw_stage(spec, panels, i, F(1)) for i, panels in enumerate(run.MAXSTAGES)]
        fake = root / "fake_kernel.py"
        fake.write_text("#!" + sys.executable + "\nimport sys\nsys.stdout.write(" + repr("".join(json.dumps(r) + "\n" for r in raw)) + ")\n")
        fake.chmod(0o700)
        record = run.run_job(key, spec, cache, fake, threading.Event())
        assert record["status"] == "COMPLETE", record
        loaded = run.load_records(cache, {key: spec})
        assert loaded[key]["status"] == "COMPLETE"
        assert (cache / (key + ".stdout")).exists() and (cache / (key + ".stderr")).exists()
        (cache / (key + ".stdout")).write_bytes(b"tampered\n")
        assert run.load_records(cache, {key: spec})[key]["status"] == "MISSING_PARTIAL"

        absent = threading.Event()
        absent.set()
        skipped_args = ["0", "4", "-1", *run.arr(point)]
        skipped = run.run_job(run.idigest(skipped_args), skipped_args, cache, fake, absent)
        assert skipped["started_at"] is None and skipped["stages"] == []
        assert skipped["status"] == "MISSING_PARTIAL"
        partial_args = ["0", "3", "-1", *run.arr(point)]
        partial_key = run.idigest(partial_args)
        failed_program = root / "partial_kernel.py"
        failed_program.write_text("#!" + sys.executable + "\nimport sys\nsys.stdout.write(" + repr(json.dumps(raw[0]) + "\n") + ")\nsys.exit(7)\n")
        failed_program.chmod(0o700)
        partial = run.run_job(partial_key, partial_args, cache, failed_program, threading.Event())
        assert partial["status"] == "MISSING_PARTIAL" and partial["returncode"] == 7
        assert len(partial["stages"]) == 1
        assert len(run.load_records(cache, {partial_key: partial_args})[partial_key]["stages"]) == 1
    print("PASS: artificial schedule, aliases, three-stage assembly, missing/inconsistent rows, approvals, raw process records and checksums")


if __name__ == "__main__":
    main()
