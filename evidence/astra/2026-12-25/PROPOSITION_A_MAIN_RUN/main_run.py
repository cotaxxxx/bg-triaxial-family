"""Single serial production supervisor. Separate execution ruling required."""

from routes import *
from coverage_report import collect, unstarted, write_reports
import argparse, re, resource, subprocess, platform, shutil, tempfile
from datetime import datetime, timezone


def now():
    return datetime.now(timezone.utc).isoformat()


def inventory():
    return sorted(
        p
        for p in HOME.rglob("*")
        if p.is_file()
        and p != HOME / "FROZEN.sha256"
        and "build" not in p.relative_to(HOME).parts
        and "__pycache__" not in p.relative_to(HOME).parts
    )


def freeze(pin):
    m = HOME / "FROZEN.sha256"
    require(
        digest(m) == pin
        and m.read_text()
        == "".join(
            digest(p) + "  " + str(p.relative_to(HOME)) + "\n" for p in inventory()
        ),
        "frozen inventory",
    )
    require(
        json.loads((HOME / "jobs.json").read_text()) == list(map(list, UNITS)),
        "job plan",
    )
    for part, h in [
        ("centre", "a2a2e5be4034367d96eed5a11630ea89ed91ee6039ef7eda7fa41f133808cdf2"),
        ("outer", "e6fc52c778c92cb524be8666a557ac92209c25f1f52a507644de09df5a2c4956"),
    ]:
        base = HOME / part
        old = base / "AUDITED.sha256"
        require(digest(old) == h, "audit manifest")
        for line in old.read_text().splitlines():
            sha, name = line.split("  ", 1)
            if name.startswith(("src/", "reference/", "inputs/")) or name in (
                "build.sh",
                "plan.py",
                "polynomial.py",
                "geometry.py",
                "policy.py",
            ):
                require(digest(base / name) == sha, "kernel drift " + name)


def build(out):
    for side in ("centre", "outer"):
        subprocess.run(["sh", HOME / side / "build.sh"], check=True, timeout=300)
        shutil.copytree(HOME / side / "build", out / "build" / side)
    return {
        str(p.relative_to(out)): digest(p)
        for p in (out / "build").rglob("*")
        if p.is_file()
    }


def seal(out):
    entries = sorted(p for p in out.rglob("*") if p.is_file())
    with (out / "SHA256SUMS").open("x") as fp:
        for p in entries:
            print(digest(p) + "  " + str(p.relative_to(out)), file=fp)


def log(fp, obj):
    print(run.dump(obj), file=fp, flush=True)
    os.fsync(fp.fileno())


