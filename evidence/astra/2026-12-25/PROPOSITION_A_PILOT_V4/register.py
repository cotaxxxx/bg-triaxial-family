from geometry import *


def save(p, x):
    with open(p, "x") as fp:
        json.dump(x, fp, sort_keys=True, indent=1)


new, arc, log = selection()
save("inputs/ranks.json", log)
save("inputs/pilot.json", manifest("pilot"))
avoid = {r for r, k, b in old_jobs("pilot") + jobs("pilot")}
dev = []
for i, l, k, path in [
    (1, 0, 6, "010"),
    (1, 4, 0, "010010010"),
    (1, 4, 0, "010010011"),
    (2, 5, 0, "110110110"),
    (2, 5, 0, "110110111"),
    (1, 3, 15, "101101101"),
    (2, 4, 15, "111111111"),
    (2, 6, 7, "010101010"),
]:
    r = next((i, j, l, k) for j in (2, 1, 3, 0) if (i, j, l, k) not in avoid)
    p = b = geometry(r)
    for bit in path:
        b = daughters(b, p)[2 + int(bit)]
    dev.append(
        dict(
            root=r,
            path=path,
            box=list(map(str, b)),
            expanded=list(map(str, (*b[:4], 0, b[5]))) if k == 0 else None,
        )
    )
save(
    "DEV_BOXES.json",
    dict(
        boxes=dev,
        scope="Only listed boxes, center extensions and their midpoints. q6 direct, q10 E-only, positive-radius joint comparison, interior q10/14/16, pole q10, independent center checks and cutoff/replay tests. DIAGNOSTIC_ONLY",
    ),
)
print(len(new), arc, dev)
