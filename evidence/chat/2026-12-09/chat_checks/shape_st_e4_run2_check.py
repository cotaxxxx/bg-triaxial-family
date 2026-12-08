"""chat check of E4 RUN2 (b41e95d): exact volume accounting, leaf positivity, disjointness, comparison with the 2026-11-26 E4."""
import json,sys,itertools
from fractions import Fraction as F
O='evidence/dig/2026-11-26/E4_PC_RESULT/E4_RESULT/cases'; N='evidence/dig/2026-12-08/SHAPE_ST_E4_PC_RESULT_RUN2/e4_output/cases'
def rows(p): return [json.loads(l) for l in open(p) if l.strip()]
def vol(b): 
    v=F(1)
    for lo,hi in b: v*=F(hi)-F(lo)
    return v
def lo(iv): m,e=iv[0]; return F(int(m))*F(2)**e
def inside(b,root): return all(F(r[0])<=F(x[0]) and F(x[1])<=F(r[1]) for x,r in zip(b,root))
def disjoint(a,b): return any(F(x[1])<=F(y[0]) or F(y[1])<=F(x[0]) for x,y in zip(a,b))
ids=["0,0,27,7,0","1,3,27,7,0","2,5,0,23,0","2,5,27,7,0","3,7,0,23,0","3,7,4,15,0","3,7,10,0,0","3,7,27,7,0"]
for cid in ids:
    out=[]
    for tag,base in (("old",O),("new",N)):
        root=json.load(open(f"{base}/{cid}/summary.json"))["root"]; rv=vol(root)
        L=rows(f"{base}/{cid}/leaves.jsonl"); P=rows(f"{base}/{cid}/pending.jsonl")
        assert all(inside(x["box"],root) for x in L+P)
        boxes=[x["box"] for x in L+P]
        assert all(disjoint(a,b) for a,b in itertools.combinations(boxes,2)), "overlap"
        cv=sum(vol(x["box"]) for x in L); pv=sum(vol(x["box"]) for x in P)
        assert cv+pv==rv,(tag,cid,cv,pv,rv)
        assert all(lo(x["interval"])>0 for x in L)
        minlo=min(float(lo(x["interval"])) for x in L)
        out.append("%s: leaves %2d pending %2d covered %5.1f%% min lower bound %.3g widest pending depth %d"%(tag,len(L),len(P),100*float(cv/rv),minlo,min(x.get("depth",0) for x in P) if P else -1))
    print(cid," | ".join(out))
