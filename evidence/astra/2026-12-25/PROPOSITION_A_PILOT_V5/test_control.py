"""No evaluation. Synthetic intervals and playback of registered development data only."""

import json
from collections import defaultdict
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch
from fractions import Fraction as F
import run, check, schedule
from bounds import *
from dev_units import devboxes
from verify_dev import lines, read
from geometry import daughters, geometry, jobid


def fake(q, name):
    v = ["-2", "2"]

    def rec(k):
        return dict(
            value=v,
            widths=dict(angular=["80", "80"], nodes=["0", "0"], fallback=["0", "0"]),
        )

    d = dict(
        _integrals={
            k: rec(k) for k in ("zero_e2", "center_e2", "center_g", "center_e4")
        }
    )
    for k in ("A", "I4", "H", "e2", "Hu"):
        d[k] = v
    if name == "direct":
        d["e2"] = ["1/4", "1/2"]
    for k in ("H", "e2"):
        for j in "str":
            d[k + "_" + j + "_term"] = ["-50", "50"] if j == "r" else ["0", "0"]
    return d


def orders():
    b, c = devboxes()
    for x in (b, c):
        seq = schedule.normal((1, 0, 2, int(x == b)), 24, x)
        task = next(seq)
        order = []
        try:
            while True:
                op = task["method"]
                if op == "gate":
                    task = seq.send(None)
                    continue
                order.append((task["n"], op))
                rows = [fake(task["n"], op) for _ in task["boxes"]]
                result = seq.send(rows)
                assert result["method"] == "result"
                task = seq.send(None)
        except StopIteration:
            pass
        assert (10, "two") in order
        for q in (14, 16):
            assert [name for n, name in order if n == q] == (
                ["Q", "point-C1", "point-E", "point-two", "C1"]
                if x == b
                else ["Q", "point-E", "point-two"]
            )


def transport():
    # Reconstruct a stopped parent with real component receipts on its registered subbox.
    b, c = devboxes()
    root = (1, 0, 2, 1)
    rows = lines("units.jsonl")
    calls = []

    def invoke(task, box, available, mid=None):
        calls.append(task)
        rec = next(
            x
            for x in rows
            if x["box"] == box and all(task[k] == v for k, v in x["task"].items())
        )
        return rec["raw"], [0.0, 0.0]

    events = []
    with patch.object(run, "invoke", invoke):
        out = run.centre_node(root, "0" * 12, b, {}, events.append, lambda: (120, 300))
    assert out == check.replay(root, "0" * 12, b, {}, events)
    print("registered component playback", len(calls))
    # Stage interruption: never reuse incomplete values, even if all fields arrived.
    cache = {}
    root = (1, 0, 2, 0)
    with patch.object(run, "invoke", side_effect=run.Stop("BUDGET", "before unit")):
        replay = {}
        for name in ("11010000", "11010100"):
            x = geometry(root)
            for j in name:
                x = daughters(x, geometry(root))[2 + int(j)]
            events = []
            res = run.centre_node(
                root, name, x, cache, events.append, lambda: (120, 300)
            )
            assert res == ({}, 0, None) == check.replay(root, name, x, replay, events)
        assert events[0]["type"] == "reuse" and not events[0]["task"]["tickets"]
    # Empty frontier on expiry. No kernel, metadata or interval evaluations.
    with TemporaryDirectory() as tmp, patch.object(
        run, "capacity", return_value=(0, 10)
    ):
        folder = Path(tmp)
        result = run.run_job(
            root, "dev", geometry(root), "pilot", folder, run.clocks(), "synthetic"
        )
        assert result == check.job_check(
            folder / (jobid(root, "dev") + ".jsonl"),
            root,
            "dev",
            geometry(root),
            "pilot",
            "synthetic",
            defaultdict(list),
            {1: set(), 2: set()},
        )


def hard():
    root = (2, 3, 7, 0)
    for n, dep in ((8, 8), (16, 11), (32, 14)):
        b = (*map(F, read(f"grid-{n}-10-8.json")["raw"]["P"]), F(0), R * 2 / n)
        x = geometry(root)
        path = ""
        while x != b:
            _, _, l, r = daughters(x, geometry(root))
            take = all(l[j] <= b[j] and b[j + 1] <= l[j + 1] for j in (0, 2, 4))
            path += "0" if take else "1"
            x = l if take else r
            assert len(path) <= dep
        assert len(path) == dep
        seq = schedule.program(root, path, b, {})
        for q in (10, 14):
            op = next(seq)
            assert op["pieces"] == 8 and op["n"] == q
            result = seq.send(read(f"grid-{n}-{q}-8.json")["raw"])
            assert bool(schedule.verdict(result["after"])) == (n == 32 and q == 14)
        assert next(seq, None) is None


if __name__ == "__main__":
    orders()
    transport()
    hard()
    print("protocol tests PASS")
