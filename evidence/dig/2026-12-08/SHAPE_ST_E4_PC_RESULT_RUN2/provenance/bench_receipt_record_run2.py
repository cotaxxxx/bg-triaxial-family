#!/usr/bin/env python3
"""Record the RUN2-approved V60 bit comparison and create one new E4 receipt.

This is an operator-side, standard-library-only postprocessor. It never starts
a benchmark, kernel, capture, budget conversion, or subprocess. The fixed log
format has one "sec" per worker: the elapsed total of that worker's h33 and w3
evaluations. The eight fixed 11/26 reference logs supply endpoints only; their
old times and budgets are never reused. outer_wall_ns is provenance only.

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

REFERENCE_COMMIT = "aaa101106737ebf2e178c26aa8ae8f0a1ad4df72"
REFERENCE_REPO_PATH = "evidence/dig/2026-11-26/E4_PC_RESULT/E4_RESULT/bench"
REFERENCE_FILES = {
    "capture.json": {
        "sha256": "6dd03870415f8af8347962911b6889b0de8c8dbd11e3fcd4e533f385910b8fe8",
        "git_blob": "a33de952418c12cba733286e5ef577a48e02edcc"},
    "receipt.json": {
        "sha256": "319f466224b0e99f7ebd6906fcd25b27ca309a36f3fd9e2626dbe035236b8c13",
        "git_blob": "99a1e33136106e73b74ab06c4c0a8b5a40d8054e"},
    "V60_ENDPOINT_COMPARISON.json": {
        "sha256": "0e499b3d5f1de83ac625ed5e25c2afab24bf054b0f85ae98858f90647f1f788e",
        "git_blob": "b63344f9b781de7d0fba81f2b32ca355ac17fafc"},
    "bench_1.log": {
        "sha256": "218d9dc1bdca79178369ed2927755048b545d3e1e62dfd4688ed0ce6a14e40b0",
        "git_blob": "bed438009082f081741e4625b9288cf46a071801"},
    "bench_2.log": {
        "sha256": "d49a33c020ba07ec5edc5103ca4084b57fd06848e0f9d4824ccc862aaeb16e88",
        "git_blob": "4de948f5bbb42aa4196f5d2867fa078b1fa12ed2"},
    "bench_3.log": {
        "sha256": "e35a635533f4da06cccc006cf355f259066e3e05183fdc1ee2d02bcf56583de0",
        "git_blob": "892e2f6f1c149b79a968e35233787661f698873e"},
    "bench_4.log": {
        "sha256": "62d0b91f7cd10206e0712a591e5ff7c49159b6f47797c724d6f1deb871842ae7",
        "git_blob": "5e585c362212197fd9819d32367750a8ad483873"},
    "bench_5.log": {
        "sha256": "3e09e3eb0c75dd55228364f62eaad68cc4e0053e8c70d0a9206f6b12baba16ab",
        "git_blob": "615d02f5543cc228254c519fb35f35b9fc21b4f6"},
    "bench_6.log": {
        "sha256": "22adc227bcf17e03b5c07fc2485998c66d93b59fca2e94460b47758c65b4d0d1",
        "git_blob": "b927e3e92d7efc6715e58174c16f0bf784aa8b6b"},
    "bench_7.log": {
        "sha256": "a949b4476229d882132d77bbd26054e1a67faa496b9606042e30ebdda22e2021",
        "git_blob": "81e90512fc0507532cc0ddd07accd8422e193be1"},
    "bench_8.log": {
        "sha256": "1ab5c659afba199cd56e6e7d1c4eb52f94505042f143e814cdb19fc11c17eebb",
        "git_blob": "9d12c32fbc96c7851697aef1d47973b40cfcd99e"},
}
REFERENCE_PYTHON = "/home/daybreak/v60env/bin/python"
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



def fixed_reference(directory, snapshots, info):
    """Read only pinned historical bench records, never implementation code."""
    data = {}
    info["files"] = {}
    for name, fixed in REFERENCE_FILES.items():
        raw = read_snapshot(directory / name, snapshots)
        found = digest(raw)
        info["files"][name] = dict(fixed, actual_sha256=found, bytes=len(raw))
        if found != fixed["sha256"]:
            raise ValueError("11/26 fixed reference SHA-256 mismatch: " + name)
        data[name] = raw
    cap = decode_json(data["capture.json"].decode("utf-8"))
    receipt = decode_json(data["receipt.json"].decode("utf-8"))
    comparison = decode_json(data["V60_ENDPOINT_COMPARISON.json"].decode("utf-8"))
    if (cap.get("workers") != WORKERS or receipt.get("workers") != WORKERS
            or receipt.get("cold_start") is not True
            or receipt.get("evaluations") != list(EVALUATIONS)):
        raise ValueError("11/26 reference capture/receipt worker metadata differs")
    caprows = cap.get("rows")
    recrows = receipt.get("rows")
    comrows = comparison.get("rows")
    for name, rows in (("capture", caprows), ("receipt", recrows),
                       ("comparison", comrows)):
        if (type(rows) is not list or len(rows) != WORKERS
                or any(type(row) is not dict or type(row.get("worker")) is not int
                       for row in rows)
                or [row["worker"] for row in rows] != list(range(1, 9))):
            raise ValueError("11/26 reference " + name + " workers are invalid")
    expected = None
    info["rows"] = []
    for index in range(WORKERS):
        worker = index + 1
        name = f"bench_{worker}.log"
        caprow = caprows[index]
        if (type(caprow.get("exit_status")) is not int
                or caprow["exit_status"] != 0 or caprow.get("log") != name
                or caprow.get("log_sha256") != REFERENCE_FILES[name]["sha256"]):
            raise ValueError("11/26 capture log identity/exit differs: " + name)
        timestamp_pair(caprow)
        bits = endpoint_bits(json_lines(data[name], 1)[0])
        if expected is None:
            expected = bits
        if bits != expected:
            raise ValueError("11/26 eight reference logs disagree in endpoint bits")
        if (comparison.get("reference_binary64_hex") != bits
                or comrows[index].get("endpoints_binary64_hex") != bits
                or comrows[index].get("checks") != {"h33": True, "w3": True}
                or recrows[index].get("same_interval_bits") != {"h33": True, "w3": True}):
            raise ValueError("11/26 comparison/receipt disagrees with log endpoint bits")
        info["rows"].append({"worker": worker, "log": name,
                             "endpoint_bits_be_hex": bits})
    info.update(reference_rows_same_bits=True, endpoint_bits_be_hex=expected,
                reference_command=cap["command"], reference_cwd=cap["cwd"],
                historical_times_or_budget_reused=False)
    return expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bench-directory", type=Path, required=True)
    parser.add_argument("--reference-directory", type=Path, required=True)
    parser.add_argument("--operator", required=True)
    args = parser.parse_args()
    directory = args.bench_directory.resolve()
    reference = args.reference_directory.resolve()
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
        "local_directory": str(reference), "expected_files": REFERENCE_FILES,
    }
    capture_info = {"path": str(directory / "capture.json")}
    if not args.operator.strip():
        errors.append("operator is empty")
    if (sys.float_info.radix, sys.float_info.mant_dig, sys.float_info.max_exp,
            struct.calcsize("d")) != (2, 53, 1024, 8):
        errors.append("runtime float format is not IEEE-754 binary64")

    try:
        expected_bits = fixed_reference(reference, snapshots, reference_info)
    except (OSError, UnicodeError, ValueError, TypeError, ArithmeticError, KeyError,
            AttributeError) as exc:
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
        if (type(command) is not list or len(command) != 5
                or any(type(item) is not str or not item for item in command)
                or command[0] != REFERENCE_PYTHON or command[1:3] != ["-I", "-B"]
                or not Path(command[3]).is_absolute()
                or not Path(command[4]).is_absolute()
                or type(capture.get("cwd")) is not str):
            raise ValueError("capture command is not the approved Python -I -B script GER2 command")
        workdir = Path(capture["cwd"]).resolve()
        if (not Path(capture["cwd"]).is_absolute()
                or Path(command[3]).resolve() != workdir / "v60/bench_v60.py"
                or Path(command[4]).resolve() != workdir / "GER2"
                or not (workdir / "GER2").is_dir()):
            raise ValueError("capture command paths/cwd differ from RUN2 approval")
        # Opaque byte identity only: this code never imports or interprets the
        # reference benchmark source or any Reader implementation.
        bench_file = Path(command[3]).resolve()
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
        "schema": "shape_st_v60_bench_reference_comparison_run2_v1",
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
            f"(11 fixed file SHA-256 identities in comparison record); "
            f"capture.json SHA-256 {capture_info['sha256']}"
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

