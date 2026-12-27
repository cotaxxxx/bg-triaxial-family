"""Approved Linux launcher. Worker pools never cross a phase boundary."""

import sys, os

sys.dont_write_bytecode = True
for k in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "BLIS_NUM_THREADS",
):
    os.environ[k] = "1"
from gate import *
import tickets as T
import argparse, multiprocessing as mp, concurrent.futures as cf, ctypes, traceback, math
from build import build
from coefficients import check_arb

halt = False


def interrupted(*_):
    global halt
    halt = True


def expire(*_):
    (OUT / "EXHAUSTED").touch()
    raise TimeoutError("CPU watchdog")


def worker(parent):
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    signal.signal(signal.SIGXCPU, signal.SIG_DFL)
    need(
        ctypes.CDLL(None).prctl(1, signal.SIGKILL, 0, 0, 0) == 0
        and os.getppid() == parent,
        "parent exited",
    )
    resource.setrlimit(resource.RLIMIT_CPU, (90, -1))


def execute(k):
    try:
        start = time.process_time_ns()
        T.save(k, T.compute(k))
        T.LIB.environment()
        return (
            time.process_time_ns() - start,
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        )
    except BaseException:
        (OUT / "STOP").touch()
        raise


def event(**fields):
    with (OUT / "metrics.jsonl").open("ab") as f:
        f.write(T.enc(dict(fields, stamp=time.time_ns())) + b"\n")
        f.flush()
        os.fsync(f.fileno())


class Interrupted(Exception):
    pass


class Budget:
    def __init__(self, resume):
        self.file = OUT / "charge"
        self.prior = int(self.file.read_text()) if resume else 0
        self.last = -1
        signal.signal(signal.SIGXCPU, expire)
        self.tick(force=True)

    def tick(self, pool=None, force=False):
        live = (
            {}
            if pool is None
            else {
                p.pid: time.clock_gettime_ns((~p.pid << 3) | 2)
                for p in pool._processes.values()
            }
        )
        used = self.prior + math.ceil(clock() + sum(live.values()) / 1e9)
        charge = used + 660 + 95 * len(live)
        if charge >= LIMIT:
            expire()
        if force or used > self.last:
            T.atomic(self.file, str(charge).encode())
            self.last = used
            resource.setrlimit(
                resource.RLIMIT_CPU, (int(time.process_time()) + 600, -1)
            )
            for pid, ns in live.items():
                resource.prlimit(pid, resource.RLIMIT_CPU, (ns // 10**9 + 90, -1))
        return used


def phase(name, workers, b):
    n = workers if name in ("point", "sample") else min(workers, 2)
    allkeys = T.jobs(name)
    todo = []
    for k in allkeys:
        if not T.complete(k):
            todo.append(k)
        b.tick()
        if halt:
            raise Interrupted
    event(phase=name, pending=len(todo), total=len(allkeys), workers=n)
    if not todo:
        return
    b.tick(force=True)
    with cf.ProcessPoolExecutor(
        max_workers=n,
        mp_context=mp.get_context("fork"),
        initializer=worker,
        initargs=(os.getpid(),),
    ) as pool:
        tasks = {}
        it = iter(todo)
        while True:
            while not halt and len(tasks) < n:
                k = next(it, None)
                if not k:
                    break
                tasks[pool.submit(execute, k)] = k
            if not tasks:
                break
            done, _ = cf.wait(tasks, timeout=1, return_when=cf.FIRST_COMPLETED)
            for f in done:
                ns, rss = f.result()
                event(ticket=tasks.pop(f), cpu_ns=ns, rss_kib=rss)
            b.tick(pool)
    b.tick(force=True)
    if halt:
        raise Interrupted


def run(a):
    global OUT
    OUT, lock = authorize(a)
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGINT, interrupted)
    try:
        b = Budget(a.resume)
        event(start=a.resume or "fresh", prior=b.prior, workers=a.workers)
        root = OUT / "tickets"
        root.mkdir(exist_ok=True)
        check_arb()
        import tempfile

        with tempfile.TemporaryDirectory(dir=OUT) as td:
            lib = build(Path(td) / "avx2", "avx2")
            key = OUT / "kernel.sha"
            if key.exists():
                need(key.read_text() == sha(lib), "different kernel")
            else:
                T.atomic(key, sha(lib).encode())
            data = T.plan(b.tick)
            T.init(root, data, a.bundle, lib)
            if (OUT / "plan.json").exists():
                need((OUT / "plan.json").read_bytes() == T.enc(data), "plan drift")
            else:
                T.atomic(OUT / "plan.json", T.enc(data))
            for name in T.PHASES:
                phase(name, a.workers, b)
            result = T.summary()
            T.atomic(OUT / "summary.json", T.enc(result))
            inventory = {}
            for name in T.PHASES:
                for k in T.jobs(name):
                    p = T.path(k)
                    T.read(k)
                    inventory[p.name] = p.with_suffix(".sha").read_text()
                    b.tick()
                    if halt:
                        raise Interrupted
            T.atomic(OUT / "inventory.json", T.enc(inventory))
            event(finished=b.tick(force=True))
            b.tick()
            T.atomic(
                OUT / "FINISHED",
                T.enc(
                    {
                        p.name: sha(p)
                        for p in OUT.iterdir()
                        if p.is_file() and p.name not in ("RESULT.sha256", "charge")
                    }
                ),
            )
            print(T.enc(result).decode())
            return 0 if result["status"] == "PASS" else 2
    except Interrupted:
        b.tick(force=True)
        event(interrupted=True)
        return 130
    except BaseException:
        (OUT / "STOP").write_text(traceback.format_exc())
        raise
    finally:
        lock.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("bundle", "approval", "ruling", "frozen", "out", "previous"):
        ap.add_argument("--" + k, required=True)
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--judge-execution", action="store_true")
    ap.add_argument("--resume", choices=["power", "termination"])
    sys.exit(run(ap.parse_args()))
