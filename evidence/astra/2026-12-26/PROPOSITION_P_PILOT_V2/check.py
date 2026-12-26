"""Read-only protocol interpreter. No compiler, kernel or production runner imports."""

from ledger import *
import sys

NS = 10**9


def deadline(start, c, w):
    return [start[0] + c * NS, start[1] + w * NS]


def earlier(a, b):
    return list(map(min, a, b))


def hit(a, b):
    return any(u >= v for u, v in zip(a, b))


def shape_gate():
    for G in S, T, R, W:
        need(all(a < b for a, b in zip(G, G[1:])), "grid")
    need(
        [S[0], S[-1], T[0], T[-1], R[0], R[-1], W[0], W[-1]]
        == [1, F(16, 5), 1, 6, 0, 1, 0, 1],
        "edges",
    )
    for (key, P), (key2, X) in zip(jobs(1), jobs(2), strict=True):
        need(
            key == key2 and all(a <= v == u <= b for (v, u), (a, b) in zip(P, X)),
            "point",
        )
        # The two sectors have the same radial face at w=1 and both contain their axes at w=0.
        need(key[2] in (1, 2) and X[2][0] > 0, "sector")
    return dict(
        grid=[list(map(str, G)) for G in (S, T, R, W)],
        sectors=[1, 2],
        seam="w=1",
        centre="r=0",
        orientation="q_j/q_i",
    )


class Reader:
    def __init__(self, fp):
        self.it = map(json.loads, fp)
        self.last = [0, 0]

    def pop(self):
        row = next(self.it)
        now = row["clock"]
        need(
            len(now) == 2
            and all(type(t) == int and t >= u for t, u in zip(now, self.last)),
            "clock",
        )
        self.last = now
        return row

    def event(self, tag, **fields):
        row = self.pop()
        need(
            dump(row) == dump(dict(type=tag, clock=self.last, **fields)),
            ("replay", tag),
        )
        return self.last

    def stage(self, X, key, label, q, c1, dead):
        row = self.pop()
        need(
            row["type"] == "receipt" and set(row) == {"clock", "type", "result"},
            "receipt",
        )
        return row["result"], self.last

    def done(self):
        need(next(self.it, None) is None, "trailing data")


def trial(t, X, key, path, label, q, c1, seconds, stop):
    start = t.event("attempt", path=path, label=label, q=q, c1=c1, seconds=seconds)
    if hit(start, stop):
        return None, True
    limit = earlier(stop, deadline(start, seconds, 10**9))
    raw, last = t.stage(X, key, label, q, c1, limit)
    over = hit(last, limit)
    if "cut" in raw:
        need(raw["cut"] in ("cpu", "wall", "setup") and over, ("early cut", path))
    if over:
        t.event("discard", path=path, reason="task" if hit(last, stop) else "stage")
        return None, hit(last, stop)
    need(set(raw) == {"rows", "assembly"}, "stage keys")
    rec = assemble(X, key, label, q, c1, raw["rows"])
    need(dump(rec) == dump(raw["assembly"]), "assembly")
    return span(rec["interval"]), False


def points(t, start):
    end = deadline(start, 10000, 25000)
    good = True
    done = 0
    for key, X in jobs(1):
        if hit(t.last, end):
            break
        if hit(t.event("ready"), end):
            break
        a = t.event("point", key=key, X=encode(X))
        stop = earlier(deadline(a, 810, 2025), end)
        vals = {}
        late = False
        for label in ("C", "R"):
            for q in (14, 16):
                v, late = trial(t, X, key, "", label, q, False, 200, stop)
                if v is not None:
                    vals[label] = meet(vals.get(label), v)
                if late:
                    break
            if late:
                break
        b = t.event(
            "point_end",
            intervals={k: fmt(v) for k, v in vals.items()},
            widths={k: str(wid(v)) for k, v in vals.items()},
            warning="C" in vals and vals["C"][1] <= 0,
        )
        good &= (
            not hit(b, stop)
            and len(vals) == 2
            and wid(vals["C"]) <= F(1, 64)
            and wid(vals["R"]) <= F(1, 16)
        )
        done += 1
    ok = good and done == 12 and not hit(t.last, end)
    t.event("point_summary", passed=ok, count=done)
    return ok


def quantities(depth):
    return (
        ("C",) if depth < 4 else ("C", "R") if depth < 8 else ("C", "R", "C+R", "C-R")
    )


def assess(t, X, key, path, stop, flags):
    if hit(t.last, stop):
        return "BUDGET", {}
    if inherit(X):
        return "INHERITED", {}
    vals = {}
    for label in quantities(len(path)):
        direct = None
        for c1, q, seconds in [(False, 10, 8), (True, 10, 24), (True, 14, 40)]:
            value, late = trial(t, X, key, path, label, q, c1, seconds, stop)
            if late and label == "C" and not c1:
                flags.add("need_C1")
            if late:
                return "BUDGET", vals
            if label == "C" and not c1:
                direct = value
                if value is None or not strict(value):
                    flags.add("need_C1")
            if value is None:
                continue
            v = meet(vals.get(label), value)
            vals[label] = v
            if label == "C":
                if v[1] <= 0:
                    flags.add("nonpositive")
                if c1 and (
                    strict(v) or direct is not None and 2 * wid(v) <= wid(direct)
                ):
                    flags.add("gain")
            if strict(v):
                return label, vals
    if len(path) < 12:
        return "SPLIT", vals
    if len(vals) == 4 and all(wid(vals[k]) <= F(1, 256) for k in ["C", "R"]):
        flags.add("narrow")
    return "DEPTH", vals


