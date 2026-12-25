"""Off-sample only. Retain raw receipts even on failure."""

from locate import shape
from bounds import *
from geometry import HOME_DIR
import subprocess, json, resource


def cpu():
    u = resource.getrusage(resource.RUSAGE_CHILDREN)
    return u.ru_utime + u.ru_stime


def measure(i, p, q, n, tag, trace=False):
    args = list(map(str, ["build/centre", i, q, *p, n, R]))
    if trace:
        args.append("trace")
    before = cpu()
    r = subprocess.run(args, capture_output=True, text=True)
    elapsed = cpu() - before
    row = dict(args=args, rc=r.returncode, seconds=elapsed)
    if r.returncode:
        row.update(error=r.stderr, stdout=r.stdout)
    else:
        row["raw"] = json.loads(r.stdout)
        if trace:
            with open("/tmp/v5nodes" + str(i), "w") as f:
                f.write(r.stderr)
    with open("dev/" + tag + ".json", "x") as f:
        json.dump(row, f)
    if not r.returncode:
        a = assemble(row["raw"], i, (*p, F(0), R), q, n)
        print(
            tag, elapsed, *[float(F(a[k][1])) for k in ("old", "new", "Hu")], flush=True
        )
    else:
        print(tag, row, flush=True)


if __name__ == "__main__":
    for i, s, t in [(1, F(128, 87), F(329, 128)), (2, F(512, 161), F(1515, 256))]:
        measure(i, (s, s, t, t), 10, 8, "point" + str(i), True)
    for d in (8, 16, 32):
        p = shape(d, F(512, 161), F(6061, 1024), (2, 3, 7, 0))
        for q in (10, 14):
            for n in (1, 8):
                measure(2, p, q, n, f"grid-{d}-{q}-{n}")
