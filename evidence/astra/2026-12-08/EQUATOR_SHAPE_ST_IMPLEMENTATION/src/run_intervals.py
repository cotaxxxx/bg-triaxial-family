"""Fixed E1--E3 interval schedule. References are never opened or executed here."""
import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import re
import resource
import select
import signal
import subprocess
import threading
import time
from datetime import datetime, timezone
from fractions import Fraction as F

# Public reexports preserve the E4 runner's existing imports.
from interval_math import (add, arr, atomic, encode, idigest, intersect, ivjson,
                           mul, ri, rounded, unpack)
from samples import ROOT, HAA, contacts, deg, e1, middle, points, public_boxes
from shape_st import assemble_interior, interior_jobs, partial_diagnostics, width

OUT = ROOT / "results" / "shape_st_20261208"
MAXSTAGES = (128, 512, 2048)
WORKERS = 6
PUBLIC_SHA = "183bc5412593c223e5b799a8f08b6aec24077e2bbd5860bb02843c2353b04a80"
SCOPE_COMMIT = "ededccd1fdffe66c92aaf1215278e0e27822d26b"
COUNTERS = ("panel_calls", "integrand_calls", "integrand_wall_ns",
            "integrand_cpu_ns", "process_cpu_ns")


def stamp():
    return datetime.now(timezone.utc).isoformat()


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tasks(*, e1_box=None, h_points=None, h_boxes=None, haa_indices=None, contact_cases=None):
    """Explicit arguments permit tiny artificial schedule checks."""
    E = e1() if e1_box is None else e1_box
    P = points() if h_points is None else h_points
    B = public_boxes() if h_boxes is None else h_boxes
    A = HAA if haa_indices is None else haa_indices
    C = contacts() if contact_cases is None else contact_cases
    jobs, cases = {}, []

    def register(spec):
        args = list(spec)
        key = idigest(args)
        if key in jobs and jobs[key] != args:
            raise ValueError("job digest collision")
        jobs[key] = args
        return key

    def req(box, order, side=-1, mode=0):
        return register([str(mode), str(order), str(side), *arr(box)])

    def hcase(case_id, box):
        return dict(id=case_id, kind="H", box=box,
                    jobs={name: register(spec) for name, spec in interior_jobs(box).items()})

    for label, box in (("center", [deg(middle(x)) for x in E]), ("box", E)):
        tube = list(box[:4]) + [(F(0), box[4][1])]
        cases.append(dict(id="E1_" + label, kind="E1", box=box,
                          jobs={"D": req(box, 3), "Haa": req(tube, 4)}))
    cases.extend(hcase("V62_" + str(i), box) for i, box in enumerate(P))
    cases.extend(hcase(case_id, box) for case_id, box in B)
    cases.extend(dict(id="Haa_" + str(i), kind="Haa", box=P[i],
                      jobs={"D": req(P[i], 4)}) for i in A)
    for i, (pts, box) in enumerate(C):
        cases.extend(dict(id="E2c_point_" + str(2 * i + n), kind="contact_point", box=pt,
                          jobs={"D": req(pt, 2, mode=1)}) for n, pt in enumerate(pts))
        cases.append(dict(id="E2c_box_" + str(i), kind="contact_box", box=box,
                          jobs={"D": req(box, 2, mode=2)}))
    if len({case["id"] for case in cases}) != len(cases):
        raise ValueError("duplicate case ID")
    return jobs, cases


def exact_number(raw):
    if (not isinstance(raw, list) or len(raw) != 2 or type(raw[0]) is not str
            or type(raw[1]) is not int or not re.fullmatch(r"-?[0-9]+", raw[0])):
        raise ValueError("expected exact two-part binary endpoint")
    return F(int(raw[0])) * F(2) ** raw[1]


def exact_interval(raw):
    if not isinstance(raw, list) or len(raw) != 2:
        raise ValueError("expected two finite endpoints")
    lo, hi = map(exact_number, raw)
    if lo > hi:
        raise RuntimeError("INCONSISTENT: reversed interval")
    return lo, hi


