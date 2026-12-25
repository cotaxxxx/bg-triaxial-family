"""One-shot pilot v4. No production mode. Run only upon a NEW Judge approval."""

import argparse, datetime, json, os, platform, re, resource, signal, subprocess, sys, time
from pathlib import Path
from fractions import Fraction as F
from geometry import HOME_DIR, manifest, jobs, jobid, selection
from run import clocks, remain, run_job, MODES, BAD, file_hash, fixed_inputs, write_json

BASE = "27e9392ebcee4d80f70731ec3bde06d393456b93"
SCOPE = "a19056bdde371b0fcb35c73b3095ab511d17a213"
PILOT_SHA = "a50ce7a8ed36a558bcdbd271d285e396b50a9a129d8770918357e87c61a400b8"


def frozen(expected):
    path = HOME_DIR / "FROZEN.sha256"
    if file_hash(path) != expected:
        raise ValueError("FROZEN.sha256 external hash mismatch")
    signed = {}
    for row in path.read_text().splitlines():
        h, rel = row.split("  ", 1)
        if rel in signed or Path(rel).is_absolute() or ".." in Path(rel).parts:
            raise ValueError("bad frozen path")
        signed[rel] = h
        if file_hash(HOME_DIR / rel) != h:
            raise ValueError("frozen mismatch " + rel)
    actual = {
        p.relative_to(HOME_DIR).as_posix()
        for p in HOME_DIR.rglob("*")
        if p.is_file()
        and p.relative_to(HOME_DIR).parts[0] not in ("build", "__pycache__")
        and p != path
    }
    if actual != set(signed):
        raise ValueError("frozen inventory mismatch")
    if file_hash(HOME_DIR / "inputs/pilot.json") != PILOT_SHA:
        raise ValueError("pilot bytes")
    if json.loads((HOME_DIR / "inputs/pilot.json").read_text()) != json.loads(
        json.dumps(manifest("pilot"))
    ):
        raise ValueError("pilot selection mismatch")
    if json.loads((HOME_DIR / "inputs/ranks.json").read_text()) != json.loads(
        json.dumps(selection()[2])
    ):
        raise ValueError("rank log mismatch")


def stable(x):
    # Every interval and every deterministic metadata field, not the CPU clocks.
    if isinstance(x, dict):
        return {k: stable(v) for k, v in x.items() if not k.endswith("cpu_s")}
    if isinstance(x, list):
        return [stable(v) for v in x]
    return x


def reproduce(out, start):
    out.mkdir()
    records = []
    for b in json.loads((HOME_DIR / "reference/boxes.json").read_text()):
        c, w = remain(start, MODES["main"][2:])
        c = min(c, 24)
        w = min(w, 60)
        if min(c, w) <= 0:
            break
        args = [str(HOME_DIR / "build/entry"), str(b["root"][0]), "10", *b["box"]]
        tc = clocks()

        def cap():
            signal.setitimer(signal.ITIMER_PROF, c)
            resource.setrlimit(resource.RLIMIT_AS, (4 * 1024**3, 4 * 1024**3))

        rc = None
        stdout = ""
        stderr = ""
        ok = False
        try:
            p = subprocess.run(
                args,
                capture_output=True,
                text=True,
                timeout=w,
                preexec_fn=cap,
                env=dict(os.environ, ENTRY_CPU_LIMIT=str(c), ENTRY_WALL_LIMIT=str(w)),
            )
            rc = p.returncode
            stdout = p.stdout
            stderr = p.stderr
            orig = json.loads(
                (HOME_DIR / "reference" / (b["id"] + "_q10.stdout.jsonl")).read_text()
            )
            ok = rc == 0 and stable(json.loads(stdout)) == stable(orig)
        except subprocess.TimeoutExpired as e:
            stdout = (
                (e.stdout or b"").decode("utf8", "replace")
                if isinstance(e.stdout, bytes)
                else (e.stdout or "")
            )
            stderr = (
                (e.stderr or b"").decode("utf8", "replace")
                if isinstance(e.stderr, bytes)
                else (e.stderr or "")
            )
        except (ValueError, TypeError):
            pass
        (out / (b["id"] + ".stdout.jsonl")).write_text(stdout)
        (out / (b["id"] + ".stderr.txt")).write_text(stderr)
        row = dict(
            id=b["id"], rc=rc, exact=ok, seconds=[y - x for x, y in zip(tc, clocks())]
        )
        records.append(row)
        print("REPRODUCE", b["id"], ok, flush=True)
        if not ok:
            break
    good = len(records) == 8 and all(x["exact"] for x in records)
    write_json(out / "summary.json", dict(exact_match=good, records=records))
    return good


