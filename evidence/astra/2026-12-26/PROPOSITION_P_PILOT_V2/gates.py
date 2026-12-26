"""Only registered out-of-sample shapes. No call to the pilot supervisor."""

from worker import *
import sys


def gate(s, t, r, w, i, k, m):
    X = list(map(point, [s, t, r, w]))
    outside(X)
    key = [-1, -1, i, k, m]
    values = {}
    rec = []
    start = clock()
    for name in ("C", "R"):
        for q in (14, 16):
            a = clock()
            got = evaluate(
                X, key, name, q, False, [a[0] + 200 * NS, start[1] + 2025 * NS]
            )
            elapsed = [(v - u) / NS for v, u in zip(clock(), a)]
            rec.append(dict(name=name, q=q, elapsed=elapsed, result=got))
            if "cut" not in got and elapsed[0] < 200:
                values[name] = meet(values.get(name), span(got["assembly"]["interval"]))
    dur = [(v - u) / NS for v, u in zip(clock(), start)]
    ok = (
        len(values) == 2
        and wid(values["C"]) <= F(1, 64)
        and wid(values["R"]) <= F(1, 16)
        and dur[0] < 810
        and dur[1] < 2025
    )
    print(
        dump(
            dict(
                X=encode(X),
                axis=i,
                kind=route(key),
                actual=method(X, key),
                widths={l: float(wid(v)) for l, v in values.items()},
                elapsed=dur,
                ok=ok,
                receipts=rec,
            )
        ),
        flush=True,
    )


if __name__ == "__main__":
    for v in [
        ("3/10", "1/3", 1, 2, 2),
        ("3/10", 0, 2, 2, 0),
        ("1/8", "1/32", 1, 1, 0),
        ("5/8", "1/32", 2, 3, 0),
    ]:
        gate("8/5", "11/10", *v)
