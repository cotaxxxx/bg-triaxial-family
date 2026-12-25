"""Read-only replay of registered diagnostics, including rejection tests."""

import json, copy
from fractions import Fraction as F
from pathlib import Path
from check import component, replay
from geometry import geometry, daughters
from bounds import assemble, iv, R
from locate import shape
from dev_units import devboxes

dev = Path(__file__).parent / "dev"


def lines(name):
    return [json.loads(l) for l in (dev / name).read_text().splitlines()]


def read(name):
    return json.loads((dev / name).read_text())


def run():
    for d in lines("units.jsonl"):
        task = d["task"]
        component(
            d["raw"], (1, 0, 2, 1), tuple(map(F, d["box"])), task["n"], task["method"]
        )
    print("ordinary units", len(lines("units.jsonl")))
    root = (1, 0, 2, 0)
    cache = {}
    for e in lines("leading.jsonl"):
        b = geometry(root)
        for digit in e["path"]:
            b = daughters(b, geometry(root))[2 + int(digit)]
        if e["type"] == "reuse":
            for name, value in [
                ("P", ["1"] * 4),
                ("R", "1/32"),
                ("n", 14),
                ("complete", False),
                ("source", "01"),
            ]:
                bad = copy.deepcopy(e)
                bad["task"]["tickets"][0][name] = value
                try:
                    replay(root, e["path"], b, cache, [bad])
                except ValueError:
                    continue
                raise ValueError("accepted bad " + name)
        v, _, err = replay(root, e["path"], b, cache, [e])
        assert not err and F(v["Hu"][1]) < 0
    print("reuse + five corruptions passed")
    for i in (1, 2):
        raw = read(f"point{i}.json")["raw"]
        assemble(raw, i, (*map(F, raw["P"]), F(0), R), 10, 8)
        for z in read(f"compare{i}.json").values():
            for k, (value, l, h, ok) in z.items():
                a, b = iv(raw[k] if "." not in k else raw["R6"][int(k[-1])])
                assert ok and a <= value <= b
    print("point comparisons passed")
    bracket = lines("bracket.jsonl")
    for t, q, rc, data, err in bracket:
        assert not rc
    for j in (2, 5):
        t, q, rc, data, err = bracket[j]
        a, b = iv(json.loads(data)["e2"])
        assert a > 0 if j == 2 else b < 0
    for n in (8, 16, 32):
        p = shape(n, F(512, 161), F(6061, 1024), (2, 3, 7, 0))
        assert p[2] <= F(1515, 256) < F(3031, 512) <= p[3]
        for q in (10, 14):
            for m in (1, 8):
                rec = read(f"grid-{n}-{q}-{m}.json")
                z = assemble(rec["raw"], 2, (*p, F(0), R), q, m)
                print(n, q, m, float(F(z["Hu"][1])), rec["seconds"])


if __name__ == "__main__":
    run()
