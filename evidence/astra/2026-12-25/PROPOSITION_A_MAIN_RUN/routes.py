"""Single set of worker entry points for the main bundle. Never import pilot samples as jobs."""

import sys, os, json, hashlib, time
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict

HOME = Path(__file__).resolve().parent
sys.path[:0] = [str(HOME / "centre"), str(HOME / "outer")]
from centre import campaign as c6
from outer import campaign as c4
import plan, engine, replay, geometry, run, check
from plan import require

SCOPE = "772d8eac2b004f1b9bfc7e3f66dcaa07c296d557"
V4 = "d36fdb0d04aba3d3e1eba86b9abc82d00ba37e3b"
V6 = "2c1132705a80622189e5e3e56893c6a4b87b31b3"
LIMITS = run.MODES["main"]
COST = (1200, 3000)
ALL = list(geometry.ALL)
UNITS = (
    list(plan.ALL) + [x for x in ALL if 4 <= x[3] < 12] + [x for x in ALL if x[3] >= 12]
)


def uid(x):
    return ("c_" if len(x) == 3 else "p_") + "_".join(map(str, x))


def basename(x):
    return (uid(x) if len(x) == 3 else geometry.jobid(x, "parent")) + ".jsonl"


def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def save(p, v):
    with p.open("x") as f:
        json.dump(v, f, sort_keys=True, separators=(",", ":"))
        f.write("\n")


def shapes(x):
    return [(*x, k) for k in range(4)] if len(x) == 3 else [x]


def task(x, out, started, identity):
    if len(x) == 3:
        timer = c6.Budget(started)
        with (out / basename(x)).open("x", buffering=1) as fp, (
            out / (uid(x) + ".err")
        ).open("x") as err:

            def emit(row):
                print(run.dump(row), file=fp, flush=True)

            result = engine.record_shape(
                x, c6.Worker(x, timer, err), emit, timer.watch, c6.Cut, identity
            )
    else:
        require(4 <= x[3] <= 15, "outer region")
        result = run.run_job(
            x, "parent", geometry.geometry(x), "main", out, started, identity
        )
    return result


def verify_task(x, file, identity, kind="parent"):
    if len(x) == 3:
        return replay.read_ledger(file, x, identity)
    return check.job_check(
        file,
        x,
        kind,
        geometry.geometry(x),
        "main",
        identity,
        defaultdict(list),
        {1: set(), 2: set()},
    )


def stop(result):
    states = result.get("statuses", [result.get("state")])
    return bool(set(states) & run.BAD)


def geometry_gate():
    """Closed faces are shared in each coordinate. Check every adjacency exactly."""
    require(
        len(UNITS) == 832
        and len(set(UNITS)) == 832
        and sorted(y for x in UNITS for y in shapes(x)) == sorted(ALL)
        and len(ALL) == 1024,
        "inventory",
    )
    counts = defaultdict(int)
    for x in ALL:
        i, j, l, k = x
        b = geometry.geometry(x)
        c = plan.shape(x[:3])
        require(b[:4] == c[:4] and c[4:] == (0, F(1, 4)), "shared shape")
        require(all(b[a] < b[a + 1] for a in (0, 2, 4)), "box")
        for a, maxid, name in [(0, 3, "s"), (2, 7, "t"), (4, 15, "r")]:
            idx = a // 2 + 1
            if x[idx] < maxid:
                y = list(x)
                y[idx] += 1
                d = geometry.geometry(y)
                require(
                    b[a + 1] == d[a] and b[:a] + b[a + 2 :] == d[:a] + d[a + 2 :],
                    "shape seam",
                )
                counts[name] += 1
                if a == 4 and k in (3, 11):
                    require(b[5] == F(k + 1, 16), "radius seam")
                    counts["1/4" if k == 3 else "3/4"] += 1
    for x in plan.ALL:
        require(
            geometry.geometry((*x, 0))[4] == 0 and geometry.geometry((*x, 15))[5] == 1,
            "endpoints",
        )
        labels = defaultdict(list)
        box = geometry.geometry((*x, 0))
        for q, clip, _, _ in geometry.sign_rows((*x, 0), box):
            labels[q].append(clip)
        for q in geometry.CURVES[x[0]]:
            require(geometry.rectangle_cover(geometry.rect(box), labels[q]), "atlas")
    require(
        dict(counts) == {"s": 768, "t": 896, "r": 960, "1/4": 64, "3/4": 64},
        "seam counts",
    )
    return dict(counts)
