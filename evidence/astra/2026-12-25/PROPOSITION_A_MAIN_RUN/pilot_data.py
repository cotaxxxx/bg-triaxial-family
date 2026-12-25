"""Offline pilot evidence. Only original result ledgers, pinned before opening."""

from routes import *
from zipfile import ZipFile
from statistics import median
from math import prod

V4ZIP = "a018228614fb98053709640ca51f99cf94d150979866d63b46eead460baaf4e4"
V6ZIP = "f21f8113d0c5c9233d44461be825f20bb8532bc7f355936f549aa963ec7214ba"


def archives(f4, f6):
    require(digest(Path(f4)) == V4ZIP and digest(Path(f6)) == V6ZIP, "pilot archives")
    z4, z6 = ZipFile(f4), ZipFile(f6)
    require(
        json.loads(z4.read("out/END.json"))["bundle_commit"] == V4
        and json.loads(z6.read("out/start.json"))["bundle"] == V6,
        "source",
    )
    return z4, z6


def estimate(z4, z6):
    stats = {}

    def report(a):
        return dict(n=len(a), sum=sum(a), median=median(a), maximum=max(a))

    v6 = json.loads(z6.read("out/run.json"))["rows"]
    require(len(v6) == 23 and all(r["state"] == "COVERED" for r in v6), "v6")
    actual = {tuple(r["shape"]): r["seconds"][0] for r in v6}

    def nodes(x):
        return prod(plan.dims(x)) // 2

    require(all(nodes(r["shape"]) == r["nodes"] for r in v6), "node counts")
    per = {x: v / nodes(x) for x, v in actual.items()}
    untested = [x for x in plan.ALL if x not in actual]
    rates = {x: median(t for y, t in per.items() if x[:2] == y[:2]) for x in untested}
    centre = sum(actual.values()) + sum(rates[x] * nodes(x) for x in untested)
    stats["centre"] = dict(
        observed=report(list(actual.values())),
        nodes=sum(map(nodes, plan.ALL)),
        median_rate=median(per.values()),
        max_rate=max(per.values()),
        estimated=centre,
        high_rate=sum(map(nodes, plan.ALL)) * max(per.values()),
    )
    jobs = json.loads(z4.read("out/result/run.json"))["jobs"]
    total = centre
    for z in [1, 2]:
        pool = {
            key: v
            for key, v in jobs.items()
            if geometry.region(int(key.split("_")[3])) == z
        }
        fresh = {key: v for key, v in pool.items() if key.endswith("_parent")}
        require(
            len(fresh) == 16
            and all(r["statuses"] == ["COVERED"] for r in fresh.values()),
            "v4 fresh",
        )
        censored = [key for key, r in pool.items() if "BUDGET" in r["statuses"]]
        times = [v["seconds"][0] for v in fresh.values()]
        count = 512 if z == 1 else 256
        mean = sum(times) / len(times)
        base = count * mean
        total += base
        stats["middle" if z == 1 else "pole"] = dict(
            fresh=report(times),
            projected=base,
            all=report([v["seconds"][0] for v in pool.values()]),
            timeouts=censored,
        )
    stats["total_hours"] = total / 3600
    stats["hard4_hours"] = (
        total
        + 4 * 300
        - (3 * stats["middle"]["fresh"]["sum"] + stats["pole"]["fresh"]["sum"]) / 16
    ) / 3600
    stats["allocation_hours"] = (64 * 1200 + 768 * 300) / 3600
    return stats


if __name__ == "__main__":
    print(json.dumps(estimate(*archives(*sys.argv[1:])), indent=2))
