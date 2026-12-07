"""Small invented inputs only. This program never calls the E4 entry point."""

import argparse
import json
import sys
import tempfile
import time
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bench_e4 import capture, make_budget, validate_receipt
from check_e4 import check_case, replay_partition
from e4_kernel import EvaluationStopped
from e4_support import (DESIGN_REF, LOCKED_FILES, SOURCE_COMMIT, box_json, box_volume,
                        read_json, read_jsonl, sha256, source_lock, write_json)
from interval_math import ivjson
from run_e4 import partial_shape_telemetry, run_case, stage_timing
from samples import deg
from shape_st import DIAGNOSTIC_FIELDS, partial_diagnostics


def expect(condition, message):
    if not condition:
        raise AssertionError(message)


class Synthetic:
    def __init__(self, _kernel, _io, box, _pid):
        self.box = box
        self.contact = False
        self.active = None
        self.records = {}

    def advance(self, panels, _previous, clock):
        self.records = {}
        low, high = self.box[0]
        if low == 8:
            clock.end_ns = time.monotonic_ns()
            clock.poll()
        if low == 9:
            raise EvaluationStopped("INCONSISTENT", "synthetic disjoint intervals")
        if low == 10:
            raise OSError("synthetic process failure")
        if low == 11:
            interval = (F(-1), F(0))
        elif low == 12 or high - low > F(1, 2) or (low > 7 and panels == 128):
            interval = (F(-1), F(1))
        else:
            interval = (F(1), F(2))
        data = {"interval": ivjson(interval), "R2": {"status": "SYNTHETIC"}}
        if low == 13:
            data["nonpositive_witness"] = {"component": "synthetic-old-center",
                                           "interval": ivjson((F(-1), F(0)))}
        return interval, data

    def close(self):
        return None


def test_partitions(directory):
    budget = {"wall_budget_seconds": "3", "ratio": "1"}
    for seed, top, goal in [(7, 8, "COVERED"), (8, 8, "BUDGET"), (9, 9, "INCONSISTENT"),
                            (10, 10, "PARTIAL"), (11, 11, "NONPOSITIVE"),
                            (12, 12, "UNRESOLVED"), (13, 13, "NONPOSITIVE")]:
        box = ((F(seed), F(top)), (F(1), F(65, 64)), (F(0), F(1, 128)),
               (F(0), F(1, 128)), (F(0), F(1, 1024)))
        if seed == 12:
            box = tuple(deg(pair[0]) for pair in box)
        case = {"id": f"synthetic-{seed}", "box": box_json(box)}
        output = directory / case["id"]
        summary = run_case(case, output, directory, budget, lambda: False, evaluator=Synthetic)
        expect(summary["status"] == goal, summary)
        check_case(output, case)
        if goal == "COVERED":
            expect(summary["leaves"] == 2 and summary["evaluations"] == 6, summary)
            expect(F(summary["covered_volume"]) == box_volume(box) > 0, summary)
            expect(summary["pending_volume"] == "0" and summary["positive_lower_bound_boxes"] == 2, summary)
            events = read_jsonl(output / "partition.jsonl")
            expect([r["path"] for r in events] == [[], [0], [1]], events)
            expect([r["panels"] for r in events] == [2048, 128, 512], events)
            bad_events = [dict(events[0], axis=1), *events[1:]]
            try:
                replay_partition(box, bad_events)
            except ValueError:
                pass
            else:
                raise AssertionError("checker accepted the wrong partition axis")
        if goal in {"BUDGET", "INCONSISTENT", "PARTIAL"}:
            rows = read_jsonl(output / "r2.jsonl")
            expect(summary["pending_boxes"] == 1 and summary["evaluations"] == 0, summary)
            expect(len(rows) == 1 and rows[0]["evaluation"] == "MISSING_PARTIAL"
                   and rows[0]["interval"] is None and rows[0]["shape_st"]["status"] == "MISSING_PARTIAL"
                   and rows[0]["timing"]["unfinished_work_missing"], rows)
        if seed == 13:
            rows = read_jsonl(output / "r2.jsonl")
            expect(summary["evaluations"] == 1 and summary["pending_boxes"] == 1, summary)
            expect(rows[0]["panels"] == 128 and rows[0]["decision"] == "NONPOSITIVE"
                   and rows[0]["nonpositive_witness"]["component"] == "synthetic-old-center", rows)
    print("synthetic DFS, exact cover, six terminal states and independent nonpositive witness checked")


