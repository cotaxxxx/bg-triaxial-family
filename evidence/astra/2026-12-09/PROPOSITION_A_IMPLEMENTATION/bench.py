"""Operator-side bench. This module never reads the external script or package."""
import argparse
import json
import subprocess
import time
from pathlib import Path
from geometry import HOME_DIR
from hashlib import sha256
REFERENCE=json.loads((HOME_DIR/"inputs/bench-20261126.json").read_text())

def command(python,bundle):
    base=REFERENCE["cwd"]
    expected=[REFERENCE["command"][0],"-I","-B",base+"/v60/bench_v60.py",base+"/GER2"]
    if REFERENCE["command"]!=expected:raise ValueError("11-26 argv mismatch")
    return [str(python),"-I","-B",str(bundle/"v60/bench_v60.py"),str(bundle/"GER2")]

def validate(rec):
    if rec["code"]!=0 or rec["cwd"]!=str(Path(rec["cwd"]).absolute()) or rec["elapsed"]<=0:
        raise ValueError("incomplete bench")
    if rec["argv"]!=command(Path(rec["argv"][0]),Path(rec["cwd"])):raise ValueError("incorrect bench invocation")
    if sha256(rec["stdout"].encode()).hexdigest()!=rec["stdout_sha256"]:raise ValueError("bench output hash")
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("python",type=Path);ap.add_argument("bundle",type=Path)
    ap.add_argument("receipt",type=Path);a=ap.parse_args()
    cmd=command(a.python.absolute(),a.bundle.absolute())
    with a.receipt.open("x") as f:
        t=time.monotonic()
        p=subprocess.run(cmd,cwd=a.bundle.absolute(),capture_output=True,text=True)
        r=dict(argv=cmd,cwd=str(a.bundle.absolute()),code=p.returncode,stdout=p.stdout,stderr=p.stderr,
               stdout_sha256=sha256(p.stdout.encode()).hexdigest(),elapsed=time.monotonic()-t)
        json.dump(r,f,indent=2);f.write("\n")
    validate(r)
