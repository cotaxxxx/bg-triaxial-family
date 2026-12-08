#!/usr/bin/env python3
"""Record the approved V60 bench bit comparison and create one E4 receipt.

This is an operator-side, standard-library-only postprocessor. It never starts
a benchmark, kernel, capture, budget conversion, or subprocess. The fixed log
format has one "sec" per worker: the elapsed total of that worker's h33 and w3
evaluations. The two reference lines are two old workers, not two component
times, and are never added. outer_wall_ns is retained only as provenance.

Exit 0: comparison passed and receipt.json was created exclusively.
Exit 2: a failure was recorded where possible; no success receipt is created.
Existing output artifacts are never overwritten.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import struct
import sys
from datetime import datetime, timezone
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

REFERENCE_COMMIT = "c25ba7bc2b044356896e948f6201f8ade77eb06d"
REFERENCE_REPO_PATH = (
    "evidence/chat-originals/2026-11-21/"
    "D_TRI_LAYER_I_II_READER05_V60/chat_checks/bench_here.jsonl"
)
REFERENCE_SHA256 = "b6f56628fde1adfbbc2939d87f2b1e723120872ce04fa37b2824e8a95adfedd6"
BENCH_SHA256 = "6ffbde35729af0c1facc3d357e2ef955349c7c4366aee9b3443af64622ca0a6c"
WORKERS = 8
EVALUATIONS = ("h33", "w3")
COMPARISON_NAME = "BENCH_REFERENCE_COMPARISON.json"


class JsonNumber(str):
    """An unrounded JSON number token, distinct from an ordinary JSON string."""


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("nonstandard/nonfinite JSON numeric constant: " + value)


def decode_json(text, numeric_tokens=False):
    options = {
        "object_pairs_hook": unique_object,
        "parse_constant": reject_constant,
    }
    if numeric_tokens:
        options.update(parse_float=JsonNumber, parse_int=JsonNumber)
    return json.loads(text, **options)


def encode_json(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2,
                       allow_nan=False) + "\n").encode("utf-8")


def write_new(path, value):
    """Install complete bytes without replacing either a final file or a temp."""
    data = encode_json(value)
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    os.link(temporary, path)
    temporary.unlink()
    return digest(data)


def read_snapshot(path, snapshots):
    data = path.read_bytes()
    snapshots[path] = digest(data)
    return data


def endpoint_bits(record):
    if type(record) is not dict:
        raise ValueError("benchmark row is not a JSON object")
    result = {}
    for name in EVALUATIONS:
        pair = record.get(name)
        if type(pair) is not list or len(pair) != 2:
            raise ValueError(name + " must contain exactly two JSON numbers")
        if any(type(item) is not JsonNumber for item in pair):
            raise ValueError(name + " endpoints must be JSON numbers, not strings/bools")
        # Decimal text is converted exactly as a round-trip binary64 log is
        # decoded. Comparing packed bytes also distinguishes +0.0 and -0.0.
        values = [float(token) for token in pair]
        if any(not math.isfinite(value) for value in values):
            raise ValueError(name + " endpoint conversion is nonfinite")
        if values[0] > values[1]:
            raise ValueError(name + " interval endpoints are reversed")
        result[name] = [struct.pack(">d", value).hex() for value in values]
    return result


def finite_decimal(value):
    """Exact Fraction -> finite decimal string, without Decimal context rounding."""
    numerator, denominator = value.numerator, value.denominator
    twos = fives = 0
    while denominator % 2 == 0:
        twos += 1
        denominator //= 2
    while denominator % 5 == 0:
        fives += 1
        denominator //= 5
    if denominator != 1:
        raise ValueError("elapsed time has a nonterminating decimal expansion")
    scale = max(twos, fives)
    scaled = abs(numerator) * 2 ** (scale - twos) * 5 ** (scale - fives)
    digits = str(scaled)
    if scale:
        digits = digits.rjust(scale + 1, "0")
        digits = (digits[:-scale] + "." + digits[-scale:]).rstrip("0").rstrip(".")
    return ("-" if numerator < 0 else "") + digits


def timing_string(record):
    token = record.get("sec")
    if type(token) is not JsonNumber:
        raise ValueError("sec must be a JSON number for the two-evaluation total")
    decimal = Decimal(token)
    if not decimal.is_finite():
        raise ValueError("sec is nonfinite")
    seconds = Fraction(decimal)
    if seconds <= 0:
        raise ValueError("sec is not positive")
    return finite_decimal(seconds), str(token), str(seconds)


def json_lines(data, count):
    lines = [line for line in data.decode("utf-8").splitlines() if line.strip()]
    if len(lines) != count:
        raise ValueError(f"expected {count} nonempty JSON line(s), got {len(lines)}")
    return [decode_json(line, numeric_tokens=True) for line in lines]


def timestamp_pair(row):
    timestamps = []
    for key in ("started_utc", "ended_utc"):
        value = row.get(key)
        if type(value) is not str:
            raise ValueError("missing capture timestamp: " + key)
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None or parsed.utcoffset() is None:
            raise ValueError("capture timestamp lacks an offset: " + key)
        timestamps.append(parsed)
    if timestamps[1] < timestamps[0]:
        raise ValueError("capture timestamps are reversed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bench-directory", type=Path, required=True)
    parser.add_argument("--reference-record", type=Path, required=True)
    parser.add_argument("--operator", required=True)
    args = parser.parse_args()
    directory = args.bench_directory.resolve()
    reference = args.reference_record.resolve()
    comparison_path = directory / COMPARISON_NAME
    receipt_path = directory / "receipt.json"
    if not directory.is_dir():
        parser.error("bench directory does not exist; nothing has been started")
    for path in (comparison_path, receipt_path):
        if path.exists() or path.is_symlink() or path.with_name(path.name + ".tmp").exists():
            print(json.dumps({"status": "REFUSED_EXISTING_ARTIFACT", "path": str(path),
                              "receipt_created": False}), file=sys.stderr)
            return 2

    started = utc_now()
    errors = []
    snapshots = {}
    rows = []
    receipt_rows = []
    expected_bits = None
    capture = None
    reference_info = {
        "commit": REFERENCE_COMMIT, "repository_path": REFERENCE_REPO_PATH,
        "local_path": str(reference), "expected_sha256": REFERENCE_SHA256,
    }
    capture_info = {"path": str(directory / "capture.json")}
    if not args.operator.strip():
        errors.append("operator is empty")
    if (sys.float_info.radix, sys.float_info.mant_dig, sys.float_info.max_exp,
            struct.calcsize("d")) != (2, 53, 1024, 8):
        errors.append("runtime float format is not IEEE-754 binary64")

    try:
        raw = read_snapshot(reference, snapshots)
        reference_info["actual_sha256"] = digest(raw)
        reference_info["bytes"] = len(raw)
        if digest(raw) != REFERENCE_SHA256:
            raise ValueError("fixed reference SHA-256 mismatch")
        reference_rows = json_lines(raw, 2)
        reference_bits = [endpoint_bits(row) for row in reference_rows]
        if reference_bits[0] != reference_bits[1]:
            raise ValueError("the two fixed reference rows disagree in binary64 bits")
        expected_bits = reference_bits[0]
        reference_info.update(rows=2, reference_rows_same_bits=True,
                              endpoint_bits_be_hex=expected_bits)
    except (OSError, UnicodeError, ValueError, TypeError, ArithmeticError) as exc:
        errors.append("reference: " + str(exc))

    try:
        raw = read_snapshot(directory / "capture.json", snapshots)
        capture_info["sha256"] = digest(raw)
        capture = decode_json(raw.decode("utf-8"))
        if type(capture) is not dict:
            raise ValueError("capture must be a JSON object")
        if capture.get("host") != platform.node() or not platform.node():
            raise ValueError("capture host differs from the current host")
        if type(capture.get("workers")) is not int or capture["workers"] != WORKERS:
            raise ValueError("capture does not have eight workers")
        affinity = sorted(os.sched_getaffinity(0))
        if (type(capture.get("cpu_affinity")) is not list
                or any(type(x) is not int for x in capture["cpu_affinity"])
                or capture["cpu_affinity"] != affinity):
            raise ValueError("capture CPU affinity differs from the current affinity")
        captured_rows = capture.get("rows")
        if (type(captured_rows) is not list or len(captured_rows) != WORKERS
                or any(type(row) is not dict or type(row.get("worker")) is not int
                       for row in captured_rows)
                or [row["worker"] for row in captured_rows] != list(range(1, 9))):
            raise ValueError("capture rows must be eight distinct workers in order")
        command = capture.get("command")
        if (type(command) is not list or len(command) != 3
                or any(type(item) is not str or not item for item in command)
                or command[1] != "-B" or Path(command[2]).name != "bench_v60.py"
                or not Path(command[2]).is_absolute()
                or type(capture.get("cwd")) is not str
                or Path(capture["cwd"]).resolve() != Path(command[2]).resolve().parent):
            raise ValueError("capture command is not the approved direct Python -B bench command")
        # Opaque byte identity only: this code never imports or interprets the
        # reference benchmark source or any Reader implementation.
        bench_file = Path(command[2]).resolve()
        bench_bytes = read_snapshot(bench_file, snapshots)
        capture_info.update(command=command, cwd=capture["cwd"],
                            host=capture["host"], cpu_affinity=affinity,
                            benchmark_path=str(bench_file),
                            benchmark_sha256=digest(bench_bytes))
        if digest(bench_bytes) != BENCH_SHA256:
            raise ValueError("fixed benchmark source SHA-256 mismatch")
    except (OSError, UnicodeError, ValueError, TypeError, AttributeError) as exc:
        errors.append("capture: " + str(exc))
        capture = None

    if capture is not None:
        for captured in capture["rows"]:
            worker = captured["worker"]
            captured_outer = captured.get("outer_wall_ns")
            row = {"worker": worker, "errors": [],
                   "outer_wall_ns_not_used_for_calibration": (
                       captured_outer if type(captured_outer) is int else None),
                   "outer_wall_ns_capture_repr": repr(captured_outer)}
            rows.append(row)
            try:
                if (type(captured.get("exit_status")) is not int
                        or captured["exit_status"] != 0):
                    raise ValueError("capture subprocess exit status is not zero")
                log_name = f"bench_{worker}.log"
                if captured.get("log") != log_name:
                    raise ValueError("capture log filename differs from the worker ID")
                timestamp_pair(captured)
                outer = captured.get("outer_wall_ns")
                if type(outer) is not int or outer < 0:
                    raise ValueError("capture outer_wall_ns is missing or invalid")
                raw = read_snapshot(directory / log_name, snapshots)
                row.update(log=log_name, log_sha256=digest(raw),
                           started_utc=captured["started_utc"],
                           ended_utc=captured["ended_utc"])
                if captured.get("log_sha256") != digest(raw):
                    raise ValueError("captured log SHA-256 mismatch")
                record = json_lines(raw, 1)[0]
                actual_bits = endpoint_bits(record)
                row["endpoint_bits_be_hex"] = actual_bits
                if expected_bits is None:
                    raise ValueError("fixed reference was not validated")
                same = {name: actual_bits[name] == expected_bits[name]
                        for name in EVALUATIONS}
                row["same_interval_bits"] = same
                if not all(same.values()):
                    raise ValueError("h33/w3 endpoint bits differ from the fixed reference")
                seconds, token, exact_fraction = timing_string(record)
                row.update(sec_json_token=token, v60_seconds=seconds,
                           exact_seconds_fraction=exact_fraction,
                           timing_source="single sec field: h33+w3 evaluation total")
                receipt_rows.append({"worker": worker, "v60_seconds": seconds,
                                     "same_interval_bits": same})
            except (OSError, UnicodeError, ValueError, TypeError, ArithmeticError) as exc:
                row["errors"].append(str(exc))
                errors.append(f"worker {worker}: {exc}")

    # Reject modification between the initial snapshots and artifact creation.
    for path, original_hash in snapshots.items():
        try:
            if digest(path.read_bytes()) != original_hash:
                errors.append("input changed during comparison: " + str(path))
        except OSError as exc:
            errors.append("input became unavailable during comparison: " + str(path) + ": " + str(exc))
    if len(receipt_rows) != WORKERS:
        errors.append(f"only {len(receipt_rows)} of eight worker rows passed")
    comparison = {
        "schema": "shape_st_v60_bench_reference_comparison_v1",
        "status": "MATCH" if not errors else "FAILED",
        "operator": args.operator.strip(),
        "started_utc": started, "finished_utc": utc_now(),
        "reference": reference_info, "capture": capture_info,
        "workers": WORKERS, "rows": rows, "errors": errors,
        "endpoint_method": "JSON number token -> IEEE-754 binary64 -> big-endian 8-byte comparison; signed zero distinguished",
        "time_method": "each worker's one sec field is the two-evaluation total; Decimal/Fraction conversion without rounding; no sum across workers or reference rows",
        "outer_wall_ns_used_for_calibration": False,
        "cold_start_basis": "approved capture launches eight fresh direct Python processes; fixed bench source bytes verified",
        "receipt_policy": "create receipt.json exclusively only after all eight rows and input identities pass",
        "subprocesses_or_numerical_jobs_started": False,
    }
    try:
        comparison_sha = write_new(comparison_path, comparison)
    except OSError as exc:
        print(json.dumps({"status": "COMPARISON_WRITE_FAILED", "error": str(exc),
                          "receipt_created": False}), file=sys.stderr)
        return 2
    if errors:
        print(json.dumps({"status": "FAILED", "comparison": str(comparison_path),
                          "comparison_sha256": comparison_sha, "errors": errors,
                          "receipt_created": False}), file=sys.stderr)
        return 2

    receipt = {
        "host": capture["host"], "operator": args.operator.strip(),
        "workers": WORKERS, "cold_start": True, "evaluations": list(EVALUATIONS),
        "comparison_record": (
            f"{COMPARISON_NAME} SHA-256 {comparison_sha}; "
            f"fixed reference {REFERENCE_COMMIT}:{REFERENCE_REPO_PATH} "
            f"SHA-256 {REFERENCE_SHA256}; capture.json SHA-256 {capture_info['sha256']}"
        ),
        "rows": receipt_rows,
    }
    try:
        receipt_sha = write_new(receipt_path, receipt)
    except OSError as exc:
        print(json.dumps({"status": "RECEIPT_WRITE_FAILED", "error": str(exc),
                          "comparison_sha256": comparison_sha,
                          "receipt_created": False}), file=sys.stderr)
        return 2
    print(json.dumps({"status": "RECEIPT_CREATED", "workers": WORKERS,
                      "comparison": str(comparison_path),
                      "comparison_sha256": comparison_sha,
                      "receipt": str(receipt_path), "receipt_sha256": receipt_sha,
                      "v60_seconds": [row["v60_seconds"] for row in receipt_rows],
                      "receipt_created": True}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