def test_bench(directory):
    output = directory / "synthetic-bench"
    capture(output, [sys.executable, "-c", "print('synthetic receipt only')"], directory)
    capture_data = read_json(output / "capture.json")
    write_json(output / "receipt.json", {
        "host": capture_data["host"], "workers": 8, "operator": "synthetic",
        "cold_start": True, "evaluations": ["h33", "w3"], "comparison_record": "synthetic",
        "rows": [{"worker": i, "v60_seconds": str(40 + i),
                  "same_interval_bits": {"h33": True, "w3": True}} for i in range(1, 9)],
    })
    budget = make_budget(validate_receipt(output))
    expect(budget["median_seconds"] == "89/2", budget)
    expect(F(budget["wall_budget_seconds"]) == 14400 * F("44.5") / F("45.1"), budget)
    print("synthetic eight-process timing receipts and exact median conversion checked")


def test_timing():
    records = {
        "D": {"new_integrand_calls": 7, "new_wall_ns": 101, "new_cpu_ns": 80,
              "new_integrand_wall_ns": 70, "new_integrand_cpu_ns": 60},
        "K_s": {"new_integrand_calls": 7, "new_wall_ns": 202, "new_cpu_ns": 160,
                "new_integrand_wall_ns": 140, "new_integrand_cpu_ns": 120},
        "C00": {"same_as": "D"},
    }
    row = stage_timing(records, 500, 10, F(2), True)
    expect(row["integrand_calls"] == 14 and row["mean_integrand_wall_ns"] == "15", row)
    expect(row["cpu_ns"] == 250 and row["curvature_integral_cpu_ns"] == 160, row)
    expect(row["curvature_integral_wall_ns"] == 202, row)
    expect(F(row["equivalent_seconds"]) == F(1, 4_000_000), row)
    partial = stage_timing(records, 600, 12, F(2), False)
    expect(partial["unfinished_work_missing"] and partial["status"] == "MISSING_PARTIAL", partial)
    expect(partial["cpu_ns"] is None and partial["integrand_calls"] is None
           and partial["curvature_integral_wall_ns"] is None
           and partial["observed_completed_integrand_calls"] == 14
           and partial["observed_completed_curvature_integral_wall_ns"] == 202, partial)
    empty = stage_timing({}, 600, 12, F(2), False)
    for name in ("integral_wall_ns", "integrand_calls", "curvature_integral_wall_ns",
                 "curvature_integral_cpu_ns", "curvature_integrand_calls"):
        expect(empty[name] is None and empty["observed_completed_" + name] == 0, empty)
    expect(empty["cpu_ns"] is None and empty["observed_completed_kernel_cpu_ns"] == 0, empty)
    del records["K_s"]["new_integrand_wall_ns"]
    missing = stage_timing(records, 600, 12, F(2), False)
    expect(missing["integrand_wall_ns"] is None
           and missing["mean_integrand_wall_ns"] is None, missing)
    print("synthetic alias counters, curvature time, unknown totals and observed-only lower bounds checked")


def test_partial_schema():
    box = (deg(2), (F(1), F(3, 2)), deg(0), (F(0), F(1, 16)), deg(0))
    plain = partial_shape_telemetry(SimpleNamespace(box=box))
    expected = partial_diagnostics(box, lambda _: None)
    expect(set(DIAGNOSTIC_FIELDS) <= plain.keys(), plain)
    expect(all(plain[key] == value for key, value in expected.items() if key != "reason"), plain)
    expect(plain["eq5_s_width"] == ["0", 0] and plain["eq5_t_width"] is None, plain)
    expect("eq5_width_s" not in plain and "center_width" not in plain, plain)

    def broken():
        raise ValueError("synthetic telemetry error")

    fallback = partial_shape_telemetry(SimpleNamespace(box=box, telemetry_partial=broken))
    expect(fallback["telemetry_error"] == "synthetic telemetry error"
           and fallback["reason"] == "evaluation did not complete", fallback)
    expect(fallback["flags"] == plain["flags"], fallback)
    print("synthetic partial-telemetry schema and fallback error retention checked")


def test_source_lock(directory):
    root = directory / "synthetic-lock"
    root.mkdir()
    files = {}
    for name in sorted(LOCKED_FILES):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("synthetic identity only\n", encoding="utf-8")
        files[name] = sha256(path)
    write_json(root / "SOURCE_LOCK.json", {
        "scope_commit": SOURCE_COMMIT, "design_ref": DESIGN_REF, "files": files,
    })
    source_lock(root)
    (root / "src/kernel.c").write_text("tampered synthetic identity\n", encoding="utf-8")
    try:
        source_lock(root)
    except ValueError:
        pass
    else:
        raise AssertionError("source lock accepted a changed artificial source")
    print("synthetic source-lock change detection checked")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="astra-shape-st-mock-") as temp:
        directory = Path(temp)
        test_partitions(directory)
        test_bench(directory)
        test_timing()
        test_partial_schema()
        test_source_lock(directory)


if __name__ == "__main__":
    main()
