import math,json,glob,sys,itertools
from fractions import Fraction as F
from hashlib import sha256
from statistics import median
S=[(7,14),(10,12),(13,11),(16,10)]; T=[(6,16),(9,13),(12,12),(15,11),(18,10),(21,10),(24,9),(27,9)]
RR={2:[(10.6,12),(5.4,16),(3.7,20),(2.9,24)],2.1:[(10,12),(5.2,16),(3.6,20),(2.8,26)],2.65:[(8,14),(4.2,18),(2.9,24),(2.4,30)],3.2:[(6.7,14),(3.5,22),(2.5,28),(2.1,36)]}
E=lambda r,n:4*2**28/(r**(n-1)*(r-1))
for j,(r,n) in enumerate(S): m=1+11*(j+.5)/20;h=11/40; print('s',j,'ellipse ok',h*(r+1/r)/2<=.8*m, round(h*(r+1/r)/2/m,4),'lamE %.5f'%(3.5*E(r,n)))
for l,(r,n) in enumerate(T): m=1+5*(l+.5)/8;h=5/16; print('t',l,h*(r+1/r)/2<=.8*m, round(h*(r+1/r)/2/m,4),'lam2E %.5f'%(12.25*E(r,n)))
for L,v in RR.items():
    for k,(r,n) in enumerate(v): b=(k+1)/16; print('r',L,k,b*(r-1/r)/2<=.66/L,round(b*(r-1/r)/2*L,4),'E %.5f'%E(r,n))
def N(i,j,l,k):
    L=2 if i==1 else max(2,1+11*(j+1)/20); L=min(RR,key=lambda q:abs(q-L)); return S[j][1]*T[l][1]*RR[L][k][1]//2
ALL=list(itertools.product((1,2),range(4),range(8),range(4)))
print({p:N(*p) for p in [(2,3,7,0),(2,3,7,1),(2,3,7,2),(2,3,7,3),(1,0,0,3),(2,3,0,3),(1,3,7,0),(1,3,7,1),(1,3,7,2),(1,3,7,3)]},'max',max(N(*p) for p in ALL),'mean',sum(N(*p) for p in ALL)/256)
# ledger
c=[];w=[]
for f in glob.glob('v5/out/result/*.jsonl'):
    for l in open(f):
        d=json.loads(l)
        if d.get('type')!='stage' or d.get('task',{}).get('method')!='Q' or d['task'].get('n')!=16: continue
        try: x=d['raw'][0]['_integrals']['center_e4']
        except Exception: continue
        c.append(x['integral_cpu_s']); w.append((x['widths'],x['panels'],x['nodes'],x['fallback_panels'],d.get('path')))
print(len(c),min(c),median(c),max(c),'nodes',median([a[2] for a in w]),max(a[2] for a in w)); print(w[0])
wid={}
for a in w:
    for k,v in a[0].items(): wid.setdefault(k,[]).append(float(F(v[1])))
print({k:(min(v),median(v),max(v)) for k,v in wid.items()})
# samples
used=set()
import os
for n in os.listdir('.') : pass
root='/home/claude/v6/inp'
for f in glob.glob(root+'/*.json'):
    for x in json.load(open(f)):
        r=tuple(x['root'] if isinstance(x,dict) else x); used.add(r)
print('used',len(used))
dev={(1,1,2,0),(2,1,2,0),(1,2,4,0),(2,2,5,0),(1,0,2,0),(2,0,5,0),(2,3,7,0),(1,0,2,1)}|{(i,3,7,k) for i in(1,2) for k in range(4)}
key=lambda r:sha256(('A20261208|'+'|'.join(map(str,r))).encode()).digest()
for i in (1,2):
    for j in range(4): print(i,j,[min((r for r in ALL if r[0]==i and r[1]==j and r[3]==k and r not in used and r not in dev),key=lambda r:(key(r),r))[2] for k in range(4)])
run=json.load(open('v5/out/result/run.json'))
o=[k for k,v in run['jobs'].items() if not set(v['statuses'])<={'COVERED','INHERITED'}]; print(len(o),sorted(o))
