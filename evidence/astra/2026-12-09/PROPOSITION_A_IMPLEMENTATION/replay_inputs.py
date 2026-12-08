"""Compare frozen projections with read-only original producer RESULT directories."""
import argparse
import gzip
import json
from pathlib import Path
from geometry import HOME_DIR
from run import file_hash
from check import require

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("v2",type=Path);ap.add_argument("v3",type=Path);ap.add_argument("correspondence",type=Path)
    a=ap.parse_args();data=HOME_DIR/"inputs"
    lock=json.loads((data/"source-lock.json").read_text())
    for commit,rows in lock.items():
        folder=a.v2 if commit.startswith("862220c") else a.v3
        for name,h in rows.items():require(file_hash(folder/name)==h,"upstream identity "+name)
    def entries(path):
        with path.open() as fp:
            for line in fp:yield json.loads(line)
    def dy(b):return [x["n"]+"@"+str(x["e"]) for x in b]
    rows=[]
    for x in entries(a.v2/"charts.jsonl"):
        if x["status"]=="CHART":
            rows.append([x["id"],x["quantity"],dy(x["box"]),"curve",x["cross"],x["direction"]])
    bp=next(x for x in entries(a.v3/"work/local/proof/intersections.jsonl") if x.get("name")=="bp")
    chart=bp["common_chart"]
    for q in ("D1","D2"):rows.append([bp["id"]+"."+q,q,dy(chart["box"]),"curve",1,chart["direction"]])
    for q in ("Z1","Z2","D1","D2"):
        for x in entries(a.v3/f"work/main/{q}/charts.jsonl"):
            if x["status"]=="CHART":rows.append([x["id"],q,dy(x["box"]),"extended",x["parent"]])
    for x in entries(a.v2/"boxes.jsonl"):
        if x["status"] in ("SIGN_POS","SIGN_NEG"):
            rows.append([x["id"],x["quantity"],dy(x["box"]),"sign",1 if x["status"]=="SIGN_POS" else -1])
    with gzip.open(data/"map.jsonl.gz","rt") as fp:require(rows==[json.loads(l) for l in fp],"map projection")
    lines=[l for l in (a.correspondence/"RESULT_SHA256SUMS.txt").read_text().splitlines()
           if l.split()[1].startswith(("scan/","isolate/")) and l.endswith(("_By.json","_Bx.json","_Ny.json","_Nx.json"))]
    require(lines==(data/"coefficients.sha256").read_text().splitlines(),"coefficient projection")
    print(len(rows),"sign/graph records match their source rows")
if __name__=="__main__":main()
