"""Registered component diagnostics only; no DFS or campaign."""

from geometry import *
from run import invoke, centre_node, Stop
from bounds import R, strings
from locate import shape


def devboxes():
    b = geometry((1, 0, 2, 1))
    for _ in range(12):
        b = daughters(b, geometry((1, 0, 2, 1)))[2]
    return b, (*shape(8, F(128, 87), F(329, 128), (1, 0, 2, 0)), F(0), R)


if __name__ == "__main__":
    b, c = devboxes()
    with open("dev/units.jsonl", "x") as fp:
        for q in (6, 10, 14, 16):
            mid = None
            for method in (
                ["direct"]
                if q == 6
                else (
                    ["E", "two", "Q", "C1"]
                    if q == 10
                    else ["Q", "point-E", "point-C1", "C1", "point-two"]
                )
            ):
                x = (*b[:4], F(0), b[5]) if method in ("E", "point-E") else b
                boxes = (
                    [(*b[:4], F(0), b[5] / 2), (*b[:4], b[4] / 2, b[5])]
                    if "two" in method
                    else [x]
                )
                for box in boxes:
                    task = dict(method=method, n=q, axis=1)
                    rec = dict(task=task, box=strings(box))
                    try:
                        d, t = invoke(
                            task,
                            strings(box),
                            (30, 60),
                            mid if method == "C1" else None,
                        )
                        if method == "point-C1":
                            mid = d
                        rec.update(raw=d, seconds=t)
                    except Stop as ex:
                        rec.update(error=vars(ex))
                    print(json.dumps(rec), file=fp, flush=True)
                    print(q, method, rec.get("seconds", rec.get("error")), flush=True)
    with open("dev/leading.jsonl", "x") as fp:
        cache = {}
        for k in (0, 1):
            x = (*c[:4], R * k / 4, R * (k + 1) / 4)
            root = (1, 0, 2, 0)
            b = geometry(root)
            path = ""
            while b != x:
                _, _, l, r = daughters(b, geometry(root))
                take = all(l[j] <= x[j] and x[j + 1] <= l[j + 1] for j in (0, 2, 4))
                b = l if take else r
                path += "0" if take else "1"
                assert len(path) <= 8

            def emit(row):
                print(json.dumps(row), file=fp, flush=True)

            print(path, centre_node(root, path, b, cache, emit, lambda: (120, 300)))