def verdict(done, allflags, global_cut):
    flags = set().union(*allflags)
    if global_cut:
        return "GLOBAL_BUDGET"
    if "nonpositive" in flags or sum("narrow" in v for v in allflags) >= 2:
        return "REVIEW_FORMULA"
    if (
        len(done) == 12
        and sum(done) >= 8
        and sum(done[:6]) >= 4
        and any(done[:2])
        and ("need_C1" not in flags or "gain" in flags)
    ):
        return "NEXT_DESIGN"
    return "REVIEW_COST_OR_WIDTH"


def parents(t, start):
    end = deadline(start, 4400, 11000)
    done = []
    allflags = []
    for key, X in jobs(2):
        if hit(t.last, end):
            break
        if hit(t.event("ready"), end):
            break
        a = t.event("parent", key=key, X=encode(X))
        stop = earlier(deadline(a, 330, 825), end)
        stack = [("", X)]
        n = 0
        flags = set()
        gaps = []
        while stack:
            if n >= 8191:
                raise ValueError("unvisited beyond tree cap")
            if hit(t.last, stop):
                break
            path, b = stack.pop()
            n += 1
            need(n <= 8191, "tree overflow")
            t.event("box", path=path, X=encode(b))
            state, vals = assess(t, b, key, path, stop, flags)
            stamp = t.event(
                "node",
                path=path,
                state=state,
                accepted={k: fmt(v) for k, v in vals.items()},
            )
            if state == "SPLIT":
                left, right = split(b, X)
                need(
                    sum(x != y for x, y in zip(left, right)) == 1
                    and all(
                        x == y == z or x[0] == z[0] < x[1] == y[0] < y[1] == z[1]
                        for x, y, z in zip(left, right, b)
                    ),
                    "seam",
                )
                stack.extend([(path + "1", right), (path + "0", left)])
            elif state in ("DEPTH", "BUDGET"):
                gaps.append(path)
            if hit(stamp, stop):
                break
        late = hit(t.last, stop)
        closed = not (stack or gaps or late)
        t.event(
            "parent_end",
            key=key,
            closed=closed,
            gaps=gaps,
            frontier=[(p, encode(b)) for p, b in stack],
            late=late,
            opened=n,
            flags=sorted(flags),
        )
        done.append(closed)
        allflags.append(flags)
    result = verdict(done, allflags, hit(t.last, end))
    t.event("parent_summary", decision=result, covered=sum(done), all12=sum(done) == 12)
    return result


def replay(path, ident, phase):
    with path.open() as fp:
        r = Reader(fp)
        start = r.event("begin", identity=ident, phase=phase, geometry=shape_gate())
        result = (points if phase == 1 else parents)(r, start)
        r.done()
        return start, r.last, result


def check(out):
    meta = json.loads((out / "identity.json").read_text())
    freeze(meta["frozen"])
    need(
        meta["bundle"] != meta["approval"]
        and meta["approval"] not in (SCOPE, PARENT)
        and meta["scope"] == SCOPE
        and meta["grade"] == "DIAGNOSTIC_ONLY"
        and meta["binary"] == digest(out / "p")
        and meta["ruling"] == digest(out / "approval.md"),
        "identity",
    )
    authorization((out / "approval.md").read_text(), meta["bundle"], meta["frozen"])
    ident = digest(out / "identity.json")
    summary = json.loads((out / "result.json").read_text())
    need(json.loads((out / "gate.json").read_text()) == summary["1"], "saved gate")
    previous = [0, 0]
    for i in (1, 2):
        file = out / f"phase{i}.jsonl"
        a, b, value = replay(file, ident, i)
        need(all(v >= u for v, u in zip(a, previous)), "clock reversal")
        gate = summary[str(i)]
        previous = gate["checked"]
        need(
            len(previous) == 2
            and all(type(v) == int and v >= u for v, u in zip(previous, b))
            and gate["hash"] == digest(file),
            "gate",
        )
        expected = (
            "GLOBAL_BUDGET"
            if hit(previous, deadline(a, *[(10000, 25000), (4400, 11000)][i - 1]))
            else value
        )
        need(dump(gate["decision"]) == dump(expected), "decision")
        if i == 1 and expected is not True:
            need(
                not (out / "phase2.jsonl").exists() and "2" not in summary,
                "gate bypass",
            )
            break
    need(summary["identity"] == ident, "receipt identity")
    return summary


def authorization(text, bundle, pin):
    need(
        all(
            line in text.splitlines()
            for line in [
                "APPROVE PROPOSITION_P_PILOT_V2 ONCE",
                "BUNDLE " + bundle,
                "FROZEN " + pin,
            ]
        ),
        "execution ruling mismatch",
    )


if __name__ == "__main__":
    print(dump(check(Path(sys.argv[1]))))
