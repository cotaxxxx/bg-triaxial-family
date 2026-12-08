#!/usr/bin/env python3
"""Once-only operator orchestration for the approved shape s,t E4 run.
No numerical/source settings are changed. The runner's internal per-case budget
is the sole time limit. A stop signal is relayed only to the E4 parent process.
"""
import datetime
import hashlib
import json
import os
import pathlib
import resource
import signal
import subprocess
import sys
import time

ROOT = pathlib.Path("/home/daybreak/SHAPE_ST_E4_20261208_7831894")
BUNDLE = ROOT / "EQUATOR_SHAPE_ST_IMPLEMENTATION"
BENCH = ROOT / "bench"
OUTPUT = ROOT / "e4_output"
V60_WORKDIR = ROOT / "reference_bundle/V60_PC_BUNDLE/v60"
V60_PYTHON = "/home/daybreak/v60env/bin/python"
HELPER = ROOT / "bench_receipt_record.py"
REFERENCE = ROOT / "reference_record/bench_here.jsonl"
HELPER_SHA = "59f15b8c7f380c8cb47a0c8ea7e4fcd22ffdafe78ee805923ab993e4a4cf2833"
REFERENCE_SHA = "b6f56628fde1adfbbc2939d87f2b1e723120872ce04fa37b2824e8a95adfedd6"
PREVIOUS = "5ea35bb34e65878737ed0063ea13e6051066d204"
BUNDLE_COMMIT = "d0fe2b85ee229d3901efc57a694f52ccba3f5e3c"
APPROVALS = {
    "bundle_audit": "1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81",
    "judge_e1_e3_approval": "c01e681a93661fd713161e408bb6625cb15b6932",
    "e1_e3_result_audit": "28442f5c1ccc9726652e0bc0071ff4fc27c01dbd",
    "judge_e4_execution_approval": "7831894a6afeb052c4c9a111c85d7b6858011687",
}
steps = []
signal_records = []
current = None
current_stage = None
stop_requested = False
term_relayed = False


def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_new_json(path, value):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, sort_keys=True, indent=2)
        stream.write("\n")


