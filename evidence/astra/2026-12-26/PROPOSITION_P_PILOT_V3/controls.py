"""Synthetic off-sample ledgers. Never calls a numerical kernel."""

import copy, tempfile, io
from unittest.mock import patch
import check as ck
from ledger import *

X = [(F(x), F(x) + F(1, 1024)) for x in ("8/5", "11/10", "3/10", "1/3")]
outside(X)


def synthetic(which):
    for n in range(12):
        yield [0, 0, n % 2 + 1, 2, 2], X if which == 2 else [point(mid(u)) for u in X]


class Mock:
    def __init__(self, bad=False):
        self.rows = []
        self.last = [0, 0]
        self.bad = bad

    def event(self, tag, **kw):
        self.last = [v + 1 for v in self.last]
        self.rows.append(dict(type=tag, clock=self.last, **kw))
        return self.last

    def stage(self, X, key, label, q, c1, dead):
        depth = len(self.rows[-1]["path"])
        # each parent follows a low spine down to depth 8, all other paths separated at once
        low = not self.rows[-1]["path"].strip("0")
        synthetic_wide = self.bad or (
            wid(X[0]) and low and (depth < 8 or label != "C+R")
        )
        v = ["-1", "1"] if synthetic_wide else ["1", "1"]
        if c1 and synthetic_wide:
            v = ["-1/8", "1/8"]
        raw = dict(
            sum=v, fb=["0", "0"], mx=["0", "0"], my=["0", "0"], panels=64, fallback=0
        )
        rows = [
            dict(args=[p, d, encode(A)], raw=raw)
            for p, weight, d, A in tasks(X, key, label, c1)
        ]
        value = dict(rows=rows, assembly=assemble(X, key, label, q, c1, rows))
        return value, self.event("receipt", result=value)


def run(phase, bad=False):
    tape = Mock(bad)
    s = tape.event("begin", identity="test", phase=phase, geometry=ck.shape_gate())
    v = (ck.points if phase == 1 else ck.parents)(tape, s)
    return tape.rows, v


def limits():
    text = "APPROVE PROPOSITION_P_PILOT_V3 ONCE\nBUNDLE x\nFROZEN y"
    ck.authorization(text, "x", "y")
    try:
        ck.authorization(text.replace("V3", "V2"), "x", "y")
    except ValueError:
        print("rejected V2 authorization")
    else:
        raise AssertionError("version")

    class Timeout(Mock):
        def stage(self, X, key, label, q, c1, dead):
            self.last = [dead[0] - 1, self.last[1]]
            value = dict(cut="cpu")
            return value, self.event("receipt", result=value)

    key = [0, 0, 1, 2, 2]
    for c1, q, seconds in BOX_STAGES:
        for parent in (False, True):
            t = Timeout()
            bound = seconds - 1 if parent else PARENT_LIMIT[0]
            stop = ck.deadline(t.last, bound, PARENT_LIMIT[1])
            got, late = ck.trial(t, X, key, "", "C", q, c1, seconds, stop)
            need(
                got is None
                and late == parent
                and t.rows[-1]["type"] == "discard"
                and t.rows[-1]["reason"] == ("task" if parent else "stage"),
                "discard",
            )
    print("three stage deadlines and earlier parent deadlines OK")


def test():
    limits()
    with tempfile.TemporaryDirectory() as tmp, patch.object(ck, "jobs", synthetic):
        path = Path(tmp) / "mock"
        for phase, bad in [(1, False), (1, True), (2, False)]:
            rows, v = run(phase, bad)
            need(v == ({1: not bad, 2: "NEXT_DESIGN"}[phase]), v)

            def replay():
                path.write_text("".join(dump(row) + "\n" for row in rows))
                need(ck.replay(path, "test", phase)[2] == v, "replay")

            replay()
            print("synthetic", phase, "gate", v)
            if phase != 2:
                continue

            def corrupt(tag, mutation, reason):
                n = next(i for i, a in enumerate(rows) if a["type"] == tag)
                keep = copy.deepcopy(rows[n])
                mutation(rows[n])
                try:
                    replay()
                except (ValueError, StopIteration, KeyError):
                    print("rejected", reason)
                else:
                    raise AssertionError(reason)
                rows[n] = keep

            corrupt("begin", lambda a: a["geometry"].update(seam="w=0"), "seam")
            corrupt("box", lambda a: a["X"][0].reverse(), "box")
            corrupt("attempt", lambda a: a.update(label="R"), "order")
            corrupt("attempt", lambda a: a.update(seconds=3), "limit")
            corrupt("receipt", lambda a: a.update(clock=[10**14, 10**14]), "clock")
            corrupt("receipt", lambda a: a["result"]["assembly"].update(cap="1"), "cap")
            corrupt(
                "receipt",
                lambda a: a["result"]["rows"][0]["raw"].update(mx=["1", "1"]),
                "quadrature",
            )
            corrupt(
                "receipt",
                lambda a: a["result"]["assembly"].update(interval=["1", "1"]),
                "value",
            )
            corrupt("node", lambda a: a.update(state="C"), "leaf")
            corrupt("parent_end", lambda a: a.update(opened=0), "tree")
            corrupt("parent_summary", lambda a: a.update(covered=11), "summary")
            rows.pop()
            try:
                replay()
            except StopIteration:
                print("rejected truncation")
            else:
                raise AssertionError("truncation")
    # Exact auxiliary cancellation on a single synthetic cell and fixed radial cap formulas.
    for dim in (1, 2):
        Y = X[:3] + [(F(0), F(1, 32))]
        key = [0, 0, 1, 2 if dim == 1 else 1, 0]
        data = [
            dict(
                args=[p, d, encode(A)],
                raw=dict(
                    sum=["0", "2"] if d >= 0 else ["1", "1"],
                    fb=["0", "0"],
                    mx=["0", "0"],
                    my=["0", "0"],
                    panels=64,
                    fallback=0,
                ),
            )
            for p, w, d, A in tasks(Y, key, "C", False)
        ]
        need(len(data) == 1 + dim, "single cell")
        need(
            span(assemble(Y, key, "C", 6, False, data)["interval"])
            == add(point(1), sym(F(dim, 4))),
            "auxiliary",
        )
    print("auxiliary midpoint error OK")


if __name__ == "__main__":
    test()
