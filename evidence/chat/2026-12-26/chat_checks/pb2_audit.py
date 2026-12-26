"""Audit of cdc9d1d's successor 7ad79c7. Own code; the bundle's code is not run."""
import json,sys,os,numpy as np
from fractions import Fraction as F
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import p_check as p
D='/home/claude/pb2/evidence/astra/2026-12-26/PROPOSITION_P_PILOT_V2/dev/'
J=lambda n:[json.loads(l) for l in open(D+n+'.jsonl')]
fl=lambda v:float(F(v))
def setq(nt,panels,NP):
    x,w=np.polynomial.legendre.leggauss(nt);e=np.linspace(0,1,panels+1);tau=np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(panels)]);tw=np.concatenate([(e[i+1]-e[i])/2*w for i in range(panels)])
    p.TH=np.pi*tau**2;p.WT=2*np.pi*tau*tw*np.sin(p.TH)/2;p.NP=NP;p.PH=2*np.pi*(np.arange(NP)+.5)/NP
setq(40,4,256)
val=lambda s,t,i,r,w:(lambda c:(c[1] if w>0 else c[2],c[3]))(p.allC(s,t,i-1,r,w,6 if w else 1))
f=J('field');print('field rows',len(f),'contained',sum(F(a['new'][0])<=F(a['reference'])<=F(a['new'][1]) for a in f),'old contained',sum(F(a['old'][0])<=F(a['reference'])<=F(a['old'][1]) for a in f if a['old']),'of',sum(a['old'] is not None for a in f))
co={'C':(1,0),'R':(0,1),'C+R':(1,1),'C-R':(1,-1)};n=ok=0;wr=0;mx=0
cache={}
def get(x,i):
    k=(tuple(x),i)
    if k not in cache: cache[k]=val(x[0],x[1],i,x[2],x[3])
    return cache[k]
for a in J('integrals'):
    x=[fl(v[0]) for v in a['X']];c=co[a['label']]
    if a['p']<0: v=get(x,a['i'])
    elif a['p']==3 and x[3]==0: v=(0.,0.)   # even in w
    else:
        h=2e-3 if a['p']!=3 else 2e-3*min(1,x[3]*8);g=[]
        for m in(-2,-1,1,2): y=list(x);y[a['p']]+=m*h;g.append(np.array(get(y,a['i'])))
        v=(8*(g[2]-g[1])-(g[3]-g[0]))/(12*h)
    y=c[0]*v[0]+c[1]*v[1];lo,hi=map(fl,a['v']);inn=lo-1e-7<=y<=hi+1e-7
    if a['exe']=='p': n+=1;ok+=inn;mx=max(mx,abs(y-a['ref']))
    else: wr+=not inn
print('angular integrals: new kernel inside',ok,'of',n,'; old combined outside',wr,'; my value against theirs, largest difference %.1e'%mx)
print('--- width points and cost per angular integral')
for fn in('widths','rim','outer'):
    for a in J(fn):
        x=[fl(v[0]) for v in a['X']];v=get(x,a['axis'])
        iv={}
        for rc in a['receipts']:
            z=[fl(u) for u in rc['result']['assembly']['interval']];o=iv.get(rc['name'],z);iv[rc['name']]=[max(o[0],z[0]),min(o[1],z[1])]
        print(x,'axis',a['axis'],'kind',a['actual'],'inside',iv['C'][0]-1e-6<=v[0]<=iv['C'][1]+1e-6,iv['R'][0]-1e-6<=v[1]<=iv['R'][1]+1e-6,'| C q14, q16: s',[round(r['elapsed'][0],2) for r in a['receipts'] if r['name']=='C'],'panels',[r['result']['rows'][0]['raw']['panels'] for r in a['receipts'] if r['name']=='C'],'integrals',[len(r['result']['rows']) for r in a['receipts'] if r['name']=='C'])
for a in J('examples')[-3:]: print({k:(v if k!='result' else '..') for k,v in a.items() if k in('label','q','c1','cpu_wall','parts','elapsed','status','width')})