def emit(**row):
    row = {"utc": stamp(), **row}
    line = json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n"
    with (ROOT / "OPERATOR_EVENTS.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(line)
    print(line, end="", flush=True)


class Stop(Exception):
    pass


def relay_term():
    global term_relayed
    if (current is not None and current_stage == "E4_RUN"
            and not term_relayed and current.poll() is None):
        term_relayed = True
        current.send_signal(signal.SIGTERM)
        emit(stage="SIGNAL", event="TERM_RELAYED_TO_E4_PARENT", pid=current.pid)


def on_signal(signum, _frame):
    global stop_requested
    stop_requested = True
    signal_records.append({"utc": stamp(), "signal": signum,
                           "stage": current_stage,
                           "pid": None if current is None else current.pid})
    emit(stage="SIGNAL", event="OPERATOR_STOP_REQUESTED", signal=signum,
         active_stage=current_stage,
         action="relay to E4 parent only; otherwise await current step")
    try:
        relay_term()
    except ProcessLookupError:
        pass


def skipped(spec, reason):
    name, argv, cwd, logfile = spec
    now = stamp()
    if not logfile.exists():
        with logfile.open("x", encoding="utf-8") as stream:
            stream.write("NOT_RUN: " + reason + "\n")
    row = dict(stage=name, argv=argv, cwd=str(cwd),
               log=str(logfile.relative_to(ROOT)), status="NOT_RUN", reason=reason,
               started_utc=now, finished_utc=now, pid=None, pgid=None,
               returncode=None, wall_seconds=0, child_cpu_seconds=0)
    steps.append(row)
    emit(stage=name, event="NOT_RUN", reason=reason)


def execute(spec, allow_after_stop=False):
    global current, current_stage
    name, argv, cwd, logfile = spec
    if stop_requested and not allow_after_stop:
        raise Stop("operator stop requested before " + name)
    row = dict(stage=name, argv=argv, cwd=str(cwd),
               log=str(logfile.relative_to(ROOT)), started_utc=stamp(),
               status="STARTED", returncode=None, pid=None, pgid=None)
    steps.append(row)
    before = time.monotonic()
    cpu = resource.getrusage(resource.RUSAGE_CHILDREN)
    current_stage = name
    emit(stage=name, event="START", argv=argv, cwd=str(cwd), log=row["log"])
    try:
        with logfile.open("xb") as stream:
            current = subprocess.Popen(
                argv, cwd=cwd, env=ENV, stdin=subprocess.DEVNULL,
                stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)
            row.update(pid=current.pid, pgid=current.pid)
            emit(stage=name, event="PID", pid=current.pid, pgid=current.pid)
            if stop_requested:
                relay_term()
            row["returncode"] = current.wait()
            row["status"] = "FINISHED"
        return row["returncode"]
    except (OSError, ValueError) as exc:
        row.update(status="ERROR", error=type(exc).__name__ + ": " + str(exc))
        raise
    finally:
        # Signals do not raise out of wait(): the E4 parent is allowed to save.
        # No process-group kill, new timeout, restart, or budget adjustment.
        after = resource.getrusage(resource.RUSAGE_CHILDREN)
        row.update(finished_utc=stamp(), wall_seconds=time.monotonic() - before,
                   child_cpu_seconds=after.ru_utime + after.ru_stime
                   - cpu.ru_utime - cpu.ru_stime)
        emit(stage=name, event="FINISH", returncode=row["returncode"],
             status=row["status"], wall_seconds=row["wall_seconds"],
             child_cpu_seconds=row["child_cpu_seconds"])
        current = None
        current_stage = None


ENV = os.environ.copy()
ENV.update(
    SHAPE_BUNDLE_AUDIT=APPROVALS["bundle_audit"],
    SHAPE_E123_APPROVAL=APPROVALS["judge_e1_e3_approval"],
    SHAPE_E123_RESULT_AUDIT=APPROVALS["e1_e3_result_audit"],
    SHAPE_E4_APPROVAL=APPROVALS["judge_e4_execution_approval"],
)
PRE_STEPS = [
    ("MANIFEST", ["sha256sum", "-c", "MANIFEST.sha256"], BUNDLE, ROOT / "MANIFEST_CHECK.log"),
    ("CHECK_INPUTS", ["python3", "-B", "src/run_e4.py", "--check-inputs"], BUNDLE, ROOT / "INPUT_CHECK.log"),
    ("BUILD", ["bash", "build.sh"], BUNDLE, ROOT / "BUILD.log"),
    ("BENCH_CAPTURE", ["python3", "-B", "src/bench_e4.py", "capture",
                      "--cwd", str(V60_WORKDIR), str(BENCH), "--",
                      V60_PYTHON, "-B", str(V60_WORKDIR / "bench_v60.py")],
     BUNDLE, ROOT / "BENCH_CAPTURE.log"),
    ("BENCH_RECEIPT", ["python3", "-B", str(HELPER),
                      "--bench-directory", str(BENCH),
                      "--reference-record", str(REFERENCE), "--operator", "Astra"],
     BUNDLE, ROOT / "BENCH_RECEIPT.log"),
    ("BENCH_BUDGET", ["python3", "-B", "src/bench_e4.py", "budget", str(BENCH)],
     BUNDLE, ROOT / "BENCH_BUDGET.log"),
]
MAIN_STEP = (
    "E4_RUN", ["python3", "-B", "src/run_e4.py",
               "--bench", str(BENCH), "--output", str(OUTPUT),
               "--bundle-audit", APPROVALS["bundle_audit"],
               "--judge-e1-e3-approval", APPROVALS["judge_e1_e3_approval"],
               "--e1-e3-audit", APPROVALS["e1_e3_result_audit"],
               "--judge-execution-approval", APPROVALS["judge_e4_execution_approval"]],
    BUNDLE, BUNDLE / "E4_RUN.log",
)
POST_STEPS = [
    ("E4_CHECK", ["python3", "-B", "src/check_e4.py", str(OUTPUT)], BUNDLE, ROOT / "E4_CHECK.log"),
    ("E4_RESULT_HASH_CHECK", ["sha256sum", "-c", "RESULT_SHA256SUMS.txt"],
     OUTPUT, ROOT / "E4_RESULT_HASH_CHECK.log"),
]


def main():
    if not ROOT.is_dir() or not BUNDLE.is_dir():
        raise SystemExit("STOP: prepared root/bundle is absent")
    if (ROOT / "OPERATOR_RESULT.json").exists():
        raise SystemExit("STOP: an operator result already exists")
    started_at = stamp()
    write_new_json(ROOT / "RUN_STARTED.json", {
        "started_utc": started_at, "pid": os.getpid(), "single_execution_latch": True,
        "approvals": APPROVALS, "bundle_commit": BUNDLE_COMMIT,
        "previous_primary_result_commit": PREVIOUS,
    })
    before = time.monotonic()
    for number in (signal.SIGTERM, signal.SIGINT):
        signal.signal(number, on_signal)
    problems = []
    native_statuses = []
    main_launched = False
    try:
        if any(path.exists() for path in (BUNDLE / "build", BENCH, OUTPUT)):
            raise Stop("build, bench, or E4 output already exists; no reuse permitted")
        if sha(HELPER) != HELPER_SHA or sha(REFERENCE) != REFERENCE_SHA:
            raise Stop("receipt helper or fixed reference identity differs")
        emit(stage="IDENTITY", bundle_commit=BUNDLE_COMMIT,
             approvals=APPROVALS, previous_primary_result_commit=PREVIOUS,
             receipt_helper_sha256=sha(HELPER), reference_record_sha256=sha(REFERENCE))
        for spec in PRE_STEPS:
            rc = execute(spec)
            if rc != 0:
                raise Stop(spec[0] + " exited " + str(rc))
            if stop_requested:
                raise Stop("operator stop requested during " + spec[0])
        rc = execute(MAIN_STEP)
        if rc != 0:
            problems.append("E4_RUN exited " + str(rc))
    except (Stop, OSError, ValueError) as exc:
        problems.append(type(exc).__name__ + ": " + str(exc))
        emit(stage="STOP", status="PARTIAL", reason=problems[-1])
    finally:
        main_launched = any(row["stage"] == "E4_RUN" and row["pid"] is not None for row in steps)
        if main_launched:
            for spec in POST_STEPS:
                required = [OUTPUT / "RESULT_SHA256SUMS.txt"]
                if spec[0] == "E4_CHECK":
                    required.append(OUTPUT / "SUMMARY.json")
                if not all(path.is_file() for path in required):
                    reason = "required saved files unavailable"
                    skipped(spec, reason)
                    problems.append(spec[0] + ": " + reason)
                    continue
                try:
                    rc = execute(spec, allow_after_stop=True)
                    if rc != 0:
                        problems.append(spec[0] + " exited " + str(rc))
                except (OSError, ValueError) as exc:
                    problems.append(spec[0] + ": " + type(exc).__name__ + ": " + str(exc))
        for spec in [*PRE_STEPS, MAIN_STEP, *POST_STEPS]:
            if not any(row["stage"] == spec[0] for row in steps):
                skipped(spec, "prior stage stopped; no retry")
        if stop_requested:
            problems.append("operator stop signal received")
        if (OUTPUT / "SUMMARY.json").is_file():
            try:
                summary = json.loads((OUTPUT / "SUMMARY.json").read_text())
                native_statuses = [{"id": row.get("id"), "status": row.get("status")}
                                   for row in summary.get("cases", [])]
                native_statuses.extend(summary.get("workers_without_summary", []))
            except (OSError, ValueError, TypeError, AttributeError) as exc:
                problems.append("saved summary metadata unavailable: " + str(exc))
        status = "PARTIAL" if problems else "COMPLETED_PENDING_CHAT"
        result = {
            "schema": "shape_st_e4_approved_pc_execution_v1",
            "status": status, "reason": "; ".join(problems) if problems else None,
            "problems": problems, "started_utc": started_at, "finished_utc": stamp(),
            "wall_seconds": time.monotonic() - before, "steps": steps,
            "approvals": APPROVALS, "bundle_audit": APPROVALS["bundle_audit"],
            "judge_e1_e3_approval": APPROVALS["judge_e1_e3_approval"],
            "e1_e3_result_audit": APPROVALS["e1_e3_result_audit"],
            "judge_execution_approval": APPROVALS["judge_e4_execution_approval"],
            "bundle_commit": BUNDLE_COMMIT,
            "previous_primary_result_commit": PREVIOUS,
            "bench_directory": str(BENCH), "result_directory": str(OUTPUT),
            "receipt_helper_sha256": HELPER_SHA, "reference_record_sha256": REFERENCE_SHA,
            "signals": signal_records, "e4_term_relayed": term_relayed,
            "e4_native_case_statuses": native_statuses,
            "main_launched": main_launched, "reexecution": False,
            "added_time_or_memory_limits": False, "scientific_judgment": "PENDING_CHAT",
        }
        write_new_json(ROOT / "OPERATOR_RESULT.json", result)
        emit(stage="OPERATOR_FINISHED", status=status, reason=result["reason"],
             wall_seconds=result["wall_seconds"])
    return 0 if status == "COMPLETED_PENDING_CHAT" else 2


if __name__ == "__main__":
    raise SystemExit(main())

