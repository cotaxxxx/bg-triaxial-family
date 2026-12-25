"""Replay saved probes. Synthetic interruption tests do not evaluate boxes."""

from verify_dev import *
import tempfile, run
from unittest.mock import patch
from copy import deepcopy

allrows = load()


def trial(folder, j, scenario):
    row = boxes[j]
    root = tuple(row["root"])
    b = tuple(map(F, row["box"]))
    probes = [r for r in allrows if r["index"] == j and r["part"] != "Ecompare"]
    exhausted = False

    def fake(axis, z, n, box, budget, part):
        nonlocal exhausted
        assert box == b
        if (
            (scenario == "cut16" and n == 16)
            or scenario == "cut6"
            or (scenario == "cut10" and part == "C1")
        ):
            exhausted = True
            raise run.Stop("BUDGET", "-27")
        rec = deepcopy(probes.pop(0))
        assert (rec["part"], rec["q"]) == (part, n)
        raw = rec["raw"]
        if scenario == "cut10" and part == "E":
            # Artificial outward enlargement to leave H undecided.
            raw["E_star"] = ["-1", "1"]
        return raw, [0, 0]

    def capacity(*args):
        if exhausted and args:
            nonlocal count
            count += 1
            if count > 1:
                return (-1, 100)
        return (100, 100)

    count = 0

    def verify():
        job_check(
            file,
            root,
            "dev",
            b,
            "pilot",
            "test",
            defaultdict(list),
            {1: set(), 2: set()},
        )

    with patch.object(run, "stage", fake), patch.object(run, "capacity", capacity):
        r = run.run_job(root, "dev", b, "pilot", folder, run.clocks(), "test")
    file = folder / (jobid(root, "dev") + ".jsonl")
    verify()
    data = list(map(json.loads, file.read_text().splitlines()))
    print(
        scenario, j, [(d["type"], d.get("method", d.get("status"))) for d in data[1:-1]]
    )
    if scenario.startswith("cut"):
        i = next(i for i, d in enumerate(data) if d["type"] == "cut")
        assert data[i + 1]["status"] == "SPLIT"
        if scenario == "cut10":
            assert (
                data[i - 1]["method"] == "E"
                and data[i + 1]["accepted"] == data[i - 1]["after"]
            )
        for fault in ("drop", "resurrect", "budget", "skip"):
            bad = deepcopy(data)
            if fault == "drop":
                del bad[i]
            if fault == "resurrect":
                bad.insert(i + 1, dict(type="gate", path="", n=10, advance=True))
            if fault == "budget":
                bad[i + 1]["status"] = "BUDGET"
            if fault == "skip":
                bad[i + 1]["accepted"] = {"H": ["0", "0"]}
            file.write_text("".join(run.dump(x) + "\n" for x in bad))
            try:
                verify()
            except ValueError:
                print("rejected", fault)
            else:
                raise AssertionError(fault)


for j in range(8):
    with tempfile.TemporaryDirectory() as t:
        trial(Path(t), j, "registered" if j != 0 else "cut6")
with tempfile.TemporaryDirectory() as t:
    trial(Path(t), 4, "cut10")

with tempfile.TemporaryDirectory() as t:
    trial(Path(t), 0, "cut16")


# Exact equality thresholds, half fallback must not advance.
def pole(f):
    m = dict(fallback_panels=f, panels=4)
    return policy.gate(
        6,
        (0, 0, 0, 0, F(15, 16), 1),
        {},
        {"H": ["-1", "3"]},
        {"_integrals": {"box_g": m, "box_e2": m}},
    )["advance"]


assert pole(1) and not pole(2)
for q in [10, 14]:
    g = lambda w: policy.gate(
        q, (0, 0, 0, 0, F(1, 2), F(3, 4)), {"H": ["-2", "2"]}, {"H": ["-1/2", w]}, {}
    )["advance"]
    assert g("5/2") and not g("251/100")
print("thresholds OK")


# A parent timeout must terminate even when the degree limit has also elapsed.
def parent_timeout():
    box = boxes[0]
    r = tuple(box["root"])
    b = tuple(map(F, box["box"]))

    def interrupted(*args):
        raise run.Stop("BUDGET", "-27")

    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        with (
            patch.object(run, "stage", interrupted),
            patch.object(
                run, "capacity", side_effect=[(0.2, 1), (0.1, 1), (-0.01, 0.9)]
            ),
        ):
            result = run.run_job(r, "dev", b, "pilot", t, run.clocks(), "test")
        assert result["statuses"] == ["BUDGET"] and result["opened"] == 1
        job_check(
            t / (jobid(r, "dev") + ".jsonl"),
            r,
            "dev",
            b,
            "pilot",
            "test",
            defaultdict(list),
            {1: set(), 2: set()},
        )
        print("parent timeout OK")


parent_timeout()
# Exact transfer and no transfer on a strictly interior child.
r = {"T": ["3", "4"], "e2": ["1", "2"], "H": ["-8", "8"]}
assert policy.refine({}, r, (0, 0, 0, 0, F(3, 4), F(1)), "direct")["H"] == [
    "5/2",
    "16/3",
]
assert policy.refine({}, r, (0, 0, 0, 0, F(3, 4), F(7, 8)), "direct")["H"] == [
    "-8",
    "8",
]
print("pole domain OK")
