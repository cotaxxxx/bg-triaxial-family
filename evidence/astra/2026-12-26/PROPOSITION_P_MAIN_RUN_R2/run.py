import argparse, re, platform, resource, signal, time, subprocess, os, sys
from pathlib import Path

HOME = Path(__file__).resolve().parent
SCOPE = "54db7db38ea99656f0a527a1bac9cda3bf1599ee"
PARENT = "54db7db38ea99656f0a527a1bac9cda3bf1599ee"


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def clock():
    u = resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time_ns() + round(1e9 * (u.ru_utime + u.ru_stime))


def freeze(pin):
    def digest(p):
        return hashlib.sha256(p.read_bytes()).hexdigest()

    m = Path("FROZEN.sha256")
    need(digest(m) == pin, "manifest")
    files = sorted(p for p in HOME.iterdir() if p.name != m.name)
    need(
        m.read_text() == "".join(digest(p) + "  " + p.name + "\n" for p in files),
        "files",
    )


PREFIX = "evidence/astra/2026-12-26/PROPOSITION_P_MAIN_RUN_R2"
CHAT = "refs/remotes/origin/evidence/triaxial-chat"


def git(*args):
    return (
        subprocess.check_output(["git", "--no-replace-objects", "-C", HOME, *args])
        .decode()
        .strip()
    )


def authorize(a):
    for field in [a.bundle, a.approval]:
        need(re.fullmatch("[0-9a-f]{40}", field), "full commit required")
    need(
        a.bundle == git("rev-parse", "HEAD")
        and git("rev-parse", "--show-prefix") == PREFIX + "/",
        "bundle revision",
    )
    need(a.approval not in (a.bundle, SCOPE, PARENT), "separate execution approval")
    need(
        re.fullmatch(r"evidence/chat/[0-9-]+/[A-Za-z0-9_-]+\.md", a.ruling),
        "ruling path",
    )
    git("merge-base", "--is-ancestor", a.approval, CHAT)
    git("merge-base", "--is-ancestor", SCOPE, a.approval)
    need(git("rev-parse", a.approval + "^{commit}") == a.approval, "ruling commit")
    ruling = git("show", a.approval + ":" + a.ruling)
    authorization(ruling, a.bundle, a.frozen)
    freeze(a.frozen)
    need(not (HOME / "build").exists(), "clean unbuilt checkout")
    expected = {str(p.relative_to(HOME)) for p in HOME.rglob("*") if p.is_file()}
    need(
        set(git("ls-tree", "-r", "--name-only", "HEAD", "--", ".").splitlines())
        == expected,
        "git inventory",
    )
    for p in expected:
        need(
            not (HOME / p).is_symlink()
            and git("hash-object", "--no-filters", p)
            == git("rev-parse", "HEAD:" + PREFIX + "/" + p),
            "checkout " + p,
        )
    return ruling


if not __debug__:
    raise RuntimeError("no -O")
for key in (
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "OMP_NUM_THREADS",
    "NUMEXPR_NUM_THREADS",
    "BLIS_NUM_THREADS",
):
    os.environ[key] = "1"
from audit import *
from kernel import calc
import flint, fcntl, concurrent.futures as cf, multiprocessing as mp
from concurrent.futures.process import BrokenProcessPool


def authorization(text, bundle, pin):
    for line in [
        "APPROVE PROPOSITION_P_MAIN_RUN_R2 ONCE",
        "BUNDLE " + bundle,
        "FROZEN " + pin,
    ]:
        assert line in text.splitlines()


def worker_init(parent):
    import ctypes

    signal.signal(signal.SIGINT, signal.SIG_IGN)
    signal.signal(signal.SIGXCPU, signal.SIG_DFL)
    assert (
        ctypes.CDLL(None).prctl(1, signal.SIGKILL, 0, 0, 0) == 0
        and os.getppid() == parent
    )
    resource.setrlimit(resource.RLIMIT_CPU, (60, resource.RLIM_INFINITY))


def expired(signum, frame):
    raise TimeoutError("CPU supervisor stalled")


