"""Serial, pre-registered DFS. A completed angular stage is the atomic numerical record."""

import policy
import argparse
import json
import math
import os
import platform
import resource
import shutil
import signal
import subprocess
import sys
import time
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
from geometry import (
    HOME_DIR,
    NGRID,
    V57,
    region,
    daughters,
    jobid,
    jobs,
    manifest,
    label_id,
)

AXIS = HOME_DIR / "build/axis"
ENTRY = HOME_DIR / "build/entry"
MODES = {"pilot": (120, 300, 4 * 3600, 6 * 3600)}
BAD = {"INVALID", "INCONSISTENT", "PARTIAL", "COUNTEREXAMPLE_CANDIDATE"}


def digest(data):
    return sha256(data).hexdigest()


def dump(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def write_json(file, obj):
    file.write_text(dump(obj) + "\n")


def file_hash(file):
    return digest(file.read_bytes())


def clocks():
    usage = [
        resource.getrusage(k) for k in (resource.RUSAGE_SELF, resource.RUSAGE_CHILDREN)
    ]
    return sum(u.ru_utime + u.ru_stime for u in usage), time.monotonic()


def usage():
    return max(
        resource.getrusage(k).ru_maxrss
        for k in (resource.RUSAGE_SELF, resource.RUSAGE_CHILDREN)
    )


class Stop(Exception):
    def __init__(self, state, reason):
        self.state, self.reason = state, reason


def remain(clock, caps):
    c, w = clocks()
    return clock[0] + caps[0] - c, clock[1] + caps[1] - w


def capacity(parent, run, limits):
    one = remain(parent, limits[:2])
    all_ = remain(run, limits[2:])
    return min(one[0], all_[0]), min(one[1], all_[1])


def stage(axis, z, n, b, budget, name):
    c, w = budget
    if min(c, w) <= 0:
        raise Stop("BUDGET", "deadline before stage")

    def limit():
        resource.setrlimit(
            resource.RLIMIT_CPU, (max(1, math.ceil(c)), max(1, math.ceil(c)) + 1)
        )
        signal.setitimer(signal.ITIMER_PROF, c)
        left = 4 * 1024**3 - resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
        resource.setrlimit(resource.RLIMIT_AS, (left, left))

    before = clocks()
    if name == "E":
        b = (*b[:4], F(0), b[5])
    args = (
        [str(ENTRY), str(axis), str(n), *map(str, b)]
        if name != "direct"
        else [str(AXIS), str(axis), str(z), str(n), *map(str, b)]
    )
    if name == "E":
        args.append("E_ONLY")
    env = dict(
        os.environ,
        ENTRY_CPU_LIMIT=str(c),
        ENTRY_WALL_LIMIT=str(w),
        PROP_A_CPU_LIMIT=str(c),
        PROP_A_WALL_LIMIT=str(w),
    )
    try:
        cp = subprocess.run(
            args, capture_output=True, text=True, timeout=w, preexec_fn=limit, env=env
        )
    except KeyboardInterrupt as e:
        raise Stop("PARTIAL", "operator interrupt in stage") from e
    except subprocess.TimeoutExpired as e:
        err = Stop("BUDGET", "wall deadline in stage")
        err.stdout = (
            e.stdout.decode("utf8", "replace")
            if isinstance(e.stdout, bytes)
            else (e.stdout or "")
        )
        err.stderr = (
            e.stderr.decode("utf8", "replace")
            if isinstance(e.stderr, bytes)
            else (e.stderr or "")
        )
        raise err from e
    if cp.returncode:
        state = (
            "BUDGET"
            if cp.returncode in (4, -signal.SIGXCPU, -signal.SIGPROF)
            else "INCONSISTENT"
            if cp.returncode == 3
            else "INVALID"
        )
        err = Stop(
            state,
            str(cp.returncode)
            if state == "BUDGET"
            else cp.stderr[:1000] or str(cp.returncode),
        )
        err.stdout = cp.stdout
        err.stderr = cp.stderr
        raise err
    after = clocks()
    try:
        raw = json.loads(cp.stdout)
        if name != "direct":
            if raw.get("status") != "COMPLETE":
                raise ValueError("C1 status")
            raw = dict(raw["fields"], _integrals=raw["_integrals"])
        if ("E_star" if name == "E" else "H") not in raw or "_integrals" not in raw:
            raise ValueError("missing stage fields")
    except (ValueError, KeyError, TypeError) as e:
        err = Stop("INVALID", repr(e))
        err.stdout = cp.stdout
        err.stderr = cp.stderr
        raise err from e
    return raw, [b - a for a, b in zip(before, after)]


@lru_cache(maxsize=1024)
def geometry_constants(axis, s, t):
    return json.loads(
        subprocess.check_output(
            [str(AXIS), "--geometry", str(axis), str(s), str(t)], text=True
        )
    )


def inherited(b, meta):
    if F(meta["log_st"][1]) <= F(1, 100000):
        return "sphere"
    if 1 < b[0] and b[1] <= 1 + F(1, 2**39) and 2 <= b[2] and b[3] <= 5:
        return "strip"
    return None


def intersection(a, b):
    lo = max(F(a[0]), F(b[0]))
    hi = min(F(a[1]), F(b[1]))
    if hi < lo:
        raise Stop("INCONSISTENT", "empty stage intersection")
    return [str(lo), str(hi)]


def decision(values):
    for k in ("H", "e2", "Hu"):
        if k not in values:
            continue
        lo, hi = map(F, values[k])
        if (k == "H" and lo > 0) or hi < 0:
            return k
    return None


def fixed_inputs():
    return {
        p.name: file_hash(p)
        for p in sorted((HOME_DIR / "inputs").iterdir())
        if p.is_file()
    }


def run_job(root, kind, parent_box, mode, out, global_start, identity):
    limits = MODES[mode]
    start = clocks()
    stack = [("", parent_box)]
    states = set()
    count = 0
    stages = 0
    target = out / (jobid(root, kind) + ".jsonl")
    with target.open("x", buffering=1) as fp:

        def emit(obj):
            fp.write(dump(obj) + "\n")
            fp.flush()

        def node(path, b, state, **rest):
            meta = (
                None
                if rest.get("reason") == "unopened frontier"
                else geometry_constants(root[0], b[1], b[3])
            )
            emit(
                dict(
                    type="node",
                    path=path,
                    box=list(map(str, b)),
                    depth=len(path),
                    status=state,
                    constants=meta,
                    shape_label=label_id(root, b),
                    parent_cpu=clocks()[0] - start[0],
                    **rest,
                )
            )
            if state != "SPLIT":
                states.add(state)

        emit(
            dict(
                type="begin",
                root=root,
                kind=kind,
                box=list(map(str, parent_box)),
                identity=identity,
            )
        )
        try:
            while stack:
                path, b = stack.pop()
                budget = capacity(start, global_start, limits)
                if min(budget) <= 0 or count >= 4095:
                    status = "BUDGET" if min(budget) <= 0 else "BOX_LIMIT"
                    node(path, b, status, reason="unopened frontier")
                    for p, q in reversed(stack):
                        node(p, q, status, reason="unopened frontier")
                    stack.clear()
                    break
                count += 1
                meta = geometry_constants(root[0], b[1], b[3])
                take = inherited(b, meta)
                if take:
                    node(path, b, "INHERITED", source=V57, scope=take)
                    continue
                cumulative = {}
                rule = None
                failure = None
                z = region(root[3])
                for n in NGRID:
                    tick = clocks()
                    limit = policy.cap(n, b)
                    prior = cumulative
                    cut = False
                    for part in policy.phases(z, n, b):
                        raw = None
                        c, w = capacity(start, global_start, limits)
                        left = limit - (clocks()[0] - tick[0])
                        rec = dict(
                            path=path,
                            n=n,
                            method=part,
                            limit=limit,
                            before=cumulative,
                            parent_remaining=[c, w],
                            stage_remaining=left,
                        )
                        try:
                            if min(c, w) <= 0:
                                raise Stop("BUDGET", "parent deadline before stage")
                            raw, times = stage(
                                root[0], z, n, b, (min(left, c), w), part
                            )
                            after = policy.refine(cumulative, raw, b, part)
                            cost = clocks()[0] - tick[0]
                            if (
                                min(capacity(start, global_start, limits)) <= 0
                                or cost >= limit
                            ):
                                raise Stop("BUDGET", "deadline after assembly")
                            emit(
                                dict(
                                    type="stage",
                                    raw=raw,
                                    after=after,
                                    stage_cpu=cost,
                                    seconds=times,
                                    peak_rss_KiB=usage(),
                                    **rec,
                                )
                            )
                            stages += 1
                            cumulative = after
                            rule = decision(cumulative)
                        except ArithmeticError as exc:
                            failure = Stop("INCONSISTENT", str(exc))
                        except Stop as exc:
                            failure = exc
                        if failure:
                            parent_left = capacity(start, global_start, limits)
                            cost = clocks()[0] - tick[0]
                            cut = (
                                failure.state == "BUDGET"
                                and min(parent_left) > 0
                                and (
                                    cost >= limit
                                    or (left < c and "wall" not in failure.reason)
                                )
                            )
                            emit(
                                dict(
                                    type="cut" if cut else "failure",
                                    stage_cpu=cost,
                                    status="STAGE_LIMIT" if cut else failure.state,
                                    remaining=list(parent_left),
                                    reason=failure.reason,
                                    raw=raw,
                                    stdout=getattr(failure, "stdout", ""),
                                    stderr=getattr(failure, "stderr", ""),
                                    **rec,
                                )
                            )
                            if cut:
                                failure = None
                            break
                        if rule:
                            break
                    if rule or failure or cut:
                        break
                    test = policy.gate(n, b, prior, cumulative, raw)
                    emit(dict(type="gate", path=path, n=n, **test))
                    if not test["advance"]:
                        break
                if failure:
                    node(
                        path,
                        b,
                        failure.state,
                        reason=failure.reason,
                        accepted=cumulative,
                    )
                    for p, q in reversed(stack):
                        node(
                            p,
                            q,
                            "BUDGET" if failure.state == "BUDGET" else "PARTIAL",
                            reason="unopened frontier",
                        )
                    stack.clear()
                    break
                if rule:
                    node(
                        path,
                        b,
                        "COVERED",
                        rule=rule,
                        inequality=(
                            "H>0"
                            if rule == "H" and F(cumulative[rule][0]) > 0
                            else rule + "<0"
                        ),
                        accepted=cumulative,
                    )
                    continue
                children = daughters(b, parent_box)
                if not children:
                    node(
                        path,
                        b,
                        "UNRESOLVED",
                        reason="point at maximum degree",
                        accepted=cumulative,
                    )
                    continue
                if len(path) == 24:
                    node(path, b, "DEPTH_LIMIT", accepted=cumulative)
                    continue
                col, mid, left, right = children
                node(
                    path,
                    b,
                    "SPLIT",
                    direction=col // 2,
                    mid=str(mid),
                    accepted=cumulative,
                )
                stack.extend([(path + "1", right), (path + "0", left)])
        except (OSError, ValueError, KeyboardInterrupt) as e:
            emit(
                dict(
                    type="interrupted",
                    reason=repr(e),
                    current={"path": path, "box": list(map(str, b))},
                    pending=[
                        {"path": p, "box": list(map(str, q))}
                        for p, q in reversed(stack)
                    ],
                )
            )
            states.add("PARTIAL")
        end = clocks()
        report = dict(
            type="end",
            opened=count,
            stages=stages,
            statuses=sorted(states),
            seconds=[b - a for a, b in zip(start, end)],
            peak_rss_KiB=usage(),
        )
        emit(report)
    return report
