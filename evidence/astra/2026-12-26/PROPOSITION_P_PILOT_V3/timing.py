"""Development diagnostics on predeclared shapes only."""

from worker import *
import sys

BOXES = {
    "corner": (5, [("93/40", "13/5"), ("91/16", 6), ("31/32", 1)]),
    "band": (3, [("8/5", "15/8"), (1, "21/16"), ("1/2", "5/8")]),
    "centre": (1, [("8/5", "15/8"), (1, "21/16"), ("262145/2097152", "1/4")]),
}
STAGES = BOX_STAGES


def box(name):
    k, axes = BOXES[name]
    X = list(map(span, axes + [(0, "1/32")]))
    outside(X)
    need(
        [wid(x) for x in X] == [F(11, 40), F(5, 16), (R[k + 1] - R[k]) / 2, F(1, 32)],
        "size",
    )
    return X, [-1, -1, 1, k, 0]


def run(name):
    X, key = box(name)
    for c1, q, seconds in STAGES:
        a = clock()
        res = evaluate(X, key, "C", q, c1, [a[0] + seconds * NS, a[1] + 2500 * NS])
        elapsed = [v - u for v, u in zip(clock(), a)]
        print(
            dump(
                dict(
                    name=name,
                    key=key,
                    X=encode(X),
                    c1=c1,
                    q=q,
                    seconds=seconds,
                    ns=elapsed,
                    result=res,
                )
            ),
            flush=True,
        )


if __name__ == "__main__":
    for name in sys.argv[1:]:
        run(name)
