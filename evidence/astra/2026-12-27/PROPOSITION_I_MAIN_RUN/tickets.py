"""Deterministic ticket format. The ordinal order is independent of the scheduler."""

from fractions import Fraction as F
import hashlib, json, zlib, os, struct, io
from pathlib import Path
from functools import lru_cache
import numpy as np
import maps, mesh, counts, boxes, poly5 as P
from evaluate import BetaGroup
from geometry import aa, A, make_basis
from gate import need, PROFILE, sha
from native import Native

EPS = F(1, 16)
TOL = EPS / 3200


def enc(x):
    return json.dumps(
        x, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def atomic(path, data):
    tmp = path.with_name(path.name + ".part")
    with tmp.open("wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
    d = os.open(path.parent, os.O_DIRECTORY)
    try:
        os.fsync(d)
    finally:
        os.close(d)


def init(folder, plan, bundle, lib):
    global ROOT, PLAN, BUNDLE, LIB, INDEX, PARENTS
    ROOT = Path(folder)
    PLAN = plan
    BUNDLE = bundle
    LIB = Native(lib)
    INDEX = {}
    start = 0
    PARENTS = {}
    for g, G in enumerate(plan):
        for s, row in enumerate(G["rows"]):
            for t, p in enumerate(row):
                for name in mesh.face_names():
                    n = sum(u * v for u, v in mesh.sampled_rows(p, name))
                    INDEX[g, s, t, name] = (start, n)
                    start += n
        for i, j, iv in maps.shape_box_images(g):
            need((i, j) not in PARENTS, "duplicate shape")
            PARENTS[i, j] = (g, iv)
    need(len(PARENTS) == 32 and (PROFILE != "production" or start == 20732885), "grid")


def plan(tick):
    if PROFILE == "production":
        return maps.production_plan(16, tick)
    need(PROFILE in ("toy", "cap", "negative"), "fixture")
    p = dict(alpha=2, rows=[[2, 2, 2, 2, 2]], lam=2, eta=2, zT=2, zU=2)
    return [dict(gi=i, ns=2, nt=2, rows=[[p, p], [p, p]]) for i in range(2)]


def path(k):
    return ROOT / ("_".join(map(str, k)) + ".bin")


def blob(k, data):
    return enc([BUNDLE, k, digest(data)]) + b"\n" + zlib.compress(data, 3)


def read(k):
    raw = path(k).read_bytes()
    need(
        path(k).with_suffix(".sha").read_text() == digest(raw),
        "ticket digest " + str(k),
    )
    meta, body = raw.split(b"\n", 1)
    data = zlib.decompress(body)
    need(meta == enc([BUNDLE, k, digest(data)]), "foreign/corrupt " + str(k))
    return data


def save(k, data):
    p = path(k)
    raw = blob(k, data)
    atomic(p, raw)
    atomic(p.with_suffix(".sha"), digest(raw).encode())


def complete(k):
    if path(k).with_suffix(".sha").exists():
        read(k)
        return True
    return False


@lru_cache(None)
def axes(g):
    nt, ns, ss, ts = counts.shape_nodes(counts.GROUPS[g], EPS, [])
    return list(map(maps.ai, ss)), list(map(maps.ai, ts))


def actual_point(key, i, j, k):
    g, s, t, name = key
    x, y = axes(g)
    S, T = x[s], y[t]
    # Only the rational Kbar selector uses upper bounds, never the integrand.
    su, tu = [F(str(v.upper().fmpq())) for v in (S, T)]
    need(S <= aa(su) and T <= aa(tu) and su * tu <= F(96, 5), "shape bounds")
    p = mesh.point(su, tu, g, 16, PLAN[g]["rows"][s][t], name, i, j, k)
    p["L"], p["basis"], p["native"] = make_basis(S, T, *p["frame"])
    return p


def generate(key, sample=False):
    g, s, t, name = key
    plan = PLAN[g]["rows"][s][t]
    start, n = INDEX[key]
    offset = 0
    for i, (nj, nz) in enumerate(mesh.sampled_rows(plan, name)):
        for j in range(nj):
            chosen = range((-(start + offset)) % 200, nz, 200) if sample else range(nz)
            offset += nz
            if not chosen:
                continue
            if PROFILE == "production":
                group = BetaGroup(actual_point(key, i, j, 0))
                yield group.record
            else:
                yield dict(group=[name, i, j])
            for k in chosen:
                if PROFILE == "production":
                    p = actual_point(key, i, j, k)
                    rec, W = group.point(p, group.table(p), LIB, aa(TOL))
                    c = P.centre(W, aa(TOL))
                else:
                    c = (
                        {
                            "toy": P.SCALE + (1 - 2 * k) * P.SCALE // 16,
                            "cap": 0,
                            "negative": -P.SCALE,
                        }[PROFILE]
                        if name == "A"
                        else P.SCALE
                    )
                    rec = dict(W=[(c << 42) - 1, (c << 42) + 1])
                yield dict(id=[name, i, j, k], point=rec, centre=c)
    need(offset == n, "group size")


def ledger(key, sample=False):
    return b"".join(enc(r) + b"\n" for r in generate(key, sample))


def extract(key, data):
    start, n = INDEX[key]
    i = 0
    sample = []
    centres = []
    group = None
    for line in data.splitlines():
        row = json.loads(line)
        if "centre" not in row:
            group = line
            continue
        if (start + i) % 200 == 0:
            if group is not None:
                sample.append(group)
                group = None
            sample.append(line)
        centres.append(row["centre"])
        i += 1
    need(i == n, "centres")
    return np.asarray(centres, dtype="<i8").tobytes(), b"".join(
        x + b"\n" for x in sample
    )


def packed(key, data):
    c, s = extract(key, data)
    return c + s


def centre_bytes(key):
    data = read(("sample", *key))
    n = INDEX[key][1]
    need(len(data) >= 8 * n, "short centre array")
    return data[: 8 * n]


def verify_sample(key):
    data = read(("sample", *key))
    start, n = INDEX[key]
    c = np.frombuffer(data[: 8 * n], dtype="<i8")
    sample = ledger(key, True)
    need(data[8 * n :] == sample, "sample nuclear replay")
    v = [r["centre"] for r in map(json.loads, sample.splitlines()) if "centre" in r]
    need(v == c[(-start) % 200 :: 200].tolist(), "sample centres")


def tensor(g, name, check):
    G = PLAN[g]
    dims = [mesh.table_dims(p, name) for row in G["rows"] for p in row]
    X = np.zeros((G["ns"], G["nt"], *map(max, zip(*dims))), dtype=np.int64)
    for s, row in enumerate(G["rows"]):
        for t, p in enumerate(row):
            it = iter(np.frombuffer(centre_bytes((g, s, t, name)), dtype="<i8"))
            Y = mesh.position_coeff(p, name, lambda *_: next(it), noop, check)
            need(next(it, None) is None, "surplus centres")
            X[(s, t, *[slice(0, n) for n in Y.shape])] = Y
    return P.transform(P.transform(X, 0, noop, check), 1, noop, check)


def noop():
    pass


def array(X):
    buf = io.BytesIO()
    np.save(buf, X, allow_pickle=False)
    return buf.getvalue()


def load(k):
    X = np.load(io.BytesIO(read(k)), allow_pickle=False)
    need(X.dtype == np.int64, "integer table")
    return X


def transform(g, name):
    X = tensor(g, name, False)
    Y = tensor(g, name, True)
    need(X.shape == Y.shape, "tensor shapes")
    for i in range(0, X.size, 100000):
        a = X.ravel()[i : i + 100000].astype(object)
        b = Y.ravel()[i : i + 100000].astype(object)
        need(np.all(np.abs(a - b) <= 2 * P.roll_error(X.ndim)), "transform enclosure")
    del Y
    return array(X)


def extras(X):
    units = 0
    for n in X.shape[:2]:
        units = (2 * n + 1) * units + 1
    return F(X.size * P.roll_error(X.ndim), P.SCALE), F(X.size * units, P.SCALE)


def restrict(i, j, name):
    g, iv = PARENTS[i, j]
    X = load(("coef", g, name))
    e = P.roll_error(X.ndim)
    Y, u = P.restriction(X, iv, e, noop, False)
    Z, v = P.restriction(X, iv, e, noop, True)
    need(
        u == v == sum(extras(Y)) and X.shape == Y.shape == Z.shape, "restriction errors"
    )
    diff = sum(abs(int(x) - int(y)) for x, y in zip(Y.flat, Z.flat))
    need(F(diff, P.SCALE) <= u + v, "restriction comparison")
    del X, Z
    return array(Y)


def error_table(X, poly):
    tr, rs = extras(X)
    tail = F(poly.tail, P.SCALE)
    layer = X.ndim == 4
    d = {k: EPS / 8 for k in ("log_t", "log_s", "height", "z")}
    d["radial"] = 0 if layer else EPS / 8
    d["linear_layer"] = EPS / 8 if layer else 0
    d["point_including_rounding"] = 400 * TOL
    d["inside"] = sum(d.values())
    need(d["inside"] <= EPS and tr + rs + tail >= 0, "error budget")
    d.update(transform=tr, restriction=rs, discard=tail, outside=tr + rs + tail)
    return {k: str(v) for k, v in d.items()}


def boxjob(i, j):
    # Keep only adjacent faces in memory.
    g, _ = PARENTS[i, j]
    tables = {}
    rows = []
    summ = []
    last = {}
    caps = (1, 3) if PROFILE == "cap" else (40, 20001)
    for names, parents in boxes.parent_groups().items():
        current = {}
        for n in names:
            if n in last:
                current[n] = last[n]
                continue
            R = load(("restrict", i, j, n))
            p = P.Poly(R, 0)
            q = P.Poly(R, 0, True)
            tables[n] = error_table(R, p)
            current[n] = (p, q, sum(extras(R)))
            del R
        last = current
        ps, qs, ex = zip(*(last[n] for n in names))
        extra = max(ex)
        for key, B in parents:
            sub = []
            B = [(F(-1), F(1))] * 2 + B
            r = boxes.tree(key, B, ps, EPS, *caps, extra, noop, sub.append)
            stream = iter(sub)
            z = boxes.verify_tree(
                key, B, qs, EPS, *caps, extra, noop, lambda: enc(next(stream))
            )
            need(z == r and next(stream, None) is None, "independent box replay")
            tags = {x[-1] for x in sub}
            status = (
                "RETURN_JUDGE"
                if "RETURN_JUDGE" in tags
                else "UNRESOLVED" if "UNRESOLVED" in tags else "COVERED"
            )
            summ.append([key, status, len(sub), r["depth"]])
            rows.extend(sub)
    need(len(summ) == 1770 and len(tables) == 37, "box coverage")
    return enc(dict(parent=[i, j], errors=tables, summary=summ, tree=rows))


def jobs(phase):
    if phase in ("point", "sample"):
        it = INDEX
    elif phase == "coef":
        it = ((g, n) for g in range(2) for n in mesh.face_names())
    elif phase == "restrict":
        it = ((i, j, n) for i, j in PARENTS for n in mesh.face_names())
    else:
        need(phase == "box", "phase")
        it = PARENTS
    return [(phase, *k) for k in it]


PHASES = ["point", "sample", "coef", "restrict", "box"]


def compute(k):
    phase, *args = k
    key = tuple(args)
    if phase == "point":
        return ledger(key)
    if phase == "sample":
        data = read(("point", *key))
        need(data == ledger(key), "all point kernel replay")
        return packed(key, data)
    return {"coef": transform, "restrict": restrict, "box": boxjob}[phase](*args)


def summary():
    counts = dict(COVERED=0, UNRESOLVED=0, RETURN_JUDGE=0)
    nodes = depth = 0
    for k in jobs("box"):
        for _, status, n, h in json.loads(read(k))["summary"]:
            counts[status] += 1
            nodes += n
            depth = max(depth, h)
    need(sum(counts.values()) == 56640, "all parents")
    return dict(
        profile=PROFILE,
        bundle=BUNDLE,
        points=sum(n for _, n in INDEX.values()),
        parents=counts,
        boxes=nodes,
        depth=depth,
        status="PASS" if counts["COVERED"] == 56640 else "RETURN_JUDGE",
    )
