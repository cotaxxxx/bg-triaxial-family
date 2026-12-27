"""Developer check: two full tickets, no shape-dependent choice and no numerical report."""

import run, tickets as T, sys, tempfile, json
from gate import Path, need
from build import build
from coefficients import check_arb


def test():
    check_arb()
    with tempfile.TemporaryDirectory() as td:
        out = run.OUT = Path(td)
        directory = out / "tickets"
        directory.mkdir()
        b = run.Budget(False)
        data = T.plan(b.tick)
        T.init(directory, data, "development", build(out / "lib", "avx2"))
        keys = [(0, 0, 0, "L00"), (1, 13, 10, "U01")]
        T.INDEX = {k: T.INDEX[k] for k in keys}
        for phase in ("point", "sample"):
            run.phase(phase, 2, b)
        for key in keys:
            T.verify_sample(key)
            need(
                T.read(("sample", *key)) == T.packed(key, T.read(("point", *key))),
                "real centre mismatch",
            )
        print(
            "2 real tickets; distinct process pools; all point and sample replay PASS"
        )


if __name__ == "__main__":
    test()
