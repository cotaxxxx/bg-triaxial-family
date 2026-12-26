"""Compare the final narrow C,R intervals with fixed-frame, full-sphere gradients."""

from integrals import *

for file in ["widths", "rim", "outer"]:
    for l in open("dev/" + file + ".jsonl"):
        row = json.loads(l)
        X = list(map(span, row["X"]))
        outside(X)
        s, t, r, w = [float(mid(x)) for x in X]
        values = {}
        for a in row["receipts"]:
            label = a["name"]
            values[label] = meet(
                values.get(label), span(a["result"]["assembly"]["interval"])
            )
        for n in ([384, 512] if r == 1 else [96, 128]):

            def val(z):
                return cross(s, t, r, z, row["axis"], n)

            y = val(w) if w else (4 * val(1 / 2048) - val(1 / 1024)) / 3
            for name, v in zip(["C", "R"], y):
                lo, hi = values[name]
                print(
                    dump(
                        dict(
                            X=row["X"],
                            i=row["axis"],
                            n=n,
                            label=name,
                            v=fmt(values[name]),
                            ref=float(v),
                            ok=lo <= F(float(v)) <= hi,
                        )
                    ),
                    flush=True,
                )
