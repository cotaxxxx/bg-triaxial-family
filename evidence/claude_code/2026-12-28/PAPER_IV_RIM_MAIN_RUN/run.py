"""Approved Linux launcher.  Phases never overlap; the total CPU time is charged across resumptions."""

import sys, os

sys.dont_write_bytecode = True
from gate import *
import argparse, concurrent.futures as cf, ctypes, math, multiprocessing as mp, signal, traceback
import config, entry
import tickets as T

halt, OUT = False, None


class Interrupted(Exception):
    pass


def interrupted(*_):
    global halt
    halt = True


def expire(*_):
    (OUT / "EXHAUSTED").touch()
    raise TimeoutError("CPU budget; this is not evidence about the sign")


def worker(parent):
    signal.signal(signal.SIGINT, signal.SIG_IGN)
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    signal.signal(signal.SIGXCPU, signal.SIG_DFL)
    need(ctypes.CDLL(None).prctl(1, signal.SIGKILL, 0, 0, 0) == 0 and os.getppid() == parent, "parent gone")
    resource.setrlimit(resource.RLIMIT_CPU, (90, -1))


def execute(key):
    try:
        t = time.process_time_ns()
        T.save(key, T.compute(key))
        return time.process_time_ns() - t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    except BaseException:
        (OUT / "STOP").touch()
        raise


def event(**fields):
    with (OUT / "metrics.jsonl").open("ab") as f:
        f.write(T.enc(dict(fields, stamp=time.time_ns())) + b"\n")
        f.flush()
        os.fsync(f.fileno())


class Budget:
    """used = earlier charge + parent + finished children + live children; the stored charge has a safety margin."""

    def __init__(s, resume):
        s.file, s.last = OUT / "charge", -1
        s.prior = int(s.file.read_text()) if resume else 0
        signal.signal(signal.SIGXCPU, expire)
        s.tick()

    def tick(s, pool=None):
        live = {}
        for p in list(pool._processes.values()) if pool else []:
            try:
                live[p.pid] = time.clock_gettime_ns((~p.pid << 3) | 2)
            except OSError:
                need(p.exitcode in (None, 0), "worker died")
        ended = resource.getrusage(resource.RUSAGE_CHILDREN)
        own = time.process_time()
        used = s.prior + math.ceil(own + ended.ru_utime + ended.ru_stime + sum(live.values()) / 1e9)
        charge = used + 300 + 95 * len(live)
        if charge >= LIMIT:
            expire()
        if used > s.last:
            T.atomic(s.file, str(charge).encode())
            s.last = used
            resource.setrlimit(resource.RLIMIT_CPU, (int(own) + 280, -1))
            for pid, ns in live.items():
                try:
                    resource.prlimit(pid, resource.RLIMIT_CPU, (ns // 10**9 + 90, -1))
                except ProcessLookupError:
                    pass
        return used


def phase(name, workers, budget):
    keys, todo = T.jobs(name), []
    for k in keys:
        if not T.complete(k):
            todo.append(k)
        budget.tick()
        if halt:
            raise Interrupted
    event(phase=name, total=len(keys), pending=len(todo), workers=workers)
    if not todo:
        return
    with cf.ProcessPoolExecutor(
        max_workers=workers, mp_context=mp.get_context("fork"), initializer=worker, initargs=(os.getpid(),)
    ) as pool:
        tasks, it = {}, iter(todo)
        while True:
            while not halt and len(tasks) < workers:
                k = next(it, None)
                if k is None:
                    break
                tasks[pool.submit(execute, k)] = k
            if not tasks:
                break
            done, _ = cf.wait(tasks, timeout=1, return_when=cf.FIRST_COMPLETED)
            for f in done:
                ns, rss = f.result()
                event(ticket=tasks.pop(f), cpu_ns=ns, rss_kib=rss)
            budget.tick(pool)
    budget.tick()
    if halt:
        raise Interrupted


def run(a):
    global OUT
    OUT, lock = authorize(a)
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGINT, interrupted)
    try:
        budget = Budget(a.resume)
        event(start=a.resume or "fresh", prior=budget.prior, workers=a.workers)
        need(PROFILE != "production" or config.SIZE == entry.SIZE, "table size")
        first = T.enc(entry.run())  # section 3.2, before any node
        if (OUT / "entry.json").exists():
            need((OUT / "entry.json").read_bytes() == first, "entry drift")
        else:
            T.atomic(OUT / "entry.json", first)
        (OUT / "tickets").mkdir(exist_ok=True)
        T.init(OUT / "tickets", a.bundle)
        for name in ("main", "comp", "offm", "offc"):
            phase(name, a.workers, budget)
        used = ["main", "comp", "offm", "offc"]
        if not T.survey()["open"]:  # an open point leaves no table: finish as UNDECIDED
            for name in ("coef", "tree"):
                phase(name, 1, budget)
                used.append(name)
        result = T.summary()
        T.atomic(OUT / "summary.json", T.enc(result))
        inventory = {}
        for name in used:
            for k in T.jobs(name):
                T.load(k)
                inventory[T.path(k).name] = T.path(k).with_suffix(".sha").read_text()
                budget.tick()
                if halt:
                    raise Interrupted
        T.atomic(OUT / "inventory.json", T.enc(inventory))
        event(finished=budget.tick())
        seal = {p.name: sha(p) for p in OUT.iterdir() if p.is_file() and p.name not in ("charge", "FINISHED.part")}
        T.atomic(OUT / "FINISHED", T.enc(seal))
        print(T.enc(result).decode())
        return 0 if result["status"] == "PASS" else 2
    except Interrupted:
        budget.tick()
        event(interrupted=True)
        return 130
    except BaseException:
        (OUT / "STOP").write_text(traceback.format_exc())
        raise
    finally:
        lock.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(allow_abbrev=False)
    for k in ("bundle", "approval", "ruling", "frozen", "out"):
        ap.add_argument("--" + k, required=True)
    ap.add_argument("--workers", type=int, default=WORKERS)
    ap.add_argument("--judge-execution", action="store_true")
    ap.add_argument("--resume", choices=["power", "termination"])
    sys.exit(run(ap.parse_args()))