def validate_stage(raw, args, number, previous=None, observed_wall_ns=0):
    """Validate the fixed angular stages and cumulative C counters."""
    if number >= len(MAXSTAGES) or raw.get("panels") != MAXSTAGES[number]:
        raise ValueError("unexpected angular stage")
    panels = raw["panels"]
    interval, outer, legacy = [exact_interval(raw[k]) for k in ("interval", "outer", "legacy_outer")]
    if not legacy[0] <= outer[0] <= outer[1] <= legacy[1]:
        raise RuntimeError("INCONSISTENT: outer is outside legacy_outer")
    contact, grids = "cap" in raw, raw["grids"]
    expected = (32 + 4 * ((panels - 32) // 3)) * (1 if contact else 5)
    if (set(grids) != {"contact", "1x4", "2x2", "4x1"}
            or any(type(n) is not int or n < 0 for n in grids.values())
            or sum(grids.values()) != panels
            or grids["contact"] != (panels if contact else 0)
            or raw["panel_calls"] != expected or raw["integrand_calls"] != 7 * expected
            or (args[0] == "0" and contact)
            or (args[0] in ("1", "2") and not contact)
            or (not contact and interval != outer)):
        raise ValueError("invalid stage counters, grid, contact mode or interval")
    if any(exact_number(raw[k]) < 0 for k in ("coarse_2R_sum", "composite_2R_sum")):
        raise ValueError("negative remainder width")
    if contact:
        for key in ("cap", "rho", "eta", "delta"):
            exact_interval(raw[key])
    delta = {}
    for key in COUNTERS:
        value, before = raw[key], 0 if previous is None else previous[key]
        if type(value) is not int or value < before:
            raise ValueError("non-monotone cumulative counter: " + key)
        delta["new_" + key] = value - before
    before = 0 if previous is None else previous["observed_wall_ns"]
    if type(observed_wall_ns) is not int or observed_wall_ns < before:
        raise ValueError("non-monotone stage observation time")
    calls = delta["new_integrand_calls"]
    return dict(raw, **delta, width=width(interval), natural_only_cells=False,
                observed_wall_ns=observed_wall_ns, new_observed_wall_ns=observed_wall_ns - before,
                new_gauss_nodes=4 * delta["new_panel_calls"],
                new_integrand_wall_ns_per_call=str(F(delta["new_integrand_wall_ns"], calls)) if calls else None,
                new_integrand_cpu_ns_per_call=str(F(delta["new_integrand_cpu_ns"], calls)) if calls else None)


def combine(case, stage, outcomes, previous=None, old_previous=None):
    def value(name):
        return exact_interval(outcomes[case["jobs"][name]]["stages"][stage]["interval"])

    if case["kind"] == "H":
        interval, data = assemble_interior(case["box"], value, previous, old_previous)
        return data, interval
    raw = {"direct": value("D")}
    if case["kind"] == "E1":
        raw["even"] = mul(ri(*case["box"][4]), value("Haa"))
    within = intersect(*raw.values())
    interval = within if previous is None else intersect(previous, within)
    data = dict(components={name: ivjson(iv) for name, iv in raw.items()},
                stage_interval=ivjson(within), interval=ivjson(interval))
    if case["kind"].startswith("contact"):
        data["contact_data"] = outcomes[case["jobs"]["D"]]["stages"][stage]
        data["shape_st"] = {"status": "NOT_APPLICABLE", "reason": "contact path"}
    return data, interval


def available_stage(outcomes, key, stage):
    record = outcomes.get(key)
    return None if record is None or len(record.get("stages", [])) <= stage else record["stages"][stage]


def stage_measurements(case, stage, outcomes):
    unique = list(dict.fromkeys(case["jobs"].values()))
    curvature = {key for name, key in case["jobs"].items() if name in ("K_s", "K_t")}
    metrics = {}
    for label, selected in (("all", set(unique)), ("curvature", curvature), ("other", set(unique) - curvature)):
        got = {key: available_stage(outcomes, key, stage) for key in unique if key in selected}
        good = [r for r in got.values() if r is not None]
        missing = [key for key, row in got.items() if row is None]
        metrics[label] = dict(status="MEASURED" if not missing else "MISSING_PARTIAL",
                              missing_jobs=missing, available_unique_jobs=len(good),
                              planned_unique_jobs=len(selected),
                              **{("new_" + k): sum(r["new_" + k] for r in good) for k in COUNTERS},
                              sum_integral_observed_wall_ns=sum(r["new_observed_wall_ns"] for r in good))
        calls = metrics[label]["new_integrand_calls"]
        metrics[label]["integrand_wall_ns_per_call"] = str(F(metrics[label]["new_integrand_wall_ns"], calls)) if calls else None
        if missing:
            # Available partial totals are useful evidence but are not the
            # unavailable complete measurement. Never report missing time as 0.
            keys = ["new_" + key for key in COUNTERS] + ["sum_integral_observed_wall_ns", "integrand_wall_ns_per_call"]
            metrics[label]["available_partial_totals"] = {key: metrics[label][key] for key in keys}
            for key in keys:
                metrics[label][key] = None
    metrics["counting_note"] = "unique jobs within this case; cross-case aliases are shared"
    return metrics


def aggregate_cases(cases, outcomes):
    """Keep every case and all three stages, including partial failures."""
    rows = []
    for case in cases:
        previous = old_previous = None
        inconsistent_jobs = [key for key in dict.fromkeys(case["jobs"].values())
                             if outcomes.get(key, {}).get("status") == "INCONSISTENT"]
        stages, case_error = [], "INCONSISTENT" if inconsistent_jobs else None
        complete = all(outcomes.get(k, {}).get("status") == "COMPLETE" for k in set(case["jobs"].values()))
        for index, panels in enumerate(MAXSTAGES):
            integrals = {name: dict(job_id=key, row=available_stage(outcomes, key, index))
                         for name, key in case["jobs"].items()}
            missing = [name for name, rec in integrals.items() if rec["row"] is None]
            for entry in integrals.values():
                entry["status"] = "MEASURED" if entry["row"] is not None else "MISSING_PARTIAL"
            row = dict(panels=panels, status="MISSING_PARTIAL", interval=None, stage_interval=None,
                       width=None, components={}, integrals=integrals,
                       measurements=stage_measurements(case, index, outcomes))

            def get(name):
                item = integrals.get(name, {}).get("row")
                return None if item is None else exact_interval(item["interval"])

            if case["kind"] == "H":
                row["shape_st"] = partial_diagnostics(case["box"], get)
            elif case["kind"].startswith("contact"):
                row["shape_st"] = {"status": "NOT_APPLICABLE", "reason": "contact path"}
            if missing:
                row.update(missing_integrals=missing, reason="required integral stage unavailable")
                case_error = case_error or "MISSING_PARTIAL"
                if inconsistent_jobs:
                    row.update(status="INCONSISTENT", inconsistent_jobs=inconsistent_jobs,
                               reason="required integral process reported INCONSISTENT; stages incomplete")
            else:
                try:
                    data, interval = combine(case, index, outcomes, previous, old_previous)
                    row.update(data, status="ENCLOSED", width=width(interval), reason=None)
                    previous = interval
                    if case["kind"] == "H":
                        old_previous = exact_interval(data["shape_st"]["old_cumulative_interval"])
                except (KeyError, ValueError, RuntimeError) as error:
                    state = "INCONSISTENT" if "INCONSISTENT" in str(error) else "MISSING_PARTIAL"
                    row.update(status=state, reason=str(error))
                    case_error = state if state == "INCONSISTENT" else case_error or state
            stages.append(row)
        if not complete and case_error is None:
            case_error = "MISSING_PARTIAL"
        rows.append(dict(id=case["id"], kind=case["kind"], box=arr(case["box"]),
                         status=case_error or "ENCLOSED_PENDING_CHAT", stages=stages,
                         precision_bits=128, all_integral_processes_complete=complete, job_ids=case["jobs"]))
    return rows


def persist_aggregates(destination, cases, outcomes, identity, execution=None):
    rows = aggregate_cases(cases, outcomes)
    for name, kind in (("E1", "E1"), ("Haa", "Haa"), ("H", "H"), ("E2c", "contact")):
        selected = [r for r in rows if r["kind"] == kind or (kind == "contact" and r["kind"].startswith(kind))]
        atomic(destination / (name + "_stages.jsonl"),
               "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in selected))
    endpoints = [dict(id=r["id"], geometry=r["box"],
                      interval=r["stages"][-1]["interval"] if r["status"] == "ENCLOSED_PENDING_CHAT" else None,
                      precision_bits=128, input_sha256=PUBLIC_SHA if "," in r["id"] else idigest(r["box"]),
                      status=r["status"], kernel_sha256=identity["kernel_sha256"],
                      reference_registration=identity["reference_registration"])
                 for r in rows if r["kind"] == "H"]
    atomic(destination / "E3_ASTRA_ENDPOINTS.jsonl",
           "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in endpoints))
    summary = dict(status="INCONSISTENT" if any(r["status"] == "INCONSISTENT" for r in rows)
                   else "INTERVALS_COMPLETE_PENDING_CHAT" if all(r["status"] == "ENCLOSED_PENDING_CHAT" for r in rows)
                   else "PARTIAL",
                   completed_integrals=sum(r.get("status") == "COMPLETE" for r in outcomes.values()),
                   planned_integrals=identity["planned_integrals"],
                   enclosed_cases=sum(r["status"] == "ENCLOSED_PENDING_CHAT" for r in rows),
                   planned_cases=len(cases), kernel_sha256=identity["kernel_sha256"],
                   generated_at=stamp(), execution=execution,
                   E2_reference_comparison="NOT_PERFORMED: chat checks registered originals read-only",
                   E3_comparison="NOT_PERFORMED: chat performs the fixed 92 intersections")
    atomic(destination / "SUMMARY.json", json.dumps(summary, sort_keys=True) + "\n")
    return summary


def run_job(key, args, cache, kernel, stop):
    path, outpath, errpath = [cache / (key + suffix) for suffix in (".json", ".stdout", ".stderr")]
    record = dict(args=args, job_id=key, status="MISSING_PARTIAL", stages=[],
                  stage_observation_wall_ns=[], started_at=None, finished_at=None,
                  returncode=None, error=None, seconds=0.0)
    started, process, buffer = time.monotonic_ns(), None, b""
    try:
        with outpath.open("xb") as output, errpath.open("xb") as errors:
            if stop.is_set():
                record["error"] = "not started: another job failed or operator stopped"
            else:
                record["started_at"] = stamp()
                process = subprocess.Popen([str(kernel), *args], stdout=subprocess.PIPE,
                                           stderr=errors, env=dict(os.environ, LC_ALL="C"))
                while True:
                    if stop.is_set():
                        raise InterruptedError("operator stop or another job failure")
                    ready, _, _ = select.select([process.stdout], [], [], 0.2)
                    if not ready:
                        continue
                    chunk = os.read(process.stdout.fileno(), 65536)
                    if not chunk:
                        break
                    output.write(chunk)
                    output.flush()
                    buffer += chunk
                    while b"\n" in buffer:
                        line, buffer = buffer.split(b"\n", 1)
                        elapsed = time.monotonic_ns() - started
                        previous = record["stages"][-1] if record["stages"] else None
                        stage = validate_stage(json.loads(line), args, len(record["stages"]), previous, elapsed)
                        record["stage_observation_wall_ns"].append(elapsed)
                        record["stages"].append(stage)
                        atomic(path, json.dumps(record, sort_keys=True) + "\n")
                process.wait(timeout=5)
                record["returncode"] = process.returncode
                if buffer or process.returncode or len(record["stages"]) != 3:
                    raise RuntimeError("incomplete output or kernel failure: rc=" + str(process.returncode))
                record["status"] = "COMPLETE"
    except (OSError, KeyError, TypeError, ValueError, RuntimeError, subprocess.SubprocessError, InterruptedError) as error:
        record["error"] = str(error)
        stop.set()
    finally:
        if process is not None:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
            record["returncode"] = process.returncode
            if process.stdout is not None:
                trailing = process.stdout.read()
                if trailing:
                    with outpath.open("ab") as output:
                        output.write(trailing)
                process.stdout.close()
        record.update(finished_at=stamp(), seconds=(time.monotonic_ns() - started) / 1_000_000_000)
        for name, rawpath in (("stdout", outpath), ("stderr", errpath)):
            if rawpath.exists():
                record[name + "_sha256"] = sha256(rawpath)
        if ((errpath.exists() and b"INCONSISTENT" in errpath.read_bytes())
                or (record["error"] and "INCONSISTENT" in record["error"])):
            record["status"] = "INCONSISTENT"
        atomic(path, json.dumps(record, sort_keys=True) + "\n")
    return record


def load_records(cache, jobs):
    """Verify stored bytes and stages without filling missing computations."""
    outcomes = {}
    for key, args in jobs.items():
        path = cache / (key + ".json")
        try:
            record = json.loads(path.read_text())
            if record["args"] != args or record["job_id"] != key:
                raise ValueError("job identity differs")
            for name in ("stdout", "stderr"):
                if name + "_sha256" in record and sha256(cache / (key + "." + name)) != record[name + "_sha256"]:
                    raise ValueError(name + " checksum differs")
            lines = (cache / (key + ".stdout")).read_bytes().splitlines()
            checked = []
            for index, stage in enumerate(record["stages"]):
                new = validate_stage(json.loads(lines[index]), args, index, checked[-1] if checked else None,
                                     record["stage_observation_wall_ns"][index])
                if new != stage:
                    raise ValueError("stored stage differs from raw stdout")
                checked.append(new)
            if record["status"] == "COMPLETE" and (len(checked) != 3 or len(lines) != 3 or record["returncode"] != 0):
                raise ValueError("incomplete process marked complete")
            outcomes[key] = record
        except (OSError, KeyError, TypeError, ValueError, RuntimeError, IndexError) as error:
            outcomes[key] = dict(args=args, job_id=key, status="MISSING_PARTIAL", stages=[],
                                 error="cached record missing/rejected: " + str(error))
    return outcomes


def write_results_manifest(destination):
    target = destination / "RESULT_SHA256SUMS.txt"
    lines = [sha256(p) + "  " + p.relative_to(destination).as_posix() + "\n"
             for p in sorted(destination.rglob("*")) if p.is_file() and p != target]
    atomic(target, "".join(lines))


def approval_ids(args):
    values = {name: getattr(args, name) for name in
              ("bundle_audit", "judge_execution_approval", "reference_registration")}
    if any(not v or re.fullmatch(r"[0-9a-f]{40}", v) is None for v in values.values()):
        raise ValueError("execution requires full 40-hex audit, Judge execution approval and reference registration")
    if len(set(values.values())) != len(values):
        raise ValueError("audit, execution approval and reference registration must be distinct commits")
    if values["judge_execution_approval"] == SCOPE_COMMIT:
        raise ValueError("implementation-scope approval is not E1--E3 execution approval")
    return values


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, choices=(WORKERS,), default=WORKERS)
    parser.add_argument("--aggregate", action="store_true", help="read existing output; never run kernel")
    parser.add_argument("--bundle-audit")
    parser.add_argument("--judge-execution-approval")
    parser.add_argument("--reference-registration")
    args = parser.parse_args(argv)
    approvals = None if args.aggregate else approval_ids(args)
    from e4_support import source_lock, verify_manifest
    source_lock(ROOT)
    verify_manifest(ROOT, "MANIFEST.sha256")
    verify_manifest(ROOT / "build", "BUILD.sha256")
    jobs, cases = tasks()
    kernel = ROOT / "build" / "kernel"
    binhash = sha256(kernel)
    destination, cache = OUT / binhash, OUT / binhash / "integrals"
    public_cases = [{**case, "box": arr(case["box"])} for case in cases]
    schedule_hash = idigest({"jobs": jobs, "cases": public_cases})
    if args.aggregate:
        if not destination.is_dir():
            raise ValueError("no output exists to aggregate")
        identity = json.loads((destination / "identity.json").read_text())
        if (identity["kernel_sha256"] != binhash or identity["schedule_sha256"] != schedule_hash
                or identity["manifest_sha256"] != sha256(ROOT / "MANIFEST.sha256")
                or identity["source_lock_sha256"] != sha256(ROOT / "SOURCE_LOCK.json")
                or json.loads((cache / "jobs.json").read_text()) != jobs):
            raise ValueError("registered run identity or schedule differs")
        execution_path = destination / "EXECUTION.json"
        execution = json.loads(execution_path.read_text()) if execution_path.exists() else None
        summary = persist_aggregates(destination, cases, load_records(cache, jobs), identity, execution)
        write_results_manifest(destination)
        print(json.dumps(summary, sort_keys=True))
        return 0 if summary["status"] == "INTERVALS_COMPLETE_PENDING_CHAT" else 2

    destination.mkdir(parents=True, exist_ok=False)
    cache.mkdir()
    identity = dict(schema="equator_shape_st_E1_E3_v1", scope_commit=SCOPE_COMMIT,
                    kernel_sha256=binhash, schedule_sha256=schedule_hash,
                    manifest_sha256=sha256(ROOT / "MANIFEST.sha256"),
                    source_lock_sha256=sha256(ROOT / "SOURCE_LOCK.json"),
                    input_sha256={"E3_BOXES_PUBLIC.jsonl": sha256(ROOT / "inputs/E3_BOXES_PUBLIC.jsonl")},
                    workers=WORKERS, angular_stages=MAXSTAGES, precision_bits=128,
                    planned_integrals=len(jobs), planned_cases=len(cases),
                    started_at=stamp(), **approvals,
                    reference_access="NOT_OPENED; identity recorded for read-only chat audit")
    atomic(destination / "identity.json", json.dumps(identity, sort_keys=True) + "\n")
    atomic(cache / "jobs.json", json.dumps(jobs, sort_keys=True) + "\n")
    atomic(destination / "cases.json", json.dumps(public_cases, sort_keys=True) + "\n")
    stop, handlers = threading.Event(), {}
    for signum in (signal.SIGTERM, signal.SIGINT):
        handlers[signum] = signal.signal(signum, lambda _s, _f: stop.set())
    started, cpu_before, self_before = time.monotonic_ns(), resource.getrusage(resource.RUSAGE_CHILDREN), time.process_time_ns()
    outcomes = {}
    try:
        with cf.ThreadPoolExecutor(max_workers=WORKERS) as pool:
            futures = {pool.submit(run_job, key, spec, cache, kernel, stop): key for key, spec in jobs.items()}
            for future in cf.as_completed(futures):
                key = futures[future]
                try:
                    outcomes[key] = future.result()
                except BaseException as error:
                    stop.set()
                    outcomes[key] = dict(args=jobs[key], job_id=key, status="MISSING_PARTIAL", stages=[],
                                         error="worker failure: " + str(error))
                    atomic(cache / (key + ".json"), json.dumps(outcomes[key], sort_keys=True) + "\n")
    finally:
        for signum, handler in handlers.items():
            signal.signal(signum, handler)
    cpu_after = resource.getrusage(resource.RUSAGE_CHILDREN)
    execution = dict(finished_at=stamp(), wall_seconds=(time.monotonic_ns() - started) / 1_000_000_000,
                     child_cpu_seconds=cpu_after.ru_utime + cpu_after.ru_stime - cpu_before.ru_utime - cpu_before.ru_stime,
                     runner_cpu_seconds=(time.process_time_ns() - self_before) / 1_000_000_000,
                     stop_requested=stop.is_set(), equivalent_seconds=None,
                     equivalent_seconds_status="NOT_APPLICABLE: E1--E3 use operator wall-clock timeout")
    atomic(destination / "EXECUTION.json", json.dumps(execution, sort_keys=True) + "\n")
    summary = persist_aggregates(destination, cases, outcomes, identity, execution)
    write_results_manifest(destination)
    print(json.dumps(summary, sort_keys=True))
    return 0 if summary["status"] == "INTERVALS_COMPLETE_PENDING_CHAT" else 2


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError) as error:
        raise SystemExit(str(error)) from error