def seal(folder, name="RESULT_SHA256SUMS"):
    with (folder / name).open("x") as fp:
        for p in sorted(folder.rglob("*")):
            if p.is_file() and p != folder / name:
                fp.write(file_hash(p) + "  " + p.relative_to(folder).as_posix() + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    ap.add_argument("--execution-approval", required=True)
    ap.add_argument("--bundle-commit", required=True)
    ap.add_argument("--frozen-sha256", required=True)
    a = ap.parse_args()
    if not all(
        re.fullmatch("[0-9a-f]{40}", v) for v in (a.execution_approval, a.bundle_commit)
    ) or a.execution_approval in (BASE, SCOPE, a.bundle_commit):
        ap.error("separate NEW Judge execution approval commit required")
    if not re.fullmatch("[0-9a-f]{64}", a.frozen_sha256):
        ap.error("external frozen hash")
    if sys.platform != "linux":
        ap.error("Linux CPU and RSS accounting required")
    if a.out.resolve().is_relative_to(HOME_DIR):
        ap.error("output must be outside bundle")
    resource.setrlimit(resource.RLIMIT_AS, (4 * 1024**3, 4 * 1024**3))
    start = clocks()
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    journal = {
        "grade": "DIAGNOSTIC_ONLY",
        "approval": a.execution_approval,
        "bundle_commit": a.bundle_commit,
        "frozen_sha256": a.frozen_sha256,
        "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "state": "STARTED",
    }
    write_json(out / "START.json", journal)
    try:
        frozen(a.frozen_sha256)
        subprocess.run(
            ["sh", str(HOME_DIR / "build.sh")],
            check=True,
            timeout=min(300, remain(start, MODES["pilot"][2:])[1]),
        )
        import shutil

        shutil.copytree(HOME_DIR / "build", out / "build")
        # The eight-box numerical reproductions precede any pilot evaluation.
        if not reproduce(out / "reproduction", start):
            journal["state"] = "REPRODUCTION_MISMATCH"
            return 1
        result = out / "result"
        result.mkdir()
        identity = dict(
            mode="pilot",
            inputs=fixed_inputs(),
            kernel=file_hash(HOME_DIR / "build/axis"),
            c1_kernel=file_hash(HOME_DIR / "build/entry"),
            system=platform.uname()._asdict(),
            python=sys.version,
            arithmetic=(HOME_DIR / "build/version.txt").read_text(),
            build={p.name: file_hash(p) for p in (HOME_DIR / "build").iterdir()},
            approval=a.execution_approval,
            implementation_approval=SCOPE,
            bundle_commit=a.bundle_commit,
            frozen_sha256=a.frozen_sha256,
            grade="DIAGNOSTIC_ONLY",
            worker_count=1,
            limits=MODES["pilot"],
            reproduction=file_hash(out / "reproduction/summary.json"),
        )
        write_json(result / "environment.json", identity)
        ident = file_hash(result / "environment.json")
        records = {}
        state = "finished"
        for root, kind, b in jobs("pilot"):
            if min(remain(start, MODES["pilot"][2:])) <= 0:
                state = "BUDGET"
                break
            res = run_job(root, kind, b, "pilot", result, start, ident)
            records[jobid(root, kind)] = res
            print(
                "PILOT", jobid(root, kind), res["statuses"], res["seconds"], flush=True
            )
            if set(res["statuses"]) & BAD:
                state = "stopped"
                break
        write_json(
            result / "run.json",
            dict(
                state=state,
                jobs=records,
                seconds=[y - x for x, y in zip(start, clocks())],
            ),
        )
        seal(result)
        # Exact rational structural verifier and summary, counted in overall budget.
        for script, args in (
            ("check.py", ["pilot", str(result), str(out / "verification.json")]),
            ("summarize.py", [str(result), str(out / "summary.json")]),
        ):
            c, w = remain(start, MODES["pilot"][2:])
            if min(c, w) <= 0:
                journal["state"] = "BUDGET_BEFORE_REPLAY"
                return 1

            def cap():
                signal.setitimer(signal.ITIMER_PROF, c)
                resource.setrlimit(resource.RLIMIT_AS, (4 * 1024**3, 4 * 1024**3))

            before = clocks()
            p = subprocess.run(
                [sys.executable, "-B", str(HOME_DIR / script), *args],
                timeout=w,
                preexec_fn=cap,
            )
            journal[script + "_seconds"] = [y - x for x, y in zip(before, clocks())]
            if p.returncode:
                journal["state"] = "REPLAY_OR_SUMMARY_FAILED"
                return 1
        journal["state"] = state
        return int(state != "finished")
    except (Exception, KeyboardInterrupt) as e:
        journal.update(state="STOPPED", reason=repr(e))
        return 1
    finally:
        journal["seconds"] = [y - x for x, y in zip(start, clocks())]
        journal["ended_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        write_json(out / "END.json", journal)
        seal(out, "CAMPAIGN_SHA256SUMS")


if __name__ == "__main__":
    raise SystemExit("Use the combined main_run.py after approval")
