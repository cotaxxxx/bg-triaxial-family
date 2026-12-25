"""Single-pass supervisor. A new execution ruling is required."""

from plan import *
from engine import record_shape
import argparse, os, sys, time, resource, signal, selectors, shutil

SCOPE = "10af54b2c9e641ebe44f30be7ec420ae67756bfd"
BASE = "edebd9b30591742d5cbfcd961ffc94b18c6a4b2f"
REG = "20a8d13cf857c3ef5d901923845ae43e5aebd601"


def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def inventory(root):
    return sorted(
        p
        for p in root.rglob("*")
        if p.is_file()
        and p.relative_to(root).parts[0] not in ("build", "__pycache__")
        and p != root / "FROZEN.sha256"
    )


def freeze_check(pin):
    f = HOME / "FROZEN.sha256"
    require(digest(f) == pin, "external pin")
    require(
        f.read_text()
        == "".join(f"{digest(p)}  {p.relative_to(HOME)}\n" for p in inventory(HOME)),
        "frozen inventory",
    )


def save(path, obj):
    with path.open("x") as f:
        json.dump(obj, f, sort_keys=True)
        f.write("\n")


def cpu():
    return sum(
        r.ru_utime + r.ru_stime
        for r in (
            resource.getrusage(w)
            for w in (resource.RUSAGE_SELF, resource.RUSAGE_CHILDREN)
        )
    )


def clocks():
    return cpu(), time.monotonic()


def elapsed(start):
    return [v - u for u, v in zip(start, clocks())]


class Cut(Exception):
    pass


class Budget:
    def __init__(self, start):
        self.start = start
        self.tile = clocks()
        self.process = None

    def left(self):
        c, w = clocks()
        if self.process:
            path = Path(f"/proc/{self.process.pid}/stat")
            data = path.read_text().rsplit(")", 1)[1].split()
            c += (int(data[11]) + int(data[12])) / os.sysconf("SC_CLK_TCK")
            controller = int(
                Path("/proc/self/statm").read_text().split()[0]
            ) * os.sysconf("SC_PAGE_SIZE")
            require(controller + int(data[20]) < 4 * 1024**3, "shared memory limit")
        return (
            min(self.start[0] + 345600, self.tile[0] + 1200) - c,
            min(self.start[1] + 864000, self.tile[1] + 3000) - w,
        )

    def watch(self):
        if min(self.left()) <= 0:
            raise Cut


class Worker:
    def __init__(self, x, timer, err):
        self.x, self.timer, self.err = x, timer, err

    def __enter__(self):
        self.timer.watch()

        def limit():
            # Reserve the Python controller's high water mark from the shared 4 GiB.
            ram = (
                4 * 1024**3 - 1024 * resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            )
            resource.setrlimit(resource.RLIMIT_AS, (ram, ram))

        self.p = subprocess.Popen(
            [HOME / "build/point"],
            stdin=-1,
            stdout=-1,
            text=True,
            stderr=self.err,
            preexec_fn=limit,
        )
        self.timer.process = self.p
        print(*self.x, *dims(self.x), file=self.p.stdin)
        return self

    def __call__(self, idx):
        c, w = self.timer.left()
        if min(c, w) <= 0:
            raise Cut
        print(c, w, *idx, file=self.p.stdin, flush=True)
        with selectors.DefaultSelector() as selector:
            selector.register(self.p.stdout, selectors.EVENT_READ)
            if not selector.select(w):
                raise Cut
        line = self.p.stdout.readline()
        if not line:
            if self.p.wait() == 4:
                raise Cut
            raise RuntimeError("E4 process failed")
        return json.loads(line)

    def __exit__(self, kind, val, tb):
        if kind is not None and self.p.poll() is None:
            self.p.kill()
        try:
            self.p.stdin.close()
        except BrokenPipeError:
            pass
        self.p.stdout.close()
        rc = self.p.wait()
        self.timer.process = None
        if kind is None:
            require(rc == 0, "kernel exit")


