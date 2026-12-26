"""Recompute inclusion, the single-cell corrections and every timing gate."""

from timing import BOXES, box
from ledger import *


def read(name):
    return list(
        map(json.loads, (HOME / "dev" / f"{name}.jsonl").read_text().splitlines())
    )


def verify():
    need(sum(l[0] for l in PHASE_LIMITS) == 14400, "total")
    need(
        POINT_LIMIT[0] > 4 * POINT_STAGE
        and PARENT_LIMIT[0] > sum(s for _, _, s in BOX_STAGES),
        "limits",
    )
    for limits, unit in zip(PHASE_LIMITS, [POINT_LIMIT, PARENT_LIMIT]):
        need(all(x > 12 * y for x, y in zip(limits, unit)), "phase")
    expected = {
        (i, k, label, p, d, a, b)
        for i, k, label, p in product(
            [1, 2], [1, 2], ["C", "R", "C+R", "C-R"], range(-1, 4)
        )
        for d in range(4, 4 + k)
        for a, b in [("3/8", "5/8"), ("1/2", "1/2")]
    }
    for row in read("aux"):
        X = row["X"]
        outside(list(map(point, X[:4])))
        expected.remove(tuple(row["meta"] + X[-2:]))
        lo, hi = span(row["interval"])
        need(row["ok"] and lo <= F(row["reference"]) <= hi, "aux inclusion")
    need(not expected, "missing comparison")
    gradients = iter(read("gradients"))
    print("|開発箱|段|角積分数|CPU秒|CPU枠|経過秒|完了|全幅|")
    print("|---|---|---:|---:|---:|---:|---|---:|")
    for name in BOXES:
        X, key = box(name)
        values = []
        for n in (192, 384):
            g = next(gradients)
            need((g["name"], g["n"]) == (name, n), "gradient")
            values.append(F(g["C"]))
        whole = None
        cpu = wall = 0
        for row, (c1, q, secs) in zip(read(name), BOX_STAGES, strict=True):
            need(
                [row[t] for t in ["name", "X", "key", "c1", "q", "seconds"]]
                == [name, encode(X), key, c1, q, secs],
                "metadata",
            )
            u, v = row["ns"]
            need(0 < u < secs * 10**9 and v > 0 and "cut" not in row["result"], "time")
            cpu += u
            wall += v
            r = row["result"]
            rec = assemble(X, key, "C", q, c1, r["rows"])
            need(rec == r["assembly"], "replay")
            dims = 2 if name == "centre" else 1
            need(len(r["rows"]) == (1 + dims) * (5 if c1 else 1), "count")
            for p in (range(-1, 4) if c1 else [-1]):
                err = F(0)
                for j in range(dims):
                    one = r["rows"][(p + 1) * (dims + 1) + 1 + j]
                    # a derivative at b=1/2, b derivative over the full square
                    need(
                        one["args"][:2] == [p, 4 + j]
                        and one["args"][2][4:]
                        == encode(
                            [(F(0), F(1))] * (j + 1)
                            + [point("1/2")] * (dims - j - 1)
                            + [Z] * (2 - dims)
                        ),
                        "cell",
                    )
                    a = one["raw"]
                    err += (
                        wid(span(a["sum"]))
                        + wid(span(a["fb"]))
                        + 16 * (F(a["mx"][1]) + F(a["my"][1])) / 4**q
                    ) / 8
                need(
                    F(rec["components"][str(p)]["auxiliary"]) == err,
                    "single cell residual",
                )
            interval = span(rec["interval"])
            whole = meet(whole, interval)
            need(all(whole[0] <= y <= whole[1] for y in values), "gradient containment")
            print(
                f"|{name}|{'C1' if c1 else '直接'} q{q}|{len(r['rows'])}|{u/1e9:.3f}|{secs}|{v/1e9:.3f}|完了|{float(wid(interval)):.4g}|"
            )
        need(
            cpu < PARENT_LIMIT[0] * 10**9 and wall < PARENT_LIMIT[1] * 10**9,
            "aggregate time",
        )
    need(next(gradients, None) is None, "extra gradient")


if __name__ == "__main__":
    verify()
