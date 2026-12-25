"""Audit check of the v4 bundle's saved development records (own floats, own rational replay). No bundle code is imported or run."""
import sys,json,random,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from collections import Counter
from v4_design_pole import g12,quad
B=sys.argv[1]; Qp=quad(40,10,3.,16)
import numpy as np
def polar(P=16,q=12,Pp=8): # W=2 sin(a/2): no end singularity at the far pole
    x,w=np.polynomial.legendre.leggauss(q)
    def comp(a,b,n):
        e=np.linspace(a,b,n+1);return (np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(n)]),np.concatenate([(e[i+1]-e[i])/2*w for i in range(n)]))
    a,wa=comp(0,np.pi,P);p,wp=comp(0,np.pi/2,Pp);A,Ph=np.meshgrid(a,p,indexing='ij')
    return 2*np.sin(A.ravel()/2),Ph.ravel(),np.outer(wa*np.sin(a)/2,wp/(np.pi/2)).ravel()
Qi=polar()
J=lambda n:[json.loads(l) for l in open(f'{B}/{n}')]
box=json.load(open(B+'/DEV_BOXES.json'))['boxes']; raw=J('dev/raw.jsonl'); fl=lambda p:tuple(float(F(x)) for x in p)
man=[tuple(x['root']) for x in json.load(open(B+'/inputs/pilot.json'))]; kinds=Counter(x['kind'] for x in json.load(open(B+'/inputs/pilot.json')))
old={tuple(x['root']) for x in json.load(open(B+'/inputs/v3.json'))}
print('manifest',len(man),kinds,'unique',len(set(man)),'dev overlap',[b['root'] for b in box if tuple(b['root']) in set(man)|old])
for b in box: # path -> box
    r=b['root']; g=[1+F(11*r[1],20),1+F(11*(r[1]+1),20),1+F(5*r[2],8),1+F(5*(r[2]+1),8),F(r[3],16),F(r[3]+1,16)]; w=[g[1]-g[0],g[3]-g[2],g[5]-g[4]]
    for c in b['path']:
        k=max(range(3),key=lambda a:((g[2*a+1]-g[2*a])/w[a],-a)); m=(g[2*k]+g[2*k+1])/2; g[2*k+(1 if c=='0' else 0)]=m
    assert [str(x) for x in g]==b['box'],b
random.seed(1); bad=0;n=0;mind=9
def e12(ax,s,t,r): return g12(ax,s,t,r,Qp if r>.7 else Qi)
h=1e-3
for R in raw:
    b=box[R['index']];ax=b['root'][0]; raw_=R.get('raw') or (json.loads(R['stdout'])['fields'] if R['part']=='Ecompare' else None)
    if raw_ is None: continue
    c=fl(R['box']); ext=(*c[:4],0.,c[5]) if R['part']=='E' else c
    pts=[[x[0]+(x[1]-x[0])*random.random() for x in ((ext[0],ext[1]),(ext[2],ext[3]),(ext[4],ext[5]))] for _ in range(10)]+[[ext[i],ext[2+j],max(ext[4+k],1e-3)] for i in(0,1) for j in(0,1) for k in(0,1)]
    for s,t,r in pts:
        g,e=e12(ax,s,t,r); V={'E_star':e}
        if R['part'] in('E','Ecompare','C1') and r<.99:
            V['e2_s']=(e12(ax,s+h,t,r)[1]-e12(ax,s-h,t,r)[1])/(2*h);V['e2_t']=(e12(ax,s,t+h,r)[1]-e12(ax,s,t-h,r)[1])/(2*h);V['e2_r']=(e12(ax,s,t,r+h)[1]-e12(ax,s,t,r-h)[1])/(2*h)
        if R['part'] in('direct','C1') : V['H']=g/r;V['e2']=e;V['Hu']=(e-g/r)/(2*r*r)
        if c[5]==1: T,N=e12(ax,s,t,1.);V['T']=T;V['N']=N
        for k,v in V.items():
            if k in raw_:
                l,u=fl(raw_[k]);n+=1;tol=1e-4 if k!='Hu' else 1e-2
                if not l-tol<=v<=u+tol: bad+=1;print('OUT',R['index'],R['q'],R['part'],k,l,v,u,(s,t,r))
print('values compared',n,'outside',bad)
# positive-radius E channels: v4 against the separately built v3 entry, exact strings
def chans(o,out):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in('e2_s','e2_t','e2_r') and isinstance(v,list): out.setdefault(k,v)
            else: chans(v,out)
    elif isinstance(o,list):
        for v in o: chans(v,out)
    elif isinstance(o,str) and o.lstrip().startswith('{'): chans(json.loads(o),out)
    return out
for a,v in zip([R for R in raw if R['part']=='Ecompare'],J('dev/v3.jsonl')):
    x,y=chans(json.loads(a['stdout']),{}),chans(v,{}); print('v3 equal',a['index'],len(y)==3 and x==y)
for v in J('dev/dual.jsonl'):
    pass
