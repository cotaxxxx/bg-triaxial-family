"""Entry.

    python3 -B run.py --test --out OUT                       shapes 1/200 and 1/100, no approval needed
    python3 -B run.py --preflight       <approval arguments>  checks the approval, computes nothing
    python3 -B run.py --judge-execution <approval arguments> --out OUT     the one production run

approval arguments: --bundle 40hex --approval 40hex --ruling PATH --frozen 64hex
OUT is a folder that does not exist yet, outside the repository for the production run.
Exit code: 0 PASS, 2 UNDECIDED, 3 REFUTED, 1 INVALID or stopped.
"""
from pathlib import Path
import argparse, hashlib, json, platform, resource, sys, time
import config as C
import check, gate


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--test", action="store_true")
    g.add_argument("--preflight", action="store_true")
    g.add_argument("--judge-execution", action="store_true")
    for n in ("bundle", "approval", "ruling", "frozen", "out"):
        p.add_argument("--" + n)
    a = p.parse_args()

    if a.preflight:
        gate.preflight(a)
        print("PREFLIGHT OK (nothing computed, no marker written)")
        return 0
    if not a.out:
        p.error("--out is required")
    out = Path(a.out).resolve()
    if a.judge_execution:
        gate.need(not out.is_relative_to(Path(gate.git("rev-parse", "--show-toplevel")).resolve()), "OUT must be outside the repository")
        gate.preflight(a)
    out.mkdir()                                       # must not exist
    resource.setrlimit(resource.RLIMIT_CPU, (gate.LIMIT, gate.LIMIT))
    mode, shapes = "test", (C.TEST_LEFT, C.TEST_RIGHT)
    if a.judge_execution:
        gate.once(gate.marker(), a.bundle)
        C.unlock()
        mode, shapes = "production", (C.LEFT, C.RIGHT)

    import flint
    import primary, second
    spent = {}

    def put(name, obj):
        (out / name).write_text(json.dumps(obj, separators=(",", ":")) + "\n")

    def timed(name, f, *args):
        t = time.process_time()
        r = f(*args)
        spent[name] = round(time.process_time() - t, 3)
        return r

    tab = timed("table", primary.table)
    put("table.json", {"nodes": tab[0], "weights": tab[1]})
    for side, lam in zip(("left", "right"), shapes):
        put("A_%s.json" % side, timed("A_" + side, primary.enclose, lam, tab))
        put("B_%s.json" % side, timed("B_" + side, second.enclose, lam))
    state, notes = timed("check", check.judge, check.load(out), *shapes)
    put("RUN.json", {
        "mode": mode, "state": state, "notes": notes, "cpu_seconds": spent,
        "shapes": [[s.numerator, s.denominator] for s in shapes],
        "python": platform.python_version(), "python_flint": flint.__version__, "flint": flint.__FLINT_VERSION__,
        "machine": platform.platform(), "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "bundle": a.bundle, "approval": a.approval, "ruling": a.ruling, "frozen": a.frozen,
    })
    names = sorted(f.name for f in out.iterdir())
    (out / "SHA256SUMS").write_text("".join(hashlib.sha256((out / n).read_bytes()).hexdigest() + "  " + n + "\n" for n in names))
    print("\n".join(notes + ["mode " + mode, "cpu " + json.dumps(spent), "RUN " + state]))
    return {"PASS": 0, "UNDECIDED": 2, "REFUTED": 3}.get(state, 1)


if __name__ == "__main__":
    sys.exit(main())
