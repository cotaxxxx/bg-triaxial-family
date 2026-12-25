"""Read saved enclosures only. Python 3.11+. No kernel, extraction or network."""

from fractions import Fraction as F
from pathlib import Path
from collections import Counter, defaultdict
from itertools import product
from zipfile import ZipFile
from hashlib import sha256, file_digest
import argparse, gzip, json, sys

BUNDLE = "197bd7d34b270e788cf435500c47fe96e0112f7d"
APPROVAL = "34c2970729da5b1f469b824e32dafa41d1837ba4"
FROZEN = "8742d7c82ca8e2ae151fa270dfa070f92843d135371ac8e8b3c5d290e8a17032"
ZIP = "6b4d95f518103559176589f455c4515b5fd26a1309f8f9178bfa2d2a6794510e"
LOCK = "19c7f46eb6a71c41dd1932029a24a4c226317532e9ed8412084d47c05884b5d3"
MAP = "546966a596c773799f7f04447772ae62c8a1561c2af13e854ffd8e1dd85974bc"
QS = ("Z1", "Z2", "D1", "D2")
D = (F(5, 16), F(1), F(1), F(6))


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(f):
    with f.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def cut(a, b):
    c = max(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), min(a[3], b[3])
    return c if c[0] <= c[1] and c[2] <= c[3] else None


def dy(v):
    n, e = v.split("@")
    return F(n) * F(2) ** int(e)


def coords(b):
    return [str(v["n"]) + "@" + str(v["e"]) for v in b]


def projected(root, lock):
    def read(version, name):
        rev = list(lock)[version - 2]
        f = (
            root
            / f"evidence/dig/2026-11-{24+version}/CANDIDATE_B_V{version}_PC_RESULT/RESULT"
            / name
        )
        need(digest(f) == lock[rev][name], str(f))
        with f.open() as fp:
            yield from map(json.loads, fp)

    for r in read(2, "charts.jsonl"):
        if r["status"] == "CHART":
            yield [
                r["id"],
                r["quantity"],
                coords(r["box"]),
                "curve",
                r["cross"],
                r["direction"],
            ]
    for r in read(3, "work/local/proof/intersections.jsonl"):
        if r.get("name") == "bp":
            c = r["common_chart"]
            need(
                r["status"] == "ORDERED"
                and c["direction"] == -1
                and r["pair"] == ["D1", "D2"],
                "bp",
            )
            for q in r["pair"]:
                yield [
                    r["id"] + "." + q,
                    q,
                    coords(c["box"]),
                    "curve",
                    1,
                    c["direction"],
                ]
    for q in QS:
        for r in read(3, "work/main/" + q + "/charts.jsonl"):
            need(r["status"] == "CHART" and r["quantity"] == q, "extension")
            yield [r["id"], q, coords(r["box"]), "extended", r["parent"]]
    for r in read(2, "boxes.jsonl"):
        if r["status"] in ("SIGN_POS", "SIGN_NEG"):
            yield [
                r["id"],
                r["quantity"],
                coords(r["box"]),
                "sign",
                1 if r["status"] == "SIGN_POS" else -1,
            ]


def cover(rects, q):
    # All rectangles closed. Cover every elementary open y slab and hence its closure.
    events = defaultdict(list)
    for i, (a, b, c, d) in enumerate(rects):
        events[a].append((i, (c, d)))
        events[b].append((i, None))
    active = {}
    need(min(events) == D[0] and max(events) == D[1], q + " y range")
    for x in sorted(events)[:-1]:
        for i, v in events[x]:
            if v is None:
                active.pop(i, None)
            else:
                active[i] = v
        top = D[2]
        for a, b in sorted(active.values()):
            need(a <= top, (q, x, top, "gap"))
            top = max(top, b)
        need(top == D[3], (q, x, "top gap"))


