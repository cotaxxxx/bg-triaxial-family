"""Rebuild covers, inequalities and primary table; do not trust stored panel counts.
The expensive same-node/reference integral values themselves are saved enclosures,
not re-integrated by this ledger verifier."""
from geometry import *
from points import point
from primary import *
from cert import verify_edges
import reference
from pathlib import Path
import json
def load(p):return json.loads(Path(p).read_text())
def verify_point(out,i,tick):
    base=out/f"p{i:02d}";rec=load(base/"record.json");P=point(i)
    need(rec["id"]==i,"point ID")
    pan=dec_panels(rec["panels"]);need(set(pan)=={k for k,_,_ in ranges(P)},"panels")
    q=degree(P,pan)
    need(q==rec["q"],"degree")
    table,trigs,rows,weights,pe,mom,me,we=prepare(P,pan,q)
    need(table==load(base/"table.json") and trigs==load(base/"trig.json"),"angular table")
    verify_edges(P,pan,rec["edge_paths"]);tick()
    re=reference.verify(P,rec["reference_paths"])
    need(unpack(rec["reference_err"]) .upper()>=re,"reference error")
    rnd,m=round_error(P,table);chi=qual(P,pan,q)
    for key,val in [("round",rnd),("chi",chi),("phi",pe),("weight_err",we),("moment_err",me)]:
        need(unpack(rec[key]).upper()>=val,"recorded bound "+key)
    E=from_native(P,rec["native"])
    exact=[unpack(x) for x in rec["same"]];ref=[unpack(x) for x in rec["reference"]]
    vals=[unpack(x) for x in rec["E"]]
    R=rnd+chi+pe
    for j in range(3):
        need(abs(E[j]-exact[j]).upper()<=rnd,"same nodes")
        need(vals[j].contains(E[j]+radius(R)),"result interval")
        need(vals[j].overlaps(ref[j]),"reference overlap")
    W=unpack(rec["W3"])
    need(W.contains(vals[2]/P["q3"]) and W.rad()<=HALF,"W3 or halfwidth")
    if P["surface"] and P["shape"]==(F(1),F(1)):
        need(W.contains(PI*PI/32),"sphere")
    need(rec["repeat"]==rec["native"] and rec["avx2"]==rec["native"],"repeat bits")
    return True

if __name__=="__main__":
    import sys
    from gate import verify_output
    if len(sys.argv)!=2:raise SystemExit("audit.py OUTPUT_DIRECTORY (audit environment only)")
    p=Path(sys.argv[1]);verify_output(p)
    for i in range(40):
        verify_point(p,i,lambda:None)
        print("verified",i,flush=True)