def work(k):
    if k[0] >= 0:
        j = k[0]
        row = calc(j, *node(DS[j], k), 0, MOCK, 2 * k[4] + 1 == DS[j]["rows"][k[1]][3])
    else:
        _, stage, n = k
        js, s, t, r, i, w = list(probes(bool(stage), MOCK))[n]
        beta = a(w).atan()
        row = calc(
            2 if js[0] == 5 else js[0],
            a(s),
            a(t),
            a(r),
            beta if i == 1 else pi / 2 - beta,
            i if not w else 0,
            MOCK,
        )
    return receipt(k, row)


def put(name, value):
    raw = dump(value)
    old = db.execute("select data,seal from artifact where id=?", (name,)).fetchone()
    if old:
        assert old == (raw, sha(value))
    else:
        with db:
            db.execute("insert into artifact values (?,?,?)", (name, raw, sha(value)))


def state(name):
    return db.execute("select 1 from artifact where id=?", (name,)).fetchone()


LIMIT = 150 * 3600 * 10**9


def tick(force=False):
    global last
    # Pool is live throughout each point pass. After join its usage moves into RUSAGE_CHILDREN.
    workers = {}
    used = prior + clock()
    if pool is not None:
        for p in pool._processes.values():
            workers[p.pid] = time.clock_gettime_ns((~p.pid << 3) | 2)
            used += workers[p.pid]
    reserve = (360 + 65 * args.workers) * 10**9
    if used >= LIMIT - reserve:
        raise TimeoutError("CPU reserve")
    if force or used - last > 10**9:
        with db:
            db.execute("update budget set reserved=?", (used + reserve,))
        resource.setrlimit(resource.RLIMIT_CPU, (int(time.process_time()) + 300, -1))
        for pid, ns in workers.items():
            resource.prlimit(pid, resource.RLIMIT_CPU, (ns // 10**9 + 60, -1))
        last = used
    return used


def parallel(first, extra):
    global pool
    stage = int(first)
    if extra:
        ids = [(-1, stage, n) for n, _ in enumerate(probes(first, MOCK))]
    else:
        ids = [k for j in table_ids(first) for k in keys(DS[j])]
    finished = set()
    for ident, raw, seal in db.execute(
        "select id,data,seal from ledger where stage=?", (stage,)
    ):
        row = json.loads(raw)
        k = tuple(row["key"])
        assert dump(k) == ident and sha(row) == seal
        readrow(k, row)
        if (k[0] < 0) == extra:
            finished.add(k)
    todo = iter([k for k in ids if k not in finished])
    assert finished.issubset(set(ids))
    if len(finished) == len(ids):
        return
    tick(True)
    with cf.ProcessPoolExecutor(
        max_workers=args.workers,
        mp_context=mp.get_context("fork"),
        initializer=worker_init,
        initargs=(os.getpid(),),
    ) as executor:
        pool = executor
        pending = {}
        while True:
            while len(pending) < args.workers:
                k = next(todo, None)
                if k is None:
                    break
                pending[executor.submit(work, k)] = k
            if not pending:
                break
            done, _ = cf.wait(pending, timeout=1, return_when=cf.FIRST_COMPLETED)
            for fut in done:
                k = pending.pop(fut)
                row = fut.result()
                with db:
                    db.execute(
                        "insert into ledger values(?,?,?,?)",
                        (dump(k), stage, dump(row), sha(row)),
                    )
                readrow(k, row)
            tick()
            if (
                MOCK
                and args.interrupt
                and db.execute("select count(*) from ledger").fetchone()[0] >= 20
            ):
                raise KeyboardInterrupt
        tick(True)
    pool = None
    tick(True)


def stage(first):
    tag = str(int(first))
    if state("done" + tag):
        assert audit(db, first, DS, MOCK, tick) == obj(db, "done" + tag)
        assert not first or not obj(db, "done" + tag)
        return
    if not state("seal" + tag + "0"):
        parallel(first, False)
    put("seal" + tag + "0", commitment(db, first, False))
    nodes, _ = collection(db, first, DS, MOCK)
    for j in table_ids(first):
        name = "C" + str(j)
        if not state(name):
            put(name, coeff(DS[j], nodes))
        tick()
    P = {
        j: Poly(j, obj(db, "C" + str(j)), False)
        for j in ([3, 4] if first else range(5))
    }
    name = "tree" + tag
    if not state(name):
        rows = []
        for item in tree(P, first, tick):
            if item[-1] == "RETURN":
                put("return", item)
            rows.append(item)
        put(name, rows)
    del nodes
    if not state("seal" + tag + "1"):
        parallel(first, True)
    put("seal" + tag + "1", commitment(db, first, True))
    _, ex = collection(db, first, DS, MOCK)
    probe_check(P, [ex[-1, int(first), n] for n in range(len(ex))], first, MOCK, False)
    del _
    un = audit(db, first, DS, MOCK, tick)
    put("done" + tag, un)
    print("first" if first else "full", "unresolved leaves", len(un), flush=True)
    if first and un:
        raise ValueError("F stage unresolved")


def main():
    global args, DS, MOCK, db, pool, prior, last
    ap = argparse.ArgumentParser()
    for k in ("bundle", "approval", "ruling", "frozen", "out"):
        ap.add_argument("--" + k)
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--resume", choices=["power", "termination"])
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--deep", action="store_true")
    ap.add_argument("--interrupt", action="store_true")
    args = ap.parse_args()
    MOCK = args.mock
    if args.deep:
        assert MOCK
        import kernel
        from tests import deep_function
        kernel.fake = deep_function
        MOCK = "deep"
    assert (
        Path.cwd() == HOME
        and sys.dont_write_bytecode
        and sys.platform == "linux"
        and 1 <= args.workers <= 64
    )
    versions = [platform.python_version(), np.__version__, flint.__version__]
    assert versions[1:] == ["2.3.5", "0.9.0"] and flint.ctx.threads == 1
    assert versions[0] == "3.11.16" and (MOCK or not args.interrupt)
    assert resource.getrlimit(resource.RLIMIT_CPU) == (-1, -1)
    assert time.clock_gettime_ns((~os.getpid() << 3) | 2) >= 0
    signal.signal(signal.SIGXCPU, expired)
    DS = tables(MOCK)
    out = Path(args.out).resolve()
    assert not out.is_relative_to(HOME) and out.exists() == bool(args.resume)
    ruling = "synthetic"
    if not MOCK:
        assert git("rev-parse", "HEAD^") == PARENT
        ruling = authorize(args)
        lock = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir")) / (
            "P-MAIN-R2-" + args.bundle
        )
    else:
        lock = out.with_suffix(".r2mocklock")
    info = dict(
        run_id="PROPOSITION_P_MAIN_RUN_R2",
        mock=MOCK,
        versions=versions,
        out=str(out),
        bundle=args.bundle,
        approval=args.approval,
        frozen=args.frozen,
        ruling=ruling,
    )
    fp = lock.open("r" if args.resume else "x+")
    fcntl.flock(fp, fcntl.LOCK_EX | fcntl.LOCK_NB)
    if args.resume:
        assert fp.read() == dump(info) and (out / "run.db").is_file()
    else:
        fp.write(dump(info))
        fp.flush()
        os.fsync(fp.fileno())
        out.mkdir(parents=True)
    db = sqlite3.connect(out / "run.db")
    db.execute("pragma synchronous=FULL")
    if not args.resume:
        db.executescript(
            "create table ledger(id text primary key,stage integer,data text,seal text); create table artifact(id text primary key,data text,seal text); create table budget(reserved integer);insert into budget values(300000000000);create table events(msg text);"
        )
        put("info", info)
        put("degrees", DS)
    assert obj(db, "info") == info and obj(db, "degrees") == DS
    assert not any(state(s) for s in ("failed", "finished", "return"))
    assert db.execute("pragma integrity_check").fetchone() == ("ok",)
    pool = None
    last = 0
    prior = (
        db.execute("select reserved from budget").fetchone()[0] if args.resume else 0
    )
    with db:
        db.execute(
            "insert into events values(?)",
            (
                dump(
                    [
                        time.time_ns(),
                        args.resume,
                        args.workers,
                        prior,
                        db.execute("select count(*) from ledger").fetchone()[0],
                    ]
                ),
            ),
        )
    try:
        tick(True)
        stage(True)
        stage(False)
        result = dict(
            cpu_ns=tick(True), status="UNRESOLVED" if obj(db, "done0") else "COVERED"
        )
        put("finished", result)
        print(dump(result), flush=True)
    except KeyboardInterrupt:
        with db:
            db.execute("insert into events values('interrupt')")
        raise SystemExit(130)
    except BaseException as e:
        put("failed", repr(e))
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
