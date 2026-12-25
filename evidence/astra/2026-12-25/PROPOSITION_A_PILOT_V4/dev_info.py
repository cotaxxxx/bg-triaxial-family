"""Reproduce selection and validate saved comparisons offline."""

from geometry import *
from verify_dev import boxes, load, require


def validate():
    new, arc, ranks = selection()
    old = {x for x, k, b in old_jobs("pilot")}
    fixed = jobs("pilot")
    assert len(fixed) == 67 and len(set(r for r, k, b in fixed)) == 67
    assert not (old & set(new + arc))
    assert json.loads(json.dumps(ranks)) == json.load(open("inputs/ranks.json"))
    assert json.loads(json.dumps(manifest("pilot"))) == json.load(
        open("inputs/pilot.json")
    )
    for row in boxes:
        root = tuple(row["root"])
        p = b = geometry(root)
        assert root not in old | set(new + arc)
        for bit in row["path"]:
            b = daughters(b, p)[2 + int(bit)]
        assert tuple(map(F, row["box"])) == b
        if row["expanded"]:
            assert tuple(map(F, row["expanded"])) == (*b[:4], 0, b[5])
    assert any(b["root"][0] == 1 and b["root"][2] == 0 and b["path"] for b in boxes)
    print("retry / fresh / arc / dev", len(RETEST), len(new), len(arc), len(boxes))
    print("fresh axis1 l0", [r for r in new if r[0] == 1 and r[2] == 0])
    print("fresh axis1 k15", [r for r in new if r[0] == 1 and r[3] == 15])
    for path, part in [("dev/dual.jsonl", "E"), ("dev/v3.jsonl", "Ecompare")]:
        data = {r["index"]: r for r in load() if r["part"] == part}
        count = 0
        for i, rc, out, err in map(json.loads, open(path)):
            assert rc == 0
            row = data.pop(i)
            v = row["raw"] if part == "E" else json.loads(row["stdout"])["fields"]
            for key in ("e2_s", "e2_t", "e2_r"):
                a, b = map(F, v[key])
                c, d = map(F, json.loads(out)["fields"][key])
                if part == "E":
                    assert max(a, c) <= min(b, d)
                else:
                    assert (a, b) == (c, d)
                count += 1
        assert not data
        print(path, count, "OK")


if __name__ == "__main__":
    validate()