def report(rows):
    return [
        dict(
            shape=r["shape"],
            state=r["state"],
            parents=r["parents"],
            nodes=r["nodes"],
            fallback=bool(r["fallback_panels"]),
            fallback_panels=r["fallback_panels"],
            max_half=r["delta_max"],
            fourth_flags=r["fourth_candidates"],
            seconds=r["seconds"],
        )
        for r in rows
    ]


def main():
    pa = argparse.ArgumentParser()
    pa.add_argument("out", type=Path)
    for key in ("execution-approval", "bundle-commit", "frozen-sha256"):
        pa.add_argument("--" + key, required=True)
    a = pa.parse_args()
    import re

    require(
        sys.platform == "linux" and sys.version_info >= (3, 11), "Linux / Python 3.11+"
    )
    require(
        all(
            re.fullmatch("[0-9a-f]{40}", v)
            for v in (a.execution_approval, a.bundle_commit)
        )
        and a.execution_approval not in (BASE, SCOPE, REG, a.bundle_commit),
        "separate Judge execution ruling required",
    )
    out = a.out.resolve()
    require(
        not out.is_relative_to(HOME) and not (HOME / "build").exists(),
        "external output and clean bundle required",
    )
    out.mkdir(parents=True, exist_ok=False)
    start = clocks()
    resource.setrlimit(resource.RLIMIT_AS, (4 * 1024**3, 4 * 1024**3))
    rows = []
    state = "INCOMPLETE"
    try:
        save(
            out / "start.json",
            dict(
                approval=a.execution_approval,
                bundle=a.bundle_commit,
                scope=SCOPE,
                frozen=a.frozen_sha256,
            ),
        )
        freeze_check(a.frozen_sha256)
        subprocess.run(["sh", HOME / "build.sh"], check=True, timeout=300)
        receipt = gate()
        from polynomial import cosine_table

        cosine_table()
        save(out / "gate.json", receipt)
        shutil.copytree(HOME / "build", out / "build")
        import platform

        save(
            out / "identity.json",
            dict(
                build={p.name: digest(p) for p in (out / "build").iterdir()},
                grade="DIAGNOSTIC_ONLY",
                start=digest(out / "start.json"),
                gate=digest(out / "gate.json"),
                shapes=sample(),
                system=platform.uname(),
                python=sys.version,
            ),
        )
        identity = digest(out / "identity.json")
        for x in sample():
            budget = Budget(start)
            if min(budget.left()) <= 0:
                state = "BUDGET"
                break
            name = "".join(map(str, x))
            with (out / (name + ".jsonl")).open("x", buffering=1) as fp, (
                out / (name + ".err")
            ).open("x") as err:

                def emit(obj):
                    print(json.dumps(obj, separators=(",", ":")), file=fp, flush=True)

                end = record_shape(
                    x, Worker(x, budget, err), emit, budget.watch, Cut, identity
                )
            seconds = elapsed(budget.tile)
            rows.append(dict(**end, seconds=seconds))
            print(name, end["state"], seconds, flush=True)
            if end["state"] == "COUNTEREXAMPLE_CANDIDATE":
                state = "STOPPED"
                break
        else:
            state = "FINISHED"
        save(out / "summary.json", report(rows))
        save(out / "run.json", dict(state=state, rows=rows))
        c, w = elapsed(start)
        if c >= 14400 or w >= 21600:
            state = "BUDGET"
            return 1

        def cap():
            signal.setitimer(signal.ITIMER_PROF, 14400 - c)

        subprocess.run(
            [sys.executable, "-B", HOME / "check.py", out],
            check=True,
            timeout=21600 - w,
            preexec_fn=cap,
        )
        return int(state != "FINISHED")
    except (Exception, KeyboardInterrupt) as exc:
        state = "INVALID_OR_INTERRUPTED"
        save(out / "error.json", dict(reason=repr(exc)))
        raise
    finally:
        save(
            out / "end.json",
            dict(state=state, seconds=elapsed(start), completed_ledgers=len(rows)),
        )
        paths = sorted(p for p in out.rglob("*") if p.is_file())
        with (out / "SHA256SUMS").open("x") as f:
            for p in paths:
                print(digest(p) + "  " + str(p.relative_to(out)), file=f)


if __name__ == "__main__":
    raise SystemExit("Use the combined main_run.py after approval")
