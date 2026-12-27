"""本計算（一回だけ）。python run.py {ax|eq} 登録commit OUT"""
import hashlib, json, platform, subprocess, sys, time
from pathlib import Path

import geoenclosure
from geoenclosure import check, cover, enclose as en, ledger
import problem

case, ref, out = sys.argv[1:]
here = Path(__file__).resolve().parent
zip_ = Path(geoenclosure.__file__).parent.parent
digest = hashlib.sha256(zip_.read_bytes()).hexdigest()
if digest != "4b1ec6ec4b6f0e17c2cb8d2c98cd269db95dffab13b6ebd73be536fb7db6d82b":
    sys.exit("not the published 1.1.0 ZIP")
for name in ("problem.py", "glnodes.py", "run.py", f"header_{case}.jsonl"):
    blob = subprocess.check_output(["git", "-C", str(here), "show", f"{ref}:./{name}"])
    if blob != (here / name).read_bytes():
        sys.exit(f"{name} differs from the registration")
t0 = time.time()
header = problem.make_header(case)
if ledger.header_bytes(header) != (here / f"header_{case}.jsonl").read_bytes():
    sys.exit("the planned header differs from the registered header")
log = []
t1 = time.time()
summary = cover.run(header, problem.make_classify(header, log), out=out)
t2 = time.time()
report = check.verify(out, leaves="all", backend=header.backend)
t3 = time.time()

leaves = [json.loads(s) for s in Path(out, "ledger.jsonl").read_text("utf-8").splitlines()[1:]]
roots = []
for leaf in leaves:
    for w in leaf["witness"] or ():
        if w:
            lo, hi = (en.fraction(v) for v in w)
            roots.append(dict(exact=w, decimal=[en.decimal(lo, 20, "down"), en.decimal(hi, 20, "up")],
                              width=float(hi - lo)))
pieces = [(p[0], p[1], p[2]) for leaf in leaves for p in ((leaf["cover"] or [None])[0] or ())]


def tot(t):
    return dict(leaves=t.leaves, volume=str(t.volume), fraction=str(t.volume_fraction))


result = dict(
    case=case, registration=ref, python=platform.python_version(), backend=header.backend,
    package=geoenclosure.__version__, zip_sha256=digest,
    claimed=tot(summary.claimed), excluded=tot(summary.excluded), undecided=tot(summary.undecided),
    breakdown=[[*map(str, k), v.leaves] for k, v in summary.breakdown.items()],
    calls=summary.calls, budget=summary.budget, ledger_sha256=summary.ledger_sha256,
    roots=roots, pieces=len(pieces), piece_kinds={k: sum(p[0] == k for p in pieces) for k in
                                               ("SIGN", "MONO", "ROOT")},
    isolate=log,
    verify=dict(ruled=report.ruled, unruled=report.unruled, covered=report.covered,
                ruled_with_witness=report.ruled_with_witness,
                ruled_without_witness=report.ruled_without_witness,
                replay={str(k): list(v) if not isinstance(v, str) else v
                        for k, v in report.replay.items()}),
    seconds=dict(header=round(t1 - t0, 1), run=round(t2 - t1, 1), verify=round(t3 - t2, 1)))
(here / f"result_{case}.json").write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n")
print(json.dumps(result, ensure_ascii=False, indent=1))
