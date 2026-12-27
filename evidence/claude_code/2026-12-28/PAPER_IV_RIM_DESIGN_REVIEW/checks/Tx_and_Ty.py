# audit item 4: T_x - T_y versus a-b (same point). float; and the ledger: is T_x > 0 readable on every strip of the curve T_y = 0 ?
import sys, json, gzip, numpy as np, own_rim as rim   # usage: python3 Tx_and_Ty.py map.jsonl.gz strips_exact.json
from fractions import Fraction as F
rows=[]
for y in (.3125,.45,.6,.8,.95,.99):
    for z in (1.,2.,3.5,6.):
        n=2*int(max(100,12*z/y)); e=1e-5; X=rim.parts(e,y,z,90,n); Y=rim.parts(np.pi/2-e,y,z,90,n); k=1/y-y
        rows.append(((X[0]-Y[1])/k,(X[0]-X[1]/np.sin(e))/k,(Y[0]/np.cos(np.pi/2-e)-Y[1])/k,y,z))
print("min (Tx-Ty)/(1/y-y)",min(rows)); print("examples (Tx-Ty)/k, C at e_x, C at e_y:"); [print(np.round(r,4)) for r in rows[::5]]
dy=lambda s:F(int(s.split("@")[0]))*F(2)**int(s.split("@")[1]); L=[json.loads(l) for l in gzip.open(sys.argv[1],'rt')]
box={q:[([dy(s) for s in r[2]],r[4]) for r in L if r[1]==q and r[3]=="sign"] for q in ("D1","D2")}
def cover(b,q,s,depth=0):      # is the box covered by sign boxes of q with sign s ?
    y0,y1,z0,z1=b
    if any(t==s and c[0]<=y0 and y1<=c[1] and c[2]<=z0 and z1<=c[3] for c,t in box[q]): return []
    if depth>=10: return [b]
    if depth%2: m=(z0+z1)/2; P=[(y0,y1,z0,m),(y0,y1,m,z1)]
    else: m=(y0+y1)/2; P=[(y0,m,z0,z1),(m,y1,z0,z1)]
    return [x for p in P for x in cover(p,q,s,depth+1)]
S=json.load(open(sys.argv[2])); 
for q,o,s in (("D1","D2",1),("D2","D1",-1)):
    bad=[]
    for t in S[q]:
        b=tuple(F(v) for v in t["box"])
        if b[1]>=F(5,16): 
            r=cover(b,o,s); 
            if r: bad.append((t["id"],[float(v) for v in b],len(r)))
    print("strips of",q,"not fully covered by the needed sign of",o,":",len(bad),"of",len(S[q]),bad[:6])