def atlas(root, bundle):
    frozen = bundle / "FROZEN.sha256"
    need(digest(frozen) == FROZEN, "FROZEN")
    pins = {
        p: h for h, p in (l.split("  ", 1) for l in frozen.read_text().splitlines())
    }
    for key, h in [("source-lock.json", LOCK), ("map.jsonl.gz", MAP)]:
        name = "outer/inputs/" + key
        need(pins[name] == digest(bundle / name) == h, name)
    inputs = bundle / "outer/inputs"
    lock = json.loads((inputs / "source-lock.json").read_text())
    table = {}
    rects = defaultdict(list)
    signs = defaultdict(list)
    graphs = defaultdict(list)
    with gzip.open(inputs / "map.jsonl.gz") as f:
        for i, (line, p) in enumerate(zip(f, projected(root, lock), strict=True), 1):
            need(json.loads(line) == p, ("projection", i, p[0]))
            key, q, b, k, *v = p
            b = tuple(map(dy, b))
            need(key not in table and q in QS and b[0] < b[1] and b[2] < b[3], key)
            if k == "extended":
                pq, pb, pk, v = table[v[0]]
                need(pq == q and pk == "curve" and cut(pb, b) == pb, key)
            table[key] = q, b, k, v
            clip = cut(D, b)
            if clip:
                rects[q].append(clip)
            if k == "sign":
                if clip:
                    signs[q].append((clip, v[0], key))
            else:
                ax, d = v
                need(ax in (0, 1) and d in (-1, 1), key)
                if k == "curve":
                    graphs[q].append((b, ax, d, key))
                # Outside the original graph strip, a monotone extension has known sign.
                orig = pb if k == "extended" else b
                j = 2 * ax
                for side in (0, 1):
                    face = list(b)
                    face[j + 1 - side] = orig[j + side]
                    if k == "extended":
                        need(b[2 - j : 4 - j] == orig[2 - j : 4 - j], key)
                    a = cut(D, face)
                    if a:
                        signs[q].append((a, d if side else -d, key))
    need(len(table) == 7918, "row count")
    for q in QS:
        cover(rects[q], q)
        # At the new left edge a single graph covers all possible zeros.
        left = [
            (b, ax, d, key)
            for b, ax, d, key in graphs[q]
            if b[0] <= D[0] <= b[1] and cut(b, D)
        ]
        need(
            not any(b[2] <= 6 <= b[3] and cut(b, D) for b, *_ in graphs[q]), q + " top"
        )
        if q in ("D2", "Z2"):
            need(
                len(left) == 2 and all((ax, d) == (1, -1) for b, ax, d, k in left),
                q + " left",
            )
            lo = min(b[2] for b, *_ in left)
            hi = max(b[3] for b, *_ in left)
            need(1 < lo < hi < 6 and (hi < 3 if q == "D2" else lo > 5), q)
            need(max(b[2] for b, *_ in left) < min(b[3] for b, *_ in left), q)
            # Check uniqueness on the union via strict monotonicity on both overlapping strips.
        else:
            need(not left, q + " left")
    print(
        "Paper II: 7 source files, 7918 ordered rows, four closed covers and clipped edges OK"
    )
    return signs, graphs


def bounds(v):
    a, b = map(F, v)
    need(a <= b, "reversed interval")
    return a, b


def pole(table, i, b, values, stats, where):
    # All entries here enclose the same trace when restricted to r=1.
    lo = max(a for a, h in values)
    hi = min(h for a, h in values)
    need(lo <= hi, (where, "disjoint endpoint intervals"))
    s = 1 if lo > 0 else -1 if hi < 0 else 0
    if not s:
        stats["not_strict"] += 1
        return
    signs, graphs = table
    q = "D" + str(i)
    shape = 1 / b[1], 1 / b[0], b[2], b[3]
    matched = False
    for a, t, key in signs[q]:
        if cut(a, shape):
            need(s == t, (where, key, "opposite endpoint signs"))
            stats["signed_contacts"] += 1
            matched = True
    for a, ax, d, key in graphs[q]:
        c = cut(a, shape)
        if c:
            j = 2 * ax
            need(c[j : j + 2] != a[j : j + 2], (where, key, "strict sign spans zero"))
            stats["graph_contacts"] += 1
    stats["matched" if matched else "graph_only"] += 1


