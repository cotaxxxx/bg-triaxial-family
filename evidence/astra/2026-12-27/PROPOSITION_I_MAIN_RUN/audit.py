"""Verify from a ZIP directory or the original run, with no access to old stages."""

import sys, os

sys.dont_write_bytecode = True
os.environ["OPENBLAS_NUM_THREADS"] = "1"
from gate import *
import tickets as T
import register, tempfile
from build import build
from coefficients import check_arb


def verify(root, work, full):
    need(not any((root / k).exists() for k in ["STOP", "EXHAUSTED"]), "failed run")
    seal = json.loads((root / "FINISHED").read_bytes())
    need(
        set(seal)
        == set(
            "identity.json approval.json environment.json kernel.sha metrics.jsonl plan.json summary.json inventory.json".split()
        ),
        "run metadata",
    )
    for name, h in seal.items():
        need(sha(root / name) == h, "metadata hash")
    identity = json.loads((root / "identity.json").read_bytes())
    freeze(identity["frozen"])
    need(identity["profile"] == PROFILE and identity["stage5"] == PREVIOUS, "profile")
    approval = json.loads((root / "approval.json").read_bytes()).splitlines()
    for line in [
        "APPROVE PROPOSITION_I_MAIN_RUN ONCE",
        "BUNDLE " + identity["bundle"],
        "FROZEN " + identity["frozen"],
        "CPU_SECONDS 720000",
        "EPS_DENOM 16",
        "PREVIOUS_RESULT " + PREVIOUS,
    ]:
        need(line in approval, "approval receipt")
    check_arb()
    lib = build(work / "build", "avx2")
    plan = T.plan(T.noop)
    need(T.enc(plan) == (root / "plan.json").read_bytes(), "degrees")
    T.init(root / "tickets", plan, identity["bundle"], lib)
    inventory = json.loads((root / "inventory.json").read_bytes())
    expected = {T.path(k).name for phase in T.PHASES for k in T.jobs(phase)}
    need(set(inventory) == expected, "inventory")
    files = set()
    for key in sorted(expected):
        if full or not key.startswith("point_"):
            p = root / "tickets" / key
            need(sha(p) == inventory[key], "wrong ticket hash")
            files.update((key, p.with_suffix(".sha").name))
    need(
        {p.name for p in (root / "tickets").iterdir() if not p.name.endswith(".part")}
        == files,
        "ticket inventory",
    )
    for k in T.jobs("sample"):
        if full:
            need(T.read(k) == T.compute(k), "full replay")
        else:
            T.verify_sample(k[1:])
    for stage in ("coef", "restrict", "box"):
        for k in T.jobs(stage):
            need(T.read(k) == T.compute(k), "reconstruction " + str(k))
    summary = T.summary()
    need(T.enc(summary) == (root / "summary.json").read_bytes(), "summary")
    print("full" if full else "ZIP only", summary["status"], summary["parents"])
    return 0 if summary["status"] == "PASS" else 2


def main():
    import argparse

    ap = argparse.ArgumentParser()
    arg = ap.add_mutually_exclusive_group(required=True)
    arg.add_argument("--full", type=Path)
    arg.add_argument("--zip", type=Path)
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        if a.zip:
            register.unpack(a.zip, root)
        return verify(a.full or root, root, bool(a.full))


if __name__ == "__main__":
    sys.exit(main())
