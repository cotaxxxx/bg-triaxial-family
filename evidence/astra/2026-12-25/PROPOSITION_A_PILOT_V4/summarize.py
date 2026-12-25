"""Read only saved journals; no numerical kernel calls."""

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import itertools, json, sys
from geometry import ALL, region, key, jobs, jobid, geometry
from run import write_json

ZONE = ["center", "middle", "pole"]


def main(result, out):
    run = json.loads((result / "run.json").read_text())
    groups = {}
    details = {}
    extra = []
    chosen = {}
    sample = jobs("pilot")
    for i, j, z in itertools.product((1, 2), range(4), range(3)):
        population = [x for x in ALL if x[:2] == (i, j) and region(x[3]) == z]
        picked = [r for r, kind, _ in sample if kind == "parent" and r in population]
        chosen[(i, j, z)] = (len(population), set(picked))
        groups[(i, j, z)] = dict(
            axis=i,
            shape_group=j,
            zone=ZONE[z],
            population=len(population),
            parents=0,
            fully_covered=0,
            cutoffs={},
            cutoff_reasons={},
            residual_count=0,
            residual_depths={},
            residual_hull=None,
            decisions={},
            decision_depths={},
            parent_costs=[],
            opened=0,
            cpu_s=0,
            stage_cpu_by_method={},
            stage_calls_by_method={},
            random_sample_costs=[],
        )

    def bump(d, k, n=1):
        d[k] = d.get(k, 0) + n

    def hull(old, b):
        b = list(map(F, b))
        if old is not None:
            a = list(map(F, old))
            b = [(min if k % 2 == 0 else max)(a[k], b[k]) for k in range(6)]
        return list(map(str, b))

    for r, kind, b in jobs("pilot"):
        ident = jobid(r, kind)
        i, j, l, k = r
        z = region(k)
        g = groups[(i, j, z)]
        actual = run["jobs"].get(ident)
        data = []
        if actual:
            data = [
                json.loads(x)
                for x in (result / (ident + ".jsonl")).read_text().splitlines()
            ]
        leaves = [x for x in data if x.get("type") == "node" and x["status"] != "SPLIT"]
        residual = [x for x in leaves if x["status"] not in ("COVERED", "INHERITED")]
        if not actual:
            residual = [
                dict(
                    box=list(map(str, b)),
                    depth=0,
                    status="NOT_RUN",
                    reason="campaign stopped",
                )
            ]
        fully = (
            bool(actual)
            and set(actual["statuses"]) <= {"COVERED", "INHERITED"}
            and bool(leaves)
        )
        cost = actual["seconds"][0] if actual else None
        censored = not fully
        d = dict(
            id=ident,
            root=r,
            kind=kind,
            fully_covered=fully,
            cpu_s=cost,
            cpu_is_lower_bound=censored,
            opened=actual["opened"] if actual else 0,
            stages=actual["stages"] if actual else 0,
            residuals=[
                {k: x[k] for k in ("box", "depth", "status", "reason") if k in x}
                for x in residual
            ],
            statuses=actual["statuses"] if actual else ["NOT_RUN"],
            leaf_decisions={},
            stage_cpu_by_method={},
            stage_calls_by_method={},
        )
        d["first_split_cpu"] = next(
            (
                x["parent_cpu"]
                for x in data
                if x["type"] == "node" and x["status"] == "SPLIT"
            ),
            None,
        )
        d["stage_cuts"] = [
            (x["path"], x["n"], x["method"], x["stage_cpu"])
            for x in data
            if x["type"] == "cut"
        ]
        d["max_depth"] = max(
            (x["depth"] for x in data if x["type"] == "node"), default=None
        )
        for x in data:
            if x.get("type") == "stage":
                m = x["method"] + ":q" + str(x["n"])
                bump(d["stage_cpu_by_method"], m, x["seconds"][0])
                bump(d["stage_calls_by_method"], m)
        for x in leaves:
            if x["status"] == "COVERED":
                bump(d["leaf_decisions"], x["inequality"])
            elif x["status"] == "INHERITED":
                bump(d["leaf_decisions"], "inherit/" + x["scope"])
        details[ident] = d
        if kind != "parent":
            extra.append(d)
            continue
        g["parents"] += 1
        g["fully_covered"] += int(fully)
        g["opened"] += d["opened"]
        g["cpu_s"] += cost or 0
        g["parent_costs"].append(
            dict(id=ident, cpu_s=cost, lower_bound=censored, opened=d["opened"])
        )
        for k, v in d["stage_cpu_by_method"].items():
            bump(g["stage_cpu_by_method"], k, v)
        for k, v in d["stage_calls_by_method"].items():
            bump(g["stage_calls_by_method"], k, v)
        for status in d["statuses"]:
            if status not in ("COVERED", "INHERITED"):
                bump(g["cutoffs"], status)
        for x in residual:
            bump(
                g["cutoff_reasons"],
                x["status"] + ":" + x.get("reason", "fixed depth/box limit"),
            )
            g["residual_count"] += 1
            bump(g["residual_depths"], str(x["depth"]))
            g["residual_hull"] = hull(g["residual_hull"], x["box"])
        for x in leaves:
            rule = (
                x.get("inequality")
                if x["status"] == "COVERED"
                else "inherit/" + x["scope"]
                if x["status"] == "INHERITED"
                else None
            )
            if rule:
                bump(g["decisions"], rule)
                bump(g["decision_depths"].setdefault(rule, {}), str(x["depth"]))
        if r in chosen[(i, j, z)][1]:
            g["random_sample_costs"].append(
                dict(id=ident, cpu_s=cost, lower_bound=censored)
            )
        else:
            extra.append(d)
    total = 0
    complete = True
    lower = False
    for k, g in groups.items():
        g["mean_cpu_per_opened_box"] = g["cpu_s"] / g["opened"] if g["opened"] else None
        costs = g["random_sample_costs"]
        known = len(costs) == 2 and all(x["cpu_s"] is not None for x in costs)
        g["projection_cpu_s"] = (
            g["population"] * sum(x["cpu_s"] for x in costs) / 2 if known else None
        )
        g["projection_is_lower_bound"] = any(x["lower_bound"] for x in costs)
        complete &= known
        lower |= g["projection_is_lower_bound"]
        total += g["projection_cpu_s"] or 0
    write_json(
        out,
        dict(
            grade="DIAGNOSTIC_ONLY",
            pilot_pass_fail_line=None,
            groups=list(groups.values()),
            parents_and_diagnostics=details,
            mandatory_additions_excluded_from_mean=extra,
            projection_1024_cpu_s=total if complete else None,
            projection_is_lower_bound=lower or not complete,
            partial_strata_sum_cpu_s=total,
            projection_cpu_h=total / 3600 if complete else None,
            comparison_budget_cpu_h=96,
            notes="Projection uses only 48 fixed stratified parents. Unfinished costs are lower bounds, not completion forecasts. Extra costs, structural replay and independent audit excluded. No global conclusion.",
        ),
    )


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
