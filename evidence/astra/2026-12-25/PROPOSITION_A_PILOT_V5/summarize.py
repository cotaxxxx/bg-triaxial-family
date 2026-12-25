"""Disjoint centre groups. A censored runtime is only a lower bound."""

import sys, json
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
from geometry import jobs, jobid
from run import write_json


def summary(folder):
    run = json.loads((folder / "run.json").read_text())
    groups = {k: Counter() for k in ("parent", "retry", "arc")}
    strata = defaultdict(list)
    details = {}
    for root, kind, b in jobs("pilot"):
        key = jobid(root, kind)
        group = groups[kind]
        report = run["jobs"].get(key)
        if report is None:
            group["missing"] += 1
            continue
        done = set(report["statuses"]) <= {"COVERED", "INHERITED"}
        cpu = report["seconds"][0]
        group["complete" if done else "unfinished"] += 1
        group["cpu"] += cpu
        if kind == "parent":
            strata[root[:2]].append(cpu)
        stats = Counter()
        remaining = []
        cost = 0
        last = {}
        upgrades = set()
        with (folder / (key + ".jsonl")).open() as fp:
            for line in fp:
                e = json.loads(line)
                typ = e["type"]
                if typ == "begin" or typ == "end":
                    continue
                if typ == "gate":
                    upgrades.update(e["task"]["point_floor"])
                elif typ == "reuse":
                    stats["reuse"] += 1
                elif typ in ("cut", "stage", "failure"):
                    name = e["task"]["method"]
                    q = e["task"]["n"]
                    stats[f"{typ}.{name}.q{q}"] += 1
                    cost += e["stage_cpu"] - last.get(q, 0)
                    last[q] = e["stage_cpu"]
                    if typ == "stage":
                        from schedule import verdict

                        sign = verdict(e["result"]["after"])
                        if sign == "H" and name in ("two", "point-two"):
                            stats["mean_H"] += 1
                        if sign and name.startswith("point-") and name[6:] in upgrades:
                            stats["floor_point_success"] += 1
                elif typ == "node":
                    if e["status"] == "SPLIT":
                        stats["split_cpu"] += cost
                    if e.get("rule") == "Hu" and F(e["box"][4]) == 0:
                        stats["origin_U"] += 1
                    if 16 in last and e["status"] != "COVERED":
                        remaining.append(
                            [
                                e["path"],
                                {
                                    k: str(F(h) - F(l))
                                    for k, (l, h) in e["accepted"].items()
                                },
                            ]
                        )
                    last = {}
                    cost = 0
                    upgrades = set()
        details[key] = dict(counts=stats, q16_remaining=remaining, report=report)
    valid = len(strata) == 8 and all(len(x) == 2 for x in strata.values())
    estimate = sum(sum(x) * 16 for x in strata.values()) if valid else None
    return dict(
        grade="DIAGNOSTIC_ONLY",
        groups=groups,
        details=details,
        fresh_by_axis_j={str(k): v for k, v in strata.items()},
        centre256_cpu_estimate=estimate,
        censored=bool(groups["parent"]["unfinished"]),
        root_count=None,
    )


if __name__ == "__main__":
    write_json(Path(sys.argv[2]), summary(Path(sys.argv[1])))