def box(x):
    i, j, l, *k = x
    return (
        1 + F(11 * j, 20),
        1 + F(11 * (j + 1), 20),
        1 + F(5 * l, 8),
        1 + F(5 * (l + 1), 8),
        F(k[0], 16) if k else F(0),
        F(k[0] + 1, 16) if k else F(1, 4),
    )


def children(b, origin, centre, path):
    if centre:
        j = 2 * (len(path) % 2)
    else:
        j = max(
            (0, 2, 4), key=lambda a: (b[a + 1] - b[a]) / (origin[a + 1] - origin[a])
        )
    mid = (b[j] + b[j + 1]) / 2
    for bit, a in [("1", j), ("0", j + 1)]:
        yield path + bit, b[:a] + (mid,) + b[a + 1 :]


def tree(lines, x, identity, table, stats):
    centre = len(x) == 3
    rows = map(json.loads, lines)
    h = next(rows)
    origin = box(x)
    need(
        h["type"] == "begin"
        and h["identity"] == identity
        and tuple(h["shape" if centre else "root"]) == x
        and tuple(map(F, h["box"])) == origin,
        x,
    )
    stack = [("", origin)]
    counts = Counter()
    stages = []
    end = None
    for r in rows:
        typ = r["type"]
        if typ == "end":
            end = r
            need(next(rows, None) is None, "trailing record")
            break
        if centre and typ in ("node", "coefficients", "U"):
            continue
        path, b = stack[-1]
        need(r["path"] == path, (x, path, "path"))
        if not centre and typ in ("stage", "cut", "gate"):
            if typ == "stage":
                stages.append(r)
            continue
        stack.pop()
        need(
            typ == ("box" if centre else "node") and tuple(map(F, r["box"])) == b,
            (x, path, "geometry"),
        )
        if centre:
            values = {"Hu": bounds(r["U"])}
        else:
            values = {key: bounds(v) for key, v in r["accepted"].items()}
            need(
                (stages[-1]["after"] if stages else {}) == r["accepted"],
                (x, path, "stage"),
            )
            if x[3] >= 12 and stages:
                traces = []
                for row in stages:
                    raw = row["raw"]
                    if row["method"] == "direct" or "T" in raw:
                        traces.append(bounds(raw["T"]))
                    if b[5] != 1:
                        continue
                    for obj, keys in [
                        (raw, ("H", "H_direct", "g", "g_direct", "g_transfer")),
                        (row["after"], ("H",)),
                    ]:
                        traces.extend(bounds(obj[k]) for k in keys if k in obj)
                if traces:
                    pole(table, x[0], b, traces, stats, (x, path))
            stages = []
        rule = next(
            (
                k
                for k in ("H", "e2", "Hu")
                if k in values and (values[k][1] < 0 or (k == "H" and values[k][0] > 0))
            ),
            None,
        )
        if r["status"] == "SPLIT":
            need(not rule, (x, path, "unnecessary split"))
            stack.extend(children(b, origin, centre, path))
        else:
            need(
                r["status"] == "COVERED" and rule and (centre or r["rule"] == rule),
                (x, path, "leaf"),
            )
            counts[{"H": "1", "e2": "2", "Hu": "3"}[rule]] += 1
    need(end and not stack and not stages and counts, (x, "open tree"))
    if centre:
        need(
            end["state"] == "COVERED"
            and not end["frontier"]
            and not end["fourth_candidates"]
            and end["parents"] == [[*x, k] for k in range(4)],
            x,
        )
    else:
        need(end["statuses"] == ["COVERED"], x)
    return end, {str(i): counts[str(i)] for i in (1, 2, 3)}