def process(out, start, identity, records):
    folder = out / "ledgers"
    folder.mkdir()
    with (out / "journal.jsonl").open("x") as fp:
        for x in UNITS:
            if min(run.remain(start, LIMITS[2:])) <= 0:
                return "GLOBAL_BUDGET"
            log(fp, dict(event="start", unit=x, at=now(), elapsed=c6.elapsed(start)))
            tick = c6.clocks()
            issued = task(x, folder, start, identity)
            cost = c6.elapsed(tick)
            file = folder / basename(x)
            with file.open("rb") as fd:
                os.fsync(fd.fileno())
            # A corrupt/incomplete journal cannot authorize any coverage.
            end, rows = collect(x, folder, identity)
            require(run.dump(issued) == run.dump(end), "replay disagreement")
            for row in rows:
                records[tuple(row["parent"])] = row
            log(
                fp,
                dict(
                    event="verified",
                    unit=x,
                    seconds=cost,
                    sha256=digest(file),
                    end=end,
                    at=now(),
                    elapsed=c6.elapsed(start),
                ),
            )
            print(uid(x), end.get("state", end.get("statuses")), cost, flush=True)
            if stop(end):
                return (
                    "CANDIDATE"
                    if "COUNTEREXAMPLE_CANDIDATE"
                    in end.get("statuses", [end.get("state")])
                    else "INVALID"
                )
    return "FINISHED"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    for key in ["execution-approval", "bundle-commit", "frozen-sha256"]:
        ap.add_argument("--" + key, required=True)
    a = ap.parse_args()
    if not (
        all(
            re.fullmatch("[a-f0-9]{40}", z)
            for z in [a.execution_approval, a.bundle_commit]
        )
        and a.execution_approval
        not in (
            SCOPE,
            V6,
            V4,
            a.bundle_commit,
            c6.SCOPE,
            c4.SCOPE,
            "d2ac77d8883c4c89275b8c34d787573a7043c9da",
            "a81a9fd0950a7c7a3b89fb91877f8f3d5f57d90b",
        )
        and a.bundle_commit not in (SCOPE, V6, V4)
    ):
        ap.error(
            "a separate main execution ruling and audited bundle revision are required"
        )
    out = a.out.resolve()
    require(
        sys.platform == "linux"
        and sys.version_info >= (3, 11)
        and sys.flags.optimize == 0,
        "Linux Python 3.11+ without -O",
    )
    require(
        not out.is_relative_to(HOME) and not out.exists(),
        "new external directory required",
    )
    require(
        not any((HOME / t / "build").exists() for t in ["centre", "outer"]),
        "clean unbuilt copy required",
    )
    resource.setrlimit(resource.RLIMIT_AS, (4 * 1024**3, 4 * 1024**3))
    start = c6.clocks()
    freeze(a.frozen_sha256)
    out.mkdir(parents=True, exist_ok=False)
    records = {x: unstarted(x) for x in ALL}
    state = "INTERRUPTED"
    try:
        save(
            out / "start.json",
            dict(
                utc=now(),
                scope=SCOPE,
                execution=a.execution_approval,
                bundle=a.bundle_commit,
                frozen=a.frozen_sha256,
                limits=[COST, LIMITS],
                grade="DIAGNOSTIC_ONLY",
                workers=1,
                resume=False,
            ),
        )
        binaries = build(out)
        entry = dict(seams=geometry_gate(), centre=plan.gate())
        import polynomial

        polynomial.cosine_table()
        require(c4.reproduce(out / "reproduction", start), "v4 entry")
        entry["outer"] = digest(out / "reproduction/summary.json")
        save(out / "entry.json", entry)
        save(
            out / "identity.json",
            dict(
                build=binaries,
                start=digest(out / "start.json"),
                entry=digest(out / "entry.json"),
                system=platform.uname(),
                python=sys.version,
                plan=digest(HOME / "jobs.json"),
                environment={
                    k: os.environ.get(k, "")
                    for k in ("CXX", "CPPFLAGS", "LDFLAGS", "MPFR_LINK")
                },
            ),
        )
        state = process(out, start, digest(out / "identity.json"), records)
    except BaseException as e:
        state = "INTERRUPTED" if isinstance(e, KeyboardInterrupt) else "INVALID"
        save(out / "failure.json", dict(reason=repr(e), utc=now()))
        raise
    finally:
        pending = out / "journal.jsonl"
        if pending.exists():
            with pending.open() as fp:
                last = next(reversed(fp.readlines()), None)
            if last and json.loads(last)["event"] == "start":
                for x in shapes(tuple(json.loads(last)["unit"])):
                    records[x] = unstarted(x, "PARTIAL")
        report = write_reports(out, records)
        if state == "FINISHED" and min(run.remain(start, LIMITS[2:])) <= 0:
            state = "GLOBAL_BUDGET"
        save(
            out / "end.json",
            dict(
                state=state,
                utc=now(),
                elapsed=c6.elapsed(start),
                counts=report["counts"],
                coverage_complete=report["coverage_complete"],
                root_count=None,
            ),
        )
        seal(out)
    return int(state != "FINISHED")


if __name__ == "__main__":
    sys.exit(main())
