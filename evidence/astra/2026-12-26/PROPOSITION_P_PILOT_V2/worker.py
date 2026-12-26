"""A single atomic angular stage. No task selection here."""

from ledger import *
import resource, signal, subprocess, time

NS = 10**9


def clock():
    u = resource.getrusage(resource.RUSAGE_CHILDREN)
    return [
        time.process_time_ns() + round((u.ru_utime + u.ru_stime) * NS),
        time.monotonic_ns(),
    ]


def evaluate(X, key, label, q, c1, dead):
    args = [[p, d, encode(A)] for p, w, d, A in tasks(X, key, label, c1)]
    msg = "".join(
        " ".join([str(p), str(d)] + [v for pair in box for v in pair]) + "\n"
        for p, d, box in args
    )
    cpu, wall = [(lim - t) / NS for lim, t in zip(dead, clock())]
    if min(cpu, wall) <= 0:
        return {"cut": "setup"}

    def limit():
        left = 4 * 1024**3 - resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
        resource.setrlimit(resource.RLIMIT_AS, (left, left))
        signal.setitimer(signal.ITIMER_PROF, cpu + 0.05)

    try:
        r = subprocess.run(
            [
                HOME / "build/p",
                str(q),
                str(key[2]),
                str(method(X, key)),
                label,
                str(int(key[3] == 5)),
                str(cpu),
            ],
            input=msg,
            text=True,
            capture_output=True,
            timeout=wall,
            preexec_fn=limit,
        )
    except subprocess.TimeoutExpired:
        return {"cut": "wall"}
    if r.returncode in (75, -signal.SIGPROF):
        return {"cut": "cpu"}
    need(r.returncode == 0, ("kernel", r.returncode, r.stderr))
    rows = [
        dict(args=a, raw=json.loads(v))
        for a, v in zip(args, r.stdout.splitlines(), strict=True)
    ]
    return dict(rows=rows, assembly=assemble(X, key, label, q, c1, rows))
