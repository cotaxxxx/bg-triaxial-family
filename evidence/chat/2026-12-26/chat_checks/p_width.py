"""What the Proposition A ledgers say about plain interval ranges (method 'direct') against the first-order form (C1)."""
import json,glob
from fractions import Fraction as F
from collections import defaultdict,Counter
import numpy as np
W=defaultdict(list);win=Counter();leaf=Counter();nl=0
for f in glob.glob('/home/claude/mres/out/ledgers/[12]_*_parent.jsonl'):
    k=int(f.split('_')[-2])
    z='mid' if k<12 else 'pole'
    last=None;d=0
    for l in open(f):
        x=json.loads(l)
        if x['type']=='stage':
            last=x['method']+str(x['n']);dep=len(x['path'])
            r=x['raw']
            if x['method']=='direct' and 'H' in r and 'e2' in r:
                for q in('H','e2'): W[z,q,dep].append(float(F(r[q][1])-F(r[q][0])))
        elif x['type']=='node' and x['status']=='COVERED': win[z,last]+=1
print('closing stage',dict(win))
for z in('mid','pole'):
    for q in('H','e2'): print(z,q,'median width of the plain range by depth',{d:round(float(np.median(W[z,q,d])),2) for d in range(0,13) if W[z,q,d]})
