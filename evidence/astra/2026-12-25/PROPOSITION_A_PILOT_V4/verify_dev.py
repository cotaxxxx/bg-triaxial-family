from check import *
from run import decision

boxes = json.loads((HOME_DIR / "DEV_BOXES.json").read_text())["boxes"]


def load():
    return list(map(json.loads, (HOME_DIR / "dev/raw.jsonl").read_text().splitlines()))


def main():
    refs = {}
    acc = {}
    for r in load():
        j = r["index"]
        b = tuple(map(F, r["box"]))
        q = r["q"]
        p = r["part"]
        root = boxes[j]["root"]
        if p == "Ecompare":
            v = json.loads(r["stdout"])
            e_check(dict(v["fields"], _integrals=v["_integrals"]), root, b, q)
            refs[j] = v["fields"]
            continue
        if "raw" not in r:
            print(j, p, q, "discard", r["reason"])
            continue
        v = r["raw"]
        {"C1": c1_check, "E": e_check, "direct": stage_check}[p](v, root, b, q)
        if j in refs:
            for k in ["e2_s", "e2_t", "e2_r"]:
                require(refs[j][k] == v[k], k)
            print(j, "positive-radius E triples identical")
        x = tuple(map(F, boxes[j]["box"]))
        acc[j] = policy.refine(acc.get(j, {}), v, x, p)
        print(j, p, q, decision(acc[j]), [round(float(F(t)), 6) for t in acc[j]["H"]])


if __name__ == "__main__":
    main()
