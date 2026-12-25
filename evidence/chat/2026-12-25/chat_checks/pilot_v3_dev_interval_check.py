import json,sys
from fractions import Fraction as F
import random
from anc import *
random.seed(5); n=bad=0
for fn in ("dev/tests.jsonl","dev/high_degrees.jsonl"):
    for l in open("/home/claude/pil/"+fn):
        d=json.loads(l)
        if "box" not in d or d["method"] is None: continue
        b=[float(F(x)) for x in d["box"]["box"]]; ax=d["box"]["root"][0]; r=d["raw"]
        for _ in range(3):
            c=[b[2*i]+(b[2*i+1]-b[2*i])*random.random() for i in range(3)]
            E,H=jets(ax,*c,P=14)
            for k,v in (("e2",E[0,0,0][0]),("H",H[0,0,0][0])):
                if k in r:
                    lo,hi=[float(F(x)) for x in r[k]]; n+=1
                    if not lo-1e-3<=v<=hi+1e-3: bad+=1; print("OUT",d["box"]["id"],d["n"],k,lo,v,hi)
print(n,"values, outside:",bad)
