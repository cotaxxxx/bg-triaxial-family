"""Synthetic receipts only. No point integrations."""

from check import *


def reject(f, *args):
    try:
        f(*args)
    except (ValueError, AssertionError):
        return
    raise AssertionError("accepted invalid input")


cells = verify()
rows = []
for rep, i, j, t, r, b in schedule(cells):
    rows.append(
        dict(
            rep=rep,
            i=i,
            j=j,
            tag=t,
            r=float(r),
            beta=float(b),
            shape=cells[i]["shape"],
            quad=0.1,
            ns=10**9,
            clock=(len(rows) + 1) * 10**9,
            lo=-1e-6,
            hi=1e-6,
            width=1e-6,
            reference=0,
        )
    )
assert len(rows) == 513
assert (
    abs(
        replay(cells, rows)["hours"]
        - (1.15 * sum(d["N"] for d in base["rows"]) + base["cpu"]) / 3600
    )
    < 1e-10
)
reject(replay, cells, rows[:-1])
for key, value in [
    ("width", 2**-15),
    ("reference", 1),
    ("clock", 14400 * 10**9),
    ("rep", 1),
]:
    reject(replay, cells, [dict(rows[0], **{key: value})] + rows[1:])
for t in ("old", "cut"):
    reject(
        replay,
        cells,
        [
            dict(d, lo=1, hi=1.000002, reference=1.000001) if d["tag"] == t else d
            for d in rows
        ],
    )
reject(authorization, "", "x", "y")
reject(safe, "16/5", "6")
reject(safe, "31/20", "9/4")
print("synthetic PASS")
