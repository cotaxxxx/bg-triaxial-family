"""Development only: compare frozen pilot ledgers and a small selection of their existing receipts."""

from pilot_data import *
import tempfile, contextlib


def stable(v):
    if isinstance(v, list):
        return [stable(a) for a in v]
    if isinstance(v, dict):
        return {
            k: stable(v[k])
            for k in v
            if k
            not in (
                "identity",
                "cpu",
                "cpu_by_stage",
                "wall",
                "peak_rss_KiB",
                "parent_cpu",
                "parent_remaining",
                "stage_remaining",
                "stage_cpu",
                "seconds",
            )
            and not k.endswith("cpu_s")
        }
    return v


def regression(z4, z6, tmp, live):
    rec = dict(
        gate=plan.gate(),
        seams=geometry_gate(),
        test="pilot receipts only",
        point=[],
        outer=[],
        v4=[],
        v6=[],
    )
    id6 = hashlib.sha256(z6.read("out/identity.json")).hexdigest()
    id4 = hashlib.sha256(z4.read("out/result/environment.json")).hexdigest()
    for r in json.loads(z6.read("out/run.json"))["rows"]:
        x = tuple(r["shape"])
        f = tmp / "old6"
        f.write_bytes(z6.read("out/" + "".join(map(str, x)) + ".jsonl"))
        end = verify_task(x, f, id6)
        require(dict(**end, seconds=r["seconds"]) == r, "old v6 summary")
        nodes = [
            d["row"]
            for d in map(json.loads, f.read_text().splitlines())
            if d["type"] == "node"
        ]
        it = iter(nodes)
        with (tmp / "new6").open("w") as fp:

            def emit(v):
                print(run.dump(v), file=fp)

            engine.record_shape(
                x,
                contextlib.nullcontext(lambda idx: next(it)),
                emit,
                lambda: None,
                c6.Cut,
                id6,
            )
        require(verify_task(x, tmp / "new6", id6)["state"] == "COVERED", "reissue")
        with f.open() as a, (tmp / "new6").open() as b:
            for line, line2 in zip(a, b, strict=True):
                require(
                    stable(json.loads(line)) == stable(json.loads(line2)),
                    "centre mismatch",
                )
        rec["v6"].append([x, len(nodes), end["counts"]])
        if live and x[1:] == (3, 7):
            clock = c6.Budget(c6.clocks())
            with (tmp / "err").open("w") as err, c6.Worker(x, clock, err) as calculate:
                for original in (nodes[0], nodes[-1]):
                    row = calculate(original["index"])
                    require(stable(row) == stable(original), "point mismatch")
                    rec["point"].append([x, row["index"], row["radius"], row["value"]])
    meta = json.loads(z4.read("out/result/run.json"))["jobs"]
    for name, old in meta.items():
        i, j, l, k, kind = name.split("_")
        x = tuple(map(int, (i, j, l, k)))
        if x[3] < 4:
            continue
        f = tmp / "old4"
        f.write_bytes(z4.read("out/result/" + name + ".jsonl"))
        require(verify_task(x, f, id4, kind) == old, "old v4")
        rec["v4"].append([name, old["opened"], old["statuses"]])
        if live and name in ("1_2_5_13_parent", "1_2_6_5_parent"):
            # Verify the complete lightweight historical path with the main clock.
            end = task(x, tmp, run.clocks(), id4)
            require(verify_task(x, tmp / basename(x), id4) == end, "new outer summary")
            with f.open() as a, (tmp / basename(x)).open() as b:
                for line, line2 in zip(a, b, strict=True):
                    require(
                        stable(json.loads(line)) == stable(json.loads(line2)),
                        "outer mismatch",
                    )
            rec["outer"].append([name, end["opened"], end["statuses"]])
    require(len(rec["v6"]) == 23 and len(rec["v4"]) == 41, "inventory")
    return rec


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        result = regression(
            *archives(*sys.argv[1:3]), Path(d), sys.argv[3:] == ["--old-only"]
        )
        print(json.dumps(result, sort_keys=True, indent=2))
