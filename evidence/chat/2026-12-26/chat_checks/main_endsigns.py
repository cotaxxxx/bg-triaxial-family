"""Does the existing four-curve atlas (Paper II ledgers, copied in the bundle) settle the end signs?  Own code.
(1) exact cover of D for each curve; (2) atlas sign against certified H at r=1 in the main-run leaves; (3) atlas sign against own quadrature."""
import sys,os,gzip,json,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from collections import Counter,defaultdict
import numpy as np, v4_points_quad as Q
d=lambda s:F(int(s.split('@')[0]))*F(2)**int(s.split('@')[1])
R=[json.loads(l) for l in gzip.open('/home/claude/mb/evidence/astra/2026-12-25/PROPOSITION_A_MAIN_RUN/outer/inputs/map.jsonl.gz','rt')]
B=defaultdict(list)
for i,q,b,k,*v in R: B[q].append((tuple(map(d,b)),k,v,i))
D=(F(5,16),F(1),F(1),F(6))
def cover(T,rs):
    ev=sorted({T[0],T[1],*(x for b in rs for x in b[:2] if T[0]<=x<=T[1])});pr=ev+[(a+b)/2 for a,b in zip(ev,ev[1:])]
    ev2=np.array([[float(v) for v in b] for b in rs])
    for y in pr:
        c=[rs[i] for i in np.nonzero((ev2[:,0]<=float(y)+1e-9)&(ev2[:,1]>=float(y)-1e-9))[0]]
        e=T[2]
        for a,b in sorted((b[2],b[3]) for b in c if b[0]<=y<=b[1]):
            if a>e: return False
            e=max(e,b)
        if e<T[3]: return False
    return True
for q in B:
    rs=[b for b,*_ in B[q]];ar=Counter()
    for b,k,v,_ in B[q]: ar[(k,v[0]) if k=='sign' else 'curve']+=float((b[1]-b[0])*(b[3]-b[2]))/(11/16*5)
    print(q,'covers D',cover(D,rs),'boxes',len(rs),'area share',{str(k):round(v,4) for k,v in ar.items()})
LV=[]
for p in(0,1): LV+=pickle.load(open('/home/claude/work/mainleaves%d.pkl'%p,'rb'))[0]
con=ov=0
S={q:np.array([[*map(float,b),v[0]] for b,k,v,_ in B[q] if k=='sign']) for q in B}
for id,path,b,rule,acc in LV:
    if b[5]!=1 or 'H' not in acc: continue
    lo,hi=acc['H']
    if lo<=0<=hi: continue
    m=S['D'+id[0]];y0,y1=1/b[1],1/b[0]
    o=m[(np.maximum(m[:,0],y0)<np.minimum(m[:,1],y1)-1e-12)&(np.maximum(m[:,2],b[2])<np.minimum(m[:,3],b[3])-1e-12)]
    ov+=len(o);con+=int((o[:,4]!=(1 if lo>0 else -1)).sum())
print('certified H(1) sign against atlas: overlaps',ov,'conflicts',con)
rng=np.random.default_rng(5)
for q,r in(('Z1',.02),('Z2',.02),('D1',1.),('D2',1.)):
    m=S[q];bad=0;w=9;n=400
    for x in m[rng.choice(len(m),n,replace=False)]:
        y=x[0]+(x[1]-x[0])*rng.random();z=x[2]+(x[3]-x[2])*rng.random();g,e=Q.val(int(q[1]),1/y,z,r);h=g/r
        if h*x[4]<=0: bad+=1;w=min(w,abs(h));ex=(q,1/y,z,h)
    print(q,'own quadrature sign failures',bad,'of',n,ex if bad else '')
