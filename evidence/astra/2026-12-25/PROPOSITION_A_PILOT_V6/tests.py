"""Statements about the protocol, using artificial data or saved development receipts."""

from diagnostics import *
import copy


def basics():
    for n in sorted({n for x in ALL for n in dims(x)}):
        cols = audit.projection(n)
        for m, row in enumerate(ip.dct(n)):
            require(
                [tuple(v * (2 if m else 1) for v in pair) for pair in row]
                == [a[m] for a in cols],
                "DCT weights",
            )
        for side in ([0] if n >= 24 else [-1, 1]):
            require(
                ip.matrix(n, side or "U")
                == list(map(list, zip(*audit.affine(n, side)))),
                "transform",
            )
    require(ip.classify((F(-1), F(0)), 11) == "UNRESOLVED", "strict upper")
    require(
        ip.classify((F(0), F(1)), 0) == "COUNTEREXAMPLE_CANDIDATE", "counterexample"
    )
    for n in (24, 26, 30, 36):
        m = ip.matrix(n, "U")
        for j in (0, 2, n - 1):
            p = [a[j] for a in m]
            for y in (F(-1), F(1, 3), F(1)):
                l, h = ip.evaluate(p, (n,), (y,))
                if j == 0:
                    v = F(1, 6)
                elif j == 2:
                    v = (1 + y) ** 2 / 60 - F(1, 6)
                else:
                    continue
                require(l <= v <= h, "moment")
    print("All matrices, exact affine identities, moments, strict sign OK")


def tests():
    basics()
    x = DEV[0]
    rows = records(1)[: prod(dims(x)) // 2]
    with TemporaryDirectory() as tmp:
        file = Path(tmp) / "dev.jsonl"
        require(ledger(x, rows, file, (0, 1, 0))["state"] == "BUDGET", "cut")
        full = ledger(x, rows, file)
        lines = file.read_text().splitlines()

        def reject(lines):
            file.write_text("\n".join(lines) + "\n")
            try:
                audit.read_ledger(file, x, "DEVELOPMENT")
            except (StopIteration, ValueError):
                return
            raise RuntimeError("tamper accepted")

        reject(lines[0:1] + lines[2:])
        for kind, key in [
            ("node", "radius"),
            ("node", "complete"),
            ("node", "delta"),
            ("coefficients", "values"),
            ("U", "values"),
            ("box", "U"),
            ("box", "box"),
            ("end", "parents"),
        ]:
            corrupt = lines.copy()
            idx = next(
                i for i, l in enumerate(corrupt) if json.loads(l)["type"] == kind
            )
            val = json.loads(corrupt[idx])
            if kind == "node":
                val["row"][key] = {
                    "radius": ["0", "1/4"],
                    "complete": False,
                    "delta": "0",
                }[key]
            elif key == "values":
                val[key][0][0] += 1
            elif kind == "end":
                val[key] = [[1, 2, 7, 0]]
            else:
                val[key][-1] = "0"
            corrupt[idx] = json.dumps(val)
            reject(corrupt)
        print("nine corruptions rejected")
        # Fabricated negative polynomial whose absolute-coefficient bound needs splitting.
        synthetic = copy.deepcopy(rows)
        for row in synthetic:
            s = sum(map(F, row["s"])) / 2
            lo, hi = shape(x)[:2]
            z = (2 * s - lo - hi) / (hi - lo)
            v = -1 + F(3, 5) * (z - 2 * z * z + 1)
            row["value"] = [str(v), str(v)]
            row["delta"] = "0"
            row["half"] = dict.fromkeys(row["half"], "0")
        tree = ledger(x, synthetic, file)
        require(
            tree["counts"]["SPLIT"] > 0 and tree["state"] == "COVERED", "subdivision"
        )
        print("synthetic tree", tree["counts"])


if __name__ == "__main__":
    tests()
