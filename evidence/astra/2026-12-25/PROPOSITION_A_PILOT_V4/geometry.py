"""Rational physical geometry and immutable Paper II sign/graph rows."""

from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path
import gzip
import json

HOME_DIR = Path(__file__).resolve().parent
SHAPES = range(4), range(8)
CURVES = {1: ("Z1", "D1"), 2: ("Z2", "D2")}
COEFF = dict(Z1="By", Z2="Bx", D1="Ny", D2="Nx")
ALL = list(product((1, 2), *SHAPES, range(16)))
NGRID = (6, 10, 14, 16)
V57 = "bg-spheroid-family@62a1ffece0953d48f7d3d458b8e2967e098df358:runs/2026-11-20/D_TRI_RECTANGLE_CODEX_AUDIT_V57/JUDGE_RULING_TRI_RECTANGLE_20261120.md#判定-1"


def key(root, path=None):
    seq = ["A20261208", *map(str, root)]
    if path is not None:
        seq.append(path)
    return sha256("|".join(seq).encode("ascii")).digest()


def region(k):
    return 0 if k < 4 else 1 if k < 12 else 2


def geometry(root):
    i, j, l, k = root
    return (
        1 + F(11 * j, 20),
        1 + F(11 * (j + 1), 20),
        1 + F(5 * l, 8),
        1 + F(5 * (l + 1), 8),
        F(k, 16),
        F(k + 1, 16),
    )


def daughters(box, parent):
    widths = [
        (
            (box[a + 1] - box[a]) / (parent[a + 1] - parent[a])
            if parent[a + 1] > parent[a]
            else 0
        )
        for a in (0, 2, 4)
    ]
    if not max(widths):
        return None
    col = 2 * widths.index(max(widths))
    mid = (box[col] + box[col + 1]) / 2
    left, right = list(box), list(box)
    left[col + 1], right[col] = mid, mid
    return col, mid, tuple(left), tuple(right)


def rect(box):
    return (1 / box[1], 1 / box[0], box[2], box[3])


def cut(a, b):
    r = max(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), min(a[3], b[3])
    return r if r[0] <= r[1] and r[2] <= r[3] else None


def dy(s):
    m, e = map(int, s.split("@"))
    return F(m) * F(2) ** e


@lru_cache(maxsize=1)
def atlas():
    with gzip.open(HOME_DIR / "inputs/map.jsonl.gz", "rt") as f:
        rows = [json.loads(line) for line in f]
    return {i: (q, tuple(map(dy, b)), mode, *values) for i, q, b, mode, *values in rows}


@lru_cache(maxsize=1)
def coefficients():
    pairs = [
        x.split()
        for x in (HOME_DIR / "inputs/coefficients.sha256").read_text().splitlines()
    ]
    return {p: h for h, p in pairs}


def graph_support(ident, q):
    basename = (
        (("bp." + q) if ident.startswith("v3.local.proof.") else ident)
        + "_"
        + COEFF[q]
        + ".json"
    )
    for phase in ("isolate", "scan"):
        file = phase + "/" + basename
        if file in coefficients():
            return ["5959680", file, coefficients()[file], "on_graph_only"]
    raise ValueError("missing graph coefficient " + basename)


@lru_cache(maxsize=128)
def candidates(j, l, q):
    shape = rect(geometry((1, j, l, 0)))
    return [
        ident
        for ident, (name, b, *_) in atlas().items()
        if name == q and cut(shape, b) is not None
    ]


def sign_rows(root, box):
    """Closed clipped rectangles. direction * sign(c-graph(base)) includes equality."""
    i, j, l, _ = root
    shape = rect(box)
    for q in CURVES[i]:
        for ident in candidates(j, l, q):
            _, b, kind, *vals = atlas()[ident]
            clip = cut(b, shape)
            if clip is None:
                continue
            if kind == "sign":
                yield q, clip, ident, {"sign": vals[0]}
            else:
                src = vals[0] if kind == "extended" else ident
                _, _, _, cross, direction = atlas()[src]
                yield (
                    q,
                    clip,
                    ident,
                    {
                        "graph": src,
                        "coordinate": cross,
                        "direction": direction,
                        "coefficient": graph_support(src, q),
                    },
                )


