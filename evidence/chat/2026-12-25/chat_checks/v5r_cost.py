"""Panels of the fourth-derivative integral at shape 1/8 and b=1/16, from the v3/v4 ledgers, against the v5 stage caps (dev-box seconds per node)."""
import json,glob,os,sys
from fractions import Fraction as F
from collections import defaultdict
g=defaultdict(set);t={}
for R in sys.argv[1:]:
    for p in glob.glob(R+'/*.jsonl'):
        n='_'.join(os.path.basename(p).split('_')[:4])
        if not n.endswith('_0'): continue
        r=list(map(int,n.split('_')))
        for l in open(p):
            if '"type":"node"' in l:
                x=json.loads(l);b=[float(F(v)) for v in x['box']];boxes=(b,);
                for s in cur:
                    I=s['raw']['_integrals']
                    if b[1]>b[0] and "center_e4" in I and abs(b[5]-.0625)<1e-12:
                        k=round(.55/(b[1]-b[0])),round(.625/(b[3]-b[2])) if b[3]>b[2] else 0
                        g[n,k].add((I['center_e4']['panels'],I['center_e4']['fallback_panels'],round((b[0]+b[1])/2,2)))
                cur=[]
            elif '"type":"begin"' in l: cur=[]
            elif '"type":"stage"' in l: cur.append(json.loads(l))
for (n,k),v in sorted(g.items()):
    if k in((8,8),(16,16),(4,4),(8,4)): m=max(x[0] for x in v);print(n,'shape 1/%d x 1/%d'%k,'cells',len(v),'panels max',m,'fallback',max(x[1] for x in v),'est s q10 %.2f q14 %.2f'%(m*100*1.92e-4,m*196*2.72e-4))
