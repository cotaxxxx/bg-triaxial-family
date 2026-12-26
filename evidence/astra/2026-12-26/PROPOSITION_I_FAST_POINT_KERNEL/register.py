"""Freeze a sample before reading any result values. No numerical evaluation."""
import argparse, hashlib, itertools, json
from pathlib import Path

COVER_SHA = "0a7edbdff6fa51d4f184f2ef912ee603e18e88717fdadf8e8985117dc240ff9e"
COUNTS = [39040, 93328, 149745, 2408, 2408]
N = 200
SEED = "2026-12-26/P-fast-point/v1/1ff8188/31d73ca"

def dump(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), allow_nan=False)

def digest(b):
    return hashlib.sha256(b).hexdigest()

def design(path):
    raw = Path(path).read_bytes()
    if digest(raw) != COVER_SHA:
        raise ValueError("frozen cover.json SHA-256")
    tables = json.loads(raw)["rows"]
    if [d["j"] for d in tables] != list(range(5)):
        raise ValueError("table order")
    return tables

def make(path):
    tables = design(path)
    groups = []
    for j, table in enumerate(tables):
        keys = []
        for i, (_, ne, _, nz, _) in enumerate(table["rows"]):
            keys.extend((j, i, k, h, l) for k, h, l in itertools.product(
                range(table["nt"]), range(ne if j else ne//2), range(nz)))
        if len(keys)!=COUNTS[j] or len(set(keys))!=len(keys):
            raise ValueError("fixed total")
        # Mandatory first/last key, and first central node for G/F′.
        forced={keys[0],keys[-1]}
        if j in (2,4):
            centre=next((k for k in keys if 2*k[4]+1==table["rows"][k[1]][3]),None)
            if centre is None:
                raise ValueError("no central node")
            forced.add(centre)
        rank=lambda k:(digest((SEED+"|"+dump(k)).encode()),k)
        selected=forced|set(sorted(set(keys)-forced,key=rank)[:N-len(forced)])
        if len(selected)!=N:
            raise ValueError("fixed selection size")
        groups.append({"j":j,"keys":sorted(selected)})
    return {"schema":"P-fast-point/selection/1","seed":SEED,
            "cover_sha256":COVER_SHA,"counts":COUNTS,
            "rule":"first, last, first central G/F-prime; then lowest SHA-256(seed|canonical key); sort IDs",
            "groups":groups}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("cover")
    p.add_argument("output")
    a=p.parse_args()
    with Path(a.output).open("x",encoding="utf-8") as f:
        f.write(dump(make(a.cover))+"\n")
