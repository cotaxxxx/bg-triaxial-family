"""Consolidate replayed centre/outer ledgers. No sign decisions in this module."""

from routes import *
from collections import Counter

RULE = {"H": "1", "e2": "2", "Hu": "3"}


def boxstr(values):
    return list(map(str, values))


def blanks(x):
    return dict(
        parent=list(x),
        regime=("centre", "middle", "pole")[geometry.region(x[3])],
        rules={"1": 0, "2": 0, "3": 0},
        issues=[],
        remaining=[],
    )


def ancestry(data, path):
    # Keep authorizing source path. A closed ancestor also encloses its descendants.
    intervals = {}
    for label, raw in [("H", "H"), ("e2", "e2"), ("U", "Hu")]:
        intervals[label] = None
        for depth in range(len(path), -1, -1):
            prefix = path[:depth]
            v = data.get(prefix, {}).get(raw)
            if v is not None:
                intervals[label] = {"interval": v, "source_path": prefix}
                break
    return intervals


def gap(row, status, box, path="", data=None):
    if status not in row["issues"]:
        row["issues"].append(status)
    row["remaining"].append(
        dict(status=status, path=path, box=boxstr(box), last=ancestry(data or {}, path))
    )


def finish(row):
    row["issues"].sort()
    row["closed"] = not row["issues"]
    require(not row["closed"] or sum(row["rules"].values()) > 0, "empty success")
    return row


def unstarted(x, status="NOT_RUN"):
    v = blanks(x)
    gap(v, status, geometry.geometry(x))
    return finish(v)


def read(file):
    with file.open() as fp:
        yield from map(json.loads, fp)


def centre_rows(x, file, end):
    data = {}
    leaves = []
    count = 0
    for r in read(file):
        if r["type"] != "box":
            continue
        path = r["path"]
        data[path] = {"Hu": r["U"]}
        status = r["status"]
        if status == "COVERED":
            count += 1
        elif status != "SPLIT":
            leaves.append(
                (
                    path,
                    "DEPTH_LIMIT" if status == "UNRESOLVED" else status,
                    tuple(map(F, r["box"])),
                )
            )
    for path in end["frontier"]:
        b = plan.shape(x)
        for depth, bit in enumerate(path):
            i = 2 * (depth % 2)
            mid = (b[i] + b[i + 1]) / 2
            pos = i + int(bit == "0")
            b = b[:pos] + (mid,) + b[pos + 1 :]
        leaves.append((path, end["state"], b))
    if end["state"] == "BUDGET" and not leaves:
        leaves.append(("", "BUDGET", plan.shape(x)))
    rows = []
    for parent in shapes(x):
        v = blanks(parent)
        a, b = geometry.geometry(parent)[4:]
        v["rules"]["3"] = count
        v["fallback_panels_shape"] = end["fallback_panels"]
        for path, status, box in leaves:
            require(box[4:] == (F(0), F(1, 4)), "lost all-radius slab")
            gap(v, status, (*box[:4], a, b), path, data)
        require(
            (not v["remaining"]) == (list(parent) in end["parents"]),
            "parent projection",
        )
        rows.append(finish(v))
    return rows


def outer_rows(x, file, end):
    v = blanks(x)
    data = {}
    for r in read(file):
        if r["type"] != "node":
            continue
        status = r["status"]
        path = r["path"]
        require(status != "INHERITED", "inheritance")
        if status == "COVERED":
            v["rules"][RULE[r["rule"]]] += 1
        elif status == "SPLIT":
            data[path] = r["accepted"]
        else:
            data[path] = r.get("accepted", {})
            gap(v, status, r["box"], path, data)
    require((not v["remaining"]) == (end["statuses"] == ["COVERED"]), "outer status")
    return [finish(v)]


def collect(x, folder, identity):
    file = folder / basename(x)
    end = verify_task(x, file, identity)
    rows = (centre_rows if len(x) == 3 else outer_rows)(x, file, end)
    return end, rows


def summary(records):
    require(sorted(records) == ALL, "1024 unique parent rows required")
    groups = {
        k: []
        for k in (
            "COVERED",
            "BUDGET",
            "DEPTH_LIMIT",
            "BOX_LIMIT",
            "NOT_RUN",
            "COUNTEREXAMPLE_CANDIDATE",
            "INVALID",
            "PARTIAL",
            "INCONSISTENT",
            "UNRESOLVED",
        )
    }
    rules = Counter()
    for x in ALL:
        row = records[x]
        require(list(x) == row["parent"], "parent ID")
        rules.update(row["rules"])
        for label in (["COVERED"] if row["closed"] else row["issues"]):
            groups[label].append(list(x))
    return dict(
        grade="DIAGNOSTIC_ONLY",
        root_count=None,
        rule_totals=dict(rules),
        counts={k: len(v) for k, v in groups.items()},
        groups=groups,
        coverage_complete=len(groups["COVERED"]) == 1024,
    )


def write_reports(out, records):
    info = summary(records)
    save(out / "summary.json", info)
    with (out / "parents.jsonl").open("x") as fp, (out / "parents.csv").open(
        "x"
    ) as table:
        print("axis,j,l,k,regime,status,rule1,rule2,rule3,remaining", file=table)
        for x in ALL:
            r = records[x]
            print(run.dump(r), file=fp)
            print(
                *x,
                r["regime"],
                "|".join(r["issues"]) or "COVERED",
                *[r["rules"][str(i)] for i in (1, 2, 3)],
                len(r["remaining"]),
                sep=",",
                file=table
            )
    return info