def inspect(z, table):
    files = [n for n in z.namelist() if not n.endswith("/")]
    need(len(files) == len(set(files)), "duplicate zip members")
    [startfile] = [
        n
        for n in files
        if n.split("/")[-1] == "start.json" and n[:-10] + "journal.jsonl" in files
    ]
    p = startfile[:-10]

    def read(name):
        return z.read(p + name)

    def obj(name):
        return json.loads(read(name))

    def rows(name):
        return list(map(json.loads, read(name).splitlines()))

    seals = {}
    for line in read("SHA256SUMS").decode().splitlines():
        h, name = line.split("  ", 1)
        need(name not in seals, "duplicate seal")
        with z.open(p + name) as f:
            need(file_digest(f, "sha256").hexdigest() == h, name)
        seals[name] = h
    need(
        set(seals) == {n[len(p) :] for n in files if n.startswith(p)} - {"SHA256SUMS"},
        "seal set",
    )
    a = obj("start.json")
    need(
        (a["bundle"], a["execution"], a["frozen"]) == (BUNDLE, APPROVAL, FROZEN),
        "authority",
    )
    identity = seals["identity.json"]
    need(obj("identity.json")["start"] == seals["start.json"], "start identity")
    shapes = list(product((1, 2), range(4), range(8)))
    units = shapes + [
        (*x, k) for ks in (range(4, 12), range(12, 16)) for x in shapes for k in ks
    ]
    journal = rows("journal.jsonl")
    need(len(journal) == 1664, "job count")
    parents = {}
    stats = Counter()
    names = set()
    for idx, x in enumerate(units):
        c = len(x) == 3
        name = (
            "ledgers/"
            + ("c_" if c else "")
            + "_".join(map(str, x))
            + ("" if c else "_parent")
            + ".jsonl"
        )
        names.add(name)
        a, b = journal[2 * idx : 2 * idx + 2]
        need(
            a["unit"] == b["unit"] == list(x)
            and a["event"] == "start"
            and b["event"] == "verified"
            and b["sha256"] == seals[name],
            x,
        )
        with z.open(p + name) as f:
            end, counts = tree(f, x, identity, table, stats)
        need(end == b["end"], x)
        for y in ([(*x, k) for k in range(4)] if c else [x]):
            need(y not in parents, y)
            parents[y] = counts
    need(
        names
        == {n for n in seals if n.startswith("ledgers/") and n.endswith(".jsonl")},
        "ledger set",
    )
    need(len(parents) == 1024, "coverage")
    totals = Counter()
    for r in rows("parents.jsonl"):
        key = tuple(r["parent"])
        need(
            r["closed"]
            and not r["remaining"]
            and not r["issues"]
            and r["rules"] == parents.pop(key),
            key,
        )
        totals.update(r["rules"])
    need(not parents and obj("summary.json")["rule_totals"] == dict(totals), "totals")
    for file in ["summary.json", "end.json"]:
        data = obj(file)
        need(
            data["coverage_complete"]
            and data["counts"]["COVERED"] == 1024
            and data["root_count"] is None,
            file,
        )
    need(obj("end.json")["state"] == "FINISHED", "end")
    print(
        "832 ledgers / 1024 parents OK. Rules",
        dict(totals),
        "pole contacts",
        dict(stats),
    )
    print(
        "No conflict on jointly determined signs. Graph-only contacts are not point signs."
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", type=Path)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--map-only", action="store_true")
    g.add_argument("--result", type=Path)
    a = ap.parse_args()
    table = atlas(a.repo, a.repo / "evidence/astra/2026-12-25/PROPOSITION_A_MAIN_RUN")
    if a.map_only:
        print("MAP_ONLY: main ledgers and pole agreement NOT CHECKED")
        return
    with a.result.open("rb") as f:
        need(
            file_digest(f, "sha256").hexdigest() == ZIP,
            "result SHA-256 before ZIP open",
        )
        f.seek(0)
        with ZipFile(f) as z:
            inspect(z, table)
    print("DIAGNOSTIC_ONLY")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("STOP", repr(exc), file=sys.stderr)
        sys.exit(1)
