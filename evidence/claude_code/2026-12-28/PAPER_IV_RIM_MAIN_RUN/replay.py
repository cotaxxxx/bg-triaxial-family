"""Recompute every STEP-th point ticket with the frozen kernels and compare the bytes.  For the audit, after registration.
python3 -B replay.py DIR STEP     (DIR: the run folder, or the folder of ZIPs)"""

import sys

sys.dont_write_bytecode = True
import json, tempfile
from pathlib import Path
import gate, register
import tickets as T


def main(root, step):
    who = json.loads((root / "identity.json").read_text())
    gate.freeze(who["frozen"])
    for p in (root / "tickets").glob("*.bin"):
        if not p.with_suffix(".sha").exists():
            p.with_suffix(".sha").write_text(gate.sha(p))
    T.init(root / "tickets", who["bundle"])
    keys = [k for n in ("main", "comp", "offm", "offc") for k in T.jobs(n)][::step]
    for k in keys:
        gate.need(T.enc(T.load(k)) == T.enc(T.compute(k)), "replay " + str(k))
    print("REPLAY PASS", len(keys), "tickets")


if __name__ == "__main__":
    d = Path(sys.argv[1]).resolve()
    if (d / "INDEX.json").exists():
        with tempfile.TemporaryDirectory() as t:
            register.unpack(d, Path(t))
            main(Path(t), int(sys.argv[2]))
    else:
        main(d, int(sys.argv[2]))
