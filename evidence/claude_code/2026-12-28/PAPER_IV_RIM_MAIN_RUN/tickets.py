"""Tickets: what is computed, in which order, and how it is written.  The bytes do not depend on scheduling or time."""

import hashlib, json, os, zlib
from pathlib import Path
import config
from config import OFF, SIZE, UNIT, Undecided, need
from gate import PROFILE

PHASES = ("main", "comp", "offm", "offc", "coef", "tree")
ROOT = BUNDLE = None


def enc(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def digest(b):
    return hashlib.sha256(b).hexdigest()


def atomic(path, data):
    part = path.with_name(path.name + ".part")
    with part.open("wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(part, path)
    d = os.open(path.parent, os.O_DIRECTORY)
    try:
        os.fsync(d)
    finally:
        os.close(d)


def init(root, bundle):
    global ROOT, BUNDLE
    ROOT, BUNDLE = Path(root), bundle


def jobs(phase):
    if phase in ("main", "comp"):
        return [(phase, j, k) for j in range(SIZE[1]) for k in range(SIZE[2])]
    if phase in ("offm", "offc"):
        return [(phase, n) for n in range(len(OFF))]
    return [(phase,)]


def path(key):
    return ROOT / ("_".join(map(str, key)) + ".bin")


def points(key):
    if key[0] in ("main", "comp"):
        return [("node", i, key[1], key[2]) for i in range(SIZE[0])]
    return [OFF[key[1]]]


def route(name):
    if PROFILE not in ("production", "coarse"):
        import fixture

        return fixture.route(name, PROFILE)
    import primary, compare

    return primary.point if name == "main" else compare.point


def record(f, p):
    """A limit is written down as open; it is not a sign."""
    try:
        return f(p)
    except Undecided as e:
        return dict(point=list(p), open=str(e))


def meet(key, a, b):
    """The two routes must have a common value; otherwise something is broken."""
    for x, y in zip(a, b, strict=True):
        need(x["point"] == y["point"], "point order " + str(key))
        if "open" not in x and "open" not in y:
            need(max(x["lo"], y["lo"]) <= min(x["hi"], y["hi"]), "routes disagree at " + str(x["point"]))


def compute(key):
    kind = key[0]
    if kind in ("main", "offm"):
        return [record(route("main"), p) for p in points(key)]
    if kind in ("comp", "offc"):
        rows = [record(route("comp"), p) for p in points(key)]
        meet(key, load(("main" if kind == "comp" else "offm",) + key[1:]), rows)
        return rows
    import poly

    if kind == "coef":
        a, b, c = SIZE
        mids = [[[0] * c for _ in range(b)] for _ in range(a)]
        for m in jobs("main"):
            for r in load(m):
                _, i, j, k = r["point"]
                mids[i][j][k] = r["mid"]
        return poly.coefficients(mids)
    p = poly.Poly(load(("coef",)))
    off = [[load((n, i))[0] for n in ("offm", "offc")] for i in range(len(OFF))]
    return dict(tree=poly.tree(p), off=poly.off_table(p, off))


def save(key, data):
    body = enc(data)
    raw = enc([BUNDLE, key, digest(body)]) + b"\n" + zlib.compress(body, 6)
    atomic(path(key), raw)
    atomic(path(key).with_suffix(".sha"), digest(raw).encode())


def load(key):
    raw = path(key).read_bytes()
    need(path(key).with_suffix(".sha").read_text() == digest(raw), "ticket digest " + str(key))
    head, body = raw.split(b"\n", 1)
    body = zlib.decompress(body)
    need(head == enc([BUNDLE, key, digest(body)]), "foreign ticket " + str(key))
    return json.loads(body)


def complete(key):
    if path(key).with_suffix(".sha").exists():
        load(key)
        return True
    return False


def survey():
    """State of the point tickets: open points, and points where both routes have K >= 0."""
    state = dict(points=0, open=[], above=[], top=None, bottom=None)
    for a, b in (("main", "comp"), ("offm", "offc")):
        for key in jobs(a):
            x, y = load(key), load((b,) + key[1:])
            meet(key, x, y)
            for r, s in zip(x, y):
                state["points"] += 1
                for name, v in ((a, r), (b, s)):
                    if "open" in v:
                        state["open"].append([name, v["point"], v["open"]])
                if "open" in r or "open" in s:
                    continue
                if min(r["lo"], s["lo"]) >= 0:
                    state["above"].append(r["point"])
                state["top"] = r["hi"] if state["top"] is None else max(state["top"], r["hi"])
                state["bottom"] = r["lo"] if state["bottom"] is None else min(state["bottom"], r["lo"])
    return state


def summary():
    """PASS: the sign is proved on the whole domain.  ABOVE: K >= 0 is proved somewhere (the lemma is false).
    UNDECIDED: a limit was reached; this says nothing against the lemma."""
    s = survey()
    out = dict(classification="DIAGNOSTIC_ONLY", points=s["points"], open=s["open"], above=s["above"])
    out["main_range"] = [None if v is None else round(v / UNIT, 6) for v in (s["bottom"], s["top"])]
    if not s["open"]:
        t = load(("tree",))
        need(all(r[3] for r in t["off"]), "polynomial and direct values disagree outside the table")
        count = {}
        for r in t["tree"]:
            count[r[3]] = count.get(r[3], 0) + 1
        out.update(boxes=len(t["tree"]), depth=max(len(r[0]) for r in t["tree"]), leaves=count)
        out["highest_leaf"] = round(max(r[2] for r in t["tree"] if r[3] != "SPLIT") / UNIT, 6)
        out["above"] = out["above"] + [r[0] for r in t["tree"] if r[3] == "ABOVE"]
    bad = bool(s["open"]) or out.get("leaves", {}).get("OPEN", 0) > 0
    out["status"] = "ABOVE" if out["above"] else "UNDECIDED" if bad else "PASS"
    return out
