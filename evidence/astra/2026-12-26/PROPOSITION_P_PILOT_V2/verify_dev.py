"""Fail closed on omissions, mismatches or false inclusions. No pilot execution."""

from matrix import matrix, NAMES
from ledger import *


def read(name):
    return list(
        map(json.loads, (HOME / "dev" / f"{name}.jsonl").read_text().splitlines())
    )


def contains(v, y):
    lo, hi = span(v)
    return lo <= F(y) <= hi


def table():
    fields = read("field")
    need(len(fields) == 320, "field length")
    for row, (m, x) in zip(fields, matrix(), strict=True):
        need(
            row["meta"] == m
            and row["X"] == x
            and row["ok"]
            and contains(row["new"], row["reference"]),
            m,
        )
        if m[1] < 3:
            expected = not (m[1] == 0 and m[2] in ("C+R", "C-R"))
            need(
                expected == row["old_ok"] == contains(row["old"], row["reference"]),
                ("old", m),
            )
    ints = read("integrals")
    expected = {
        (exe, k, i, l, p)
        for k, i, l, p in product([0, 1, 3, 4], [1, 2], NAMES, range(-1, 4))
        for exe in (["p", "old"] if k == 0 and l in NAMES[2:] else ["p"])
    }
    for a in ints:
        expected.remove(tuple(a[key] for key in ["exe", "k", "i", "label", "p"]))
        outside(list(map(span, a["X"])))
        need(a["ok"] == contains(a["v"], a["ref"]), a)
        if a["exe"] == "p":
            need(a["ok"] and contains(a["v"], a["coarse"]), a)
        elif a["p"] == -1:
            need(not a["ok"], a)
    need(not expected, expected)
    print("# 比較表　DIAGNOSTIC_ONLY\n")
    print(
        "各欄は包含件数/試験件数。角積分前は値と s,t,r,w 微分の5件を基本とし、回転1は a 微分、中心2は a,b 各微分についても同じ5件。R の補助微分は零。積分後は値と四微分。— は未適用。\n"
    )
    print("|kind|扇形|量|積分前 旧|積分前 新|積分後 旧|積分後 新|")
    print("|---|---|---|---|---|---|---|")

    def ratio(u):
        return f"{sum(u)}/{len(u)}" if u else "—"

    for k, i, l in product(range(5), [1, 2], NAMES):
        f = [a for a in fields if a["meta"][:3] == [i, k, l]]
        v = [a for a in ints if (a["k"], a["i"], a["label"]) == (k, i, l)]
        print(
            "",
            k,
            i,
            l,
            ratio([a["old_ok"] for a in f if a["old"]]),
            ratio([a["ok"] for a in f]),
            *[ratio([a["ok"] for a in v if a["exe"] == e]) for e in ["old", "p"]],
            "",
            sep="|",
        )
    print(
        "\n## 旧直接結合の検出例（積分後、値）\n\n|扇形|量|核|下端|上端|別計算|包含|\n|---|---|---|---|---|---|---|"
    )
    for a in ints:
        if a["k"] == 0 and a["p"] == -1 and a["label"] in NAMES[2:]:
            print(
                "",
                a["i"],
                a["label"],
                a["exe"],
                *[f"{v:.9g}" for v in [*map(float, span(a["v"])), a["ref"]]],
                a["ok"],
                "",
                sep="|",
            )
    print(
        "\n## 第一段相当　開発点\n\n|s,t,r,w|扇形|経路→核|C全幅|R全幅|CPU秒|経過秒|\n|---|---|---|---|---|---|---|"
    )
    narrow = iter(read("narrow"))
    routes = set()
    for row in read("widths") + read("rim") + read("outer"):
        X = list(map(span, row["X"]))
        outside(X)
        key = [
            -1,
            -1,
            row["axis"],
            5 if X[2] == point(1) else 1 if row["kind"] == 2 else 2,
            0 if row["kind"] else 2,
        ]
        need(method(X, key) == row["actual"] and route(key) == row["kind"], "method")
        vals = {}
        for a, (l, q) in zip(
            row["receipts"], product(["C", "R"], [14, 16]), strict=True
        ):
            need((a["name"], a["q"]) == (l, q) and a["elapsed"][0] < 200, "attempt")
            rec = a["result"]
            b = assemble(X, key, l, q, False, rec["rows"])
            need(b == rec["assembly"], "assembly")
            vals[l] = meet(vals.get(l), span(b["interval"]))
        u, v = [wid(vals[l]) for l in ["C", "R"]]
        cpu, wall = row["elapsed"]
        need(
            row["ok"] and u <= F(1, 64) and v <= F(1, 16) and cpu < 810 and wall < 2025,
            "width/time",
        )
        for n, l in product([384, 512] if X[2] == point(1) else [96, 128], ["C", "R"]):
            c = next(narrow)
            need(
                (c["X"], c["i"], c["n"], c["label"]) == (row["X"], row["axis"], n, l)
                and c["ok"]
                and span(c["v"]) == vals[l]
                and contains(c["v"], c["ref"]),
                "narrow",
            )
        routes.add(row["kind"])
        print(
            "",
            ",".join(str(mid(x)) for x in X),
            row["axis"],
            str(row["kind"]) + "→" + str(row["actual"]),
            f"{float(u):.7g}",
            f"{float(v):.7g}",
            round(cpu, 3),
            round(wall, 3),
            "",
            sep="|",
        )
    need(next(narrow, None) is None, "extra narrow")
    need(routes == {0, 1, 2}, "routes")


if __name__ == "__main__":
    table()