def rectangle_cover(target, rects):
    """Vertical interval-union on both closed faces and every open slab."""
    if not rects:
        return False
    events = sorted({target[0], target[1], *(x for b in rects for x in b[:2])})
    probes = events + [(a + b) / 2 for a, b in zip(events, events[1:])]
    for y in probes:
        end = target[2]
        spans = sorted((z0, z1) for y0, y1, z0, z1 in rects if y0 <= y <= y1)
        if not spans or spans[0][0] > end:
            return False
        for a, b in spans:
            if a > end:
                break
            end = max(end, b)
        if end < target[3]:
            return False
    return True


def old_jobs(mode):
    if mode == "production":
        return [(x, "parent", geometry(x)) for x in ALL]
    if mode != "pilot":
        raise ValueError("unsupported campaign mode")
    picked = set()
    for i, j, z in product((1, 2), range(4), range(3)):
        group = [x for x in ALL if x[:2] == (i, j) and region(x[3]) == z]
        picked.update(sorted(group, key=lambda x: (key(x), x))[:2])
    for i, qs in CURVES.items():
        for q, k in zip(qs, (0, 15)):
            group = [
                (i, j, l, k)
                for j, l in product(*SHAPES)
                if any(atlas()[row][2] == "curve" for row in candidates(j, l, q))
            ]
            picked.add(min(group, key=lambda x: (key(x), x)))
    picked.update((1, 3, 7, k) for k in (0, 8, 15))
    result = [(x, "parent", geometry(x)) for x in sorted(picked)]
    for name, lo, hi in (
        ("corner-band", F(0), F(1, 16)),
        ("corner-point", F(1, 40), F(1, 40)),
    ):
        result.append(((1, 3, 7, 0), name, (F(16, 5), F(16, 5), F(6), F(6), lo, hi)))
    return result


def label_id(root, box):
    return "/".join([str(root[0]), *(str(v) for v in box[:4])])


def jobid(root, kind):
    return "_".join(map(str, root)) + "_" + kind


def manifest(mode):
    return [
        {"id": jobid(x, k), "root": x, "kind": k, "box": list(map(str, b))}
        for x, k, b in jobs(mode)
    ]


RETEST = sorted(
    tuple(map(int, s.split("_")))
    for s in """
1_0_0_0 1_1_0_4 1_2_0_2 1_2_0_15
1_0_1_15 2_1_2_15 2_2_4_15
1_0_4_0 2_0_4_0 2_1_7_0 2_3_6_0
1_0_3_5 1_0_4_5 2_0_7_1 2_1_7_3 2_2_7_2""".split()
)


def selection():
    old = {x for x, k, b in old_jobs("pilot")}
    assert len(old) == 53 and set(RETEST) <= old
    assert old == {
        tuple(d["root"]) for d in json.loads((HOME_DIR / "inputs/v3.json").read_text())
    }
    fresh = set()
    arcs = set()
    log = []

    def pick(group, name, count):
        for rank, x in enumerate(sorted(group, key=lambda x: (key(x), x)), 1):
            reason = "v3" if x in old else "selected"
            if name in COEFF and x in fresh:
                reason = "already fresh"
            log.append(dict(group=name, rank=rank, root=x, reason=reason))
            if x in old:
                continue
            if reason == "selected":
                (arcs if name in COEFF else fresh).add(x)
            count -= 1
            if not count:
                return
        log.append(dict(group=name, missing=count))

    for i, j, z in product((1, 2), range(4), range(3)):
        pick(
            [x for x in ALL if x[:2] == (i, j) and region(x[3]) == z], f"{i}/{j}/{z}", 2
        )
    for i, qs in CURVES.items():
        for q, k in zip(qs, (0, 15)):
            pick(
                [
                    (i, j, l, k)
                    for j, l in product(*SHAPES)
                    if any(atlas()[row][2] == "curve" for row in candidates(j, l, q))
                ],
                q,
                1,
            )
    assert len(fresh) == 48
    return sorted(fresh), sorted(arcs), log


def jobs(mode):
    if mode != "pilot":
        raise ValueError(mode)
    new, arc, _ = selection()
    return [
        (x, label, geometry(x))
        for label, xs in [("retry", RETEST), ("parent", new), ("arc", arc)]
        for x in xs
    ]
