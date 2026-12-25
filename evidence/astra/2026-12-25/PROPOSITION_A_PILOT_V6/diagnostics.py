"""Read-only diagnostic replay. No new E4 evaluations."""

from plan import *
from development import probes
import polynomial as ip
import replay as audit
from math import prod
from contextlib import nullcontext
from tempfile import TemporaryDirectory
from engine import record_shape


def records(i):
    if i == 1 and (HOME / "dev/full.jsonl.gz").exists():
        import gzip

        with gzip.open(HOME / "dev/full.jsonl.gz", "rt") as f:
            rows = [v["row"] for v in map(json.loads, f) if v["type"] == "node"]
        return rows + list(
            map(json.loads, (HOME / "dev/offgrid1.jsonl").read_text().splitlines())
        )
    return [
        json.loads(l) for l in (HOME / f"dev/axis{i}.jsonl").read_text().splitlines()
    ]


def agree(values, direct, eps):
    a, b = values
    l, h = map(F, direct["value"])
    require(max(a - eps, l) <= min(b + eps, h), "off-grid mismatch")
    return dict(
        estimate=float((a + b) / 2),
        direct=[float(l), float(h)],
        epsilon=float(eps),
        midpoint_inside=bool(l <= (a + b) / 2 <= h),
        index=direct["index"],
    )


def transfer(p, sz):
    count = 0
    for ax in (0, 1):
        for side in (-1, 1):
            c = ip.restrict(p, sz, ax, side)
            require(
                c == audit.transform(p, sz, ax, audit.affine(sz[ax], side)),
                "transfer coefficients",
            )
            for point in (
                (F(-1), F(1), F(0)),
                (F(1, 3), F(-2, 5), F(1, 2)),
                (F(0), F(0), F(-1)),
            ):
                source = list(point)
                source[ax] = (point[ax] + side) / 2
                v, w = ip.evaluate(c, sz, point)
                a, b = ip.evaluate(p, sz, source)
                require(v <= b and a <= w, "transfer evaluation")
                count += 1
    return count


def ledger(x, rows, path, cut=None):
    it = iter(rows)
    with path.open("w") as out:

        def fetch(idx):
            if cut is not None and idx == cut:
                raise TimeoutError
            return next(it)

        def emit(r):
            print(json.dumps(r, separators=(",", ":")), file=out)

        record_shape(
            x, nullcontext(fetch), emit, lambda: None, TimeoutError, "DEVELOPMENT"
        )
    return audit.read_ledger(path, x, "DEVELOPMENT")


def diagnostics():
    require(json.loads((HOME / "dev/gate.json").read_text()) == gate(), "entry receipt")
    if (HOME / "dev/full.jsonl.gz").exists():
        import gzip

        with TemporaryDirectory() as tmp:
            file = Path(tmp) / "issued.jsonl"
            file.write_bytes(gzip.decompress((HOME / "dev/full.jsonl.gz").read_bytes()))
            audit.read_ledger(file, DEV[0], "DEVELOPMENT")
    first, second = records(1), records(2)
    x, y = DEV
    sz = dims(x)
    n = prod(sz) // 2
    require(
        len(first) == n + 3 and len(second) == dims(y)[-1] // 2 + 3, "dev inventory"
    )
    by_id = {}
    for tile, rows in zip(DEV, [first, second]):
        for r in rows:
            if min(r["index"]) >= 0:
                audit.check_node(tile, r, r["index"])
                by_id[tile, tuple(r["index"])] = r
    compared = []
    for line in (HOME / "dev/independent.jsonl").read_text().splitlines():
        v = json.loads(line)
        tile, idx = tuple(v["tile"]), tuple(v["index"])
        node = by_id[tile, idx]
        lo, hi = map(F, node["value"])
        require(all(lo <= z <= hi for z in v["estimates"]), "Cauchy comparison")
        compared.append([tile, idx, float(lo), float(hi)])
    require(
        [(t, k) for t, k, *_ in compared] == [(t, k) for t in DEV for k in probes(t)],
        "probe inventory",
    )
    p, eps, delta = ip.interpolate(x, first[:n])
    U = ip.convert(p, sz)
    ru = ip.enclosure(U, eps)
    off = []
    s, t, u, v, *_ = shape(x)
    for j, (a, b, z) in enumerate(
        ((0, 0, 0), (F(1, 3), -F(1, 3), F(1, 2)), (-F(1, 2), F(1, 2), 1))
    ):
        row = first[n + j]
        for key, value in zip(
            ("s", "t", "radius"),
            ((s + t + (t - s) * a) / 2, (u + v + (v - u) * b) / 2, F(z) / 4),
        ):
            lo, hi = map(F, row[key])
            require(lo <= value <= hi and hi - lo < F(1, 2**119), "probe coordinate")
        off.append(agree(ip.evaluate(p, sz, (a, b, F(z))), row, eps))
    nr = dims(y)[2]
    col = second[: nr // 2]
    mid = [ip.cell(sum(map(F, r["value"])) / 2) for r in col]
    require(
        all(
            r["index"] == [dims(y)[0] // 2, dims(y)[1] // 2, k]
            for k, r in enumerate(col)
        ),
        "axis2 column",
    )
    require(
        second[-1]["radius"] == ["1/8", "1/8"]
        and all(second[-1][key] == col[0][key] for key in ("s", "t")),
        "offgrid radius",
    )
    radial = ip.spectral(mid[::-1] + mid, (nr,))
    off.append(
        agree(
            ip.evaluate(radial, (nr,), (F(1, 2),)),
            second[-1],
            errors(y)[2] + L * max(F(r["delta"]) for r in col),
        )
    )
    with TemporaryDirectory() as tmp:
        end = ledger(x, first[:n], Path(tmp) / "dev.jsonl")
    return dict(
        nodes=n,
        axis1_node_cpu=sum(r["cpu"] for r in first[:n]),
        delta=str(delta),
        epsilon=str(eps),
        upper=str(ru[0][1]),
        lower=str(ru[0][0]),
        compared=compared,
        offgrid=off,
        transfers=transfer(U, sz),
        fallback_panels=sum(r["fallback_panels"] for r in first + second),
        tree=end["counts"],
        state=end["state"],
    )


if __name__ == "__main__":
    print(json.dumps(diagnostics(), sort_keys=True, indent=2))
