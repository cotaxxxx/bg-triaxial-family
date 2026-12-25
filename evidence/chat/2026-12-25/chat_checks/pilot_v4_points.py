"""Audit floats (no guarantee): values at points of decided leaves and at v4 depth-limit boxes; ledger counts for the cause analysis."""
import sys,json,glob,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from collections import Counter
import numpy as np
from v4_design_pole import g12,quad
def polar(P=16,q=12,Pp=8):
    x,w=np.polynomial.legendre.leggauss(q)
    def comp(a,b,n):
        e=np.linspace(a,b,n+1);return np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(n)]),np.concatenate([(e[i+1]-e[i])/2*w for i in range(n)])
    a,wa=comp(0,np.pi,P);p,wp=comp(0,np.pi/2,Pp);A,Ph=np.meshgrid(a,p,indexing='ij');return 2*np.sin(A.ravel()/2),Ph.ravel(),np.outer(wa*np.sin(a)/2,wp/(np.pi/2)).ravel()
Qi=polar();Qp=quad(40,10,3.,16); val=lambda ax,s,t,r:g12(ax,s,t,r,Qp if r>.7 else Qi)
def leaves(R):
    for f in sorted(glob.glob(R+'/*.jsonl')):
        n=os.path.basename(f)[:-6];cur=[]
        for l in open(f):
            x=json.loads(l)
            if x['type']=='node': yield n,x,cur;cur=[]
            elif x['type'] not in('begin','end'): cur.append(x)
random.seed(4);bad=0;m=0;rule4=Counter();epos=Counter();cw=[];i4=[];dl=[]
for n,x,cur in leaves(sys.argv[1]):
    b=[float(F(v)) for v in x['box']];ax=int(n[0]);k=int(n.split('_')[3]);acc={q:[float(F(v)) for v in p] for q,p in x.get('accepted',{}).items()} if x.get('accepted') else {}
    if x['status']=='COVERED':
        rule4[x['inequality'],'r0=0' if b[4]==0 else 'r0>0']+=1
        for c in range(2):
            s,t,r=[b[2*j]+(b[2*j+1]-b[2*j])*random.random() for j in range(3)]; r=max(r,1e-3) if b[5]>1e-3 else b[5]
            g,e=val(ax,s,t,r);H=g/r;V={'H':H,'e2':e,'Hu':(e-H)/(2*r*r)}
            ok={'H>0':H>0,'H<0':H<0,'e2<0':e<0,'Hu<0':V['Hu']<0}[x['inequality']]; m+=1
            for q in('H','e2'):
                if q in acc and not acc[q][0]-2e-5<=V[q]<=acc[q][1]+2e-5: ok=False
            if not ok: bad+=1;print('OUT',n,x['path'],x['inequality'],V,acc)
    if x['status'] in('SPLIT','DEPTH_LIMIT') and 'e2' in acc:
        z=0 if k<4 else 1 if k<12 else 2; epos[z,'E>0' if acc['e2'][0]>0 else 'other']+=1
    if x['status']=='DEPTH_LIMIT': dl.append((n,b,acc))
    for s in cur:
        if s['type']=='stage' and s['method']=='E': e=s['raw']['e2_center'];cw.append(float(F(e[1])-F(e[0])))
        if s['type']=='stage' and s['n']==6 and k<4:
            q=s['raw']['_integrals'].get('zero_e4')
            if q: w=float(F(s['raw']['I40'][1])-F(s['raw']['I40'][0]))/6; i4.append((len(x['path']),w,float(F(q['widths']['angular'][1]))/6))
print('points',m,'outside or contradicting',bad); print('v4 leaves by rule',dict(rule4)); print('undecided boxes with e2 known positive, by zone',dict(epos))
cw.sort();print('q10 centre point width min/med/max',cw[0],cw[len(cw)//2],cw[-1])
for lo,hi in((0,3),(12,16),(22,25)):
    q=sorted((w,a) for d,w,a in i4 if lo<=d<hi);print('B width at depth',lo,hi-1,len(q),'min %.2f med %.2f'%(q[0][0],q[len(q)//2][0]),'angular part med %.2f'%q[len(q)//2][1])
print('depth-limit',len(dl),Counter((n,'r0=0' if b[4]==0 else 'r0>0','E>0' if a['e2'][0]>0 else 'E?') for n,b,a in dl))
for n,b,a in dl[::max(1,len(dl)//12)]:
    s,t=(b[0]+b[1])/2,(b[2]+b[3])/2;ax=int(n[0]);r=max(b[5],.03);g,e=val(ax,s,t,r);e0=val(ax,s,t,1e-3)[1];g5,e5=val(ax,s,t,.05);print('  ',n,[round(v,4) for v in b],'A~%.5f'%e0,'Hu(.05)~%.3f'%((e5-g5/.05)/(2*.0025)))
r3=Counter()
for n,x,cur in leaves(sys.argv[2]):
    if x['status']=='COVERED' and int(n.split('_')[3])<4: r3[x['inequality'],'r0=0' if F(x['box'][4])==0 else 'r0>0']+=1
print('v3 centre leaves by rule',dict(r3))
w3=Counter()
for n,x,cur in leaves(sys.argv[2]):
    for s in cur:
        if s['type']=='stage' and 'I40' in s['raw'] and len(x['path'])>=12: w3[s['n']]=max(w3[s['n']],1e-9); w3['min%d'%s['n']]=min(w3.get('min%d'%s['n'],9e9),float(F(s['raw']['I40'][1])-F(s['raw']['I40'][0]))/6)
print('v3 narrowest B width at depth>=12 by q',{k:round(v,3) for k,v in w3.items() if str(k).startswith('min')})
