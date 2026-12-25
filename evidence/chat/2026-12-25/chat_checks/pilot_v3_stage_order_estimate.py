"""Audit planning estimate (floating point, no guarantee): how many boxes and CPU seconds a parent needs under two stage orders.
The enclosure width is modelled as |centre value| +- sum h|grad| + F * sum h h' int|second derivative|, with F fitted to the 8 measured entry boxes."""
import json,sys,functools
from fractions import Fraction as F
import numpy as np
from anc import *
R='/home/claude/ent_kiou/evidence/astra/2026-12-25/COMMON_KERNEL_ENTRY/'
def parts(I,h):
    lin=sum(h[i]*abs(I[U[i]][0]) for i in range(3)); q=lambda hd: sum(h[i]*hd[k]*I[add(U[i],U[k])][1] for i in range(3) for k in range(3)); return I[0,0,0][0],lin,q
def fit():
    fe=[];fh=[]
    for b in json.load(open(R+'inputs/boxes.json')):
        B=[float(F(x)) for x in b['box']]; c=[(B[2*i]+B[2*i+1])/2 for i in range(3)]; h=[(B[2*i+1]-B[2*i])/2 for i in range(3)]
        E,H=jets(b['root'][0],*c,P=12); f=json.loads(open(R+f"results/{b['id']}_q10.stdout.jsonl").read())['fields']
        for V,I,out in(('e2',E,fe),('H',H,fh)):
            _,lin,q=parts(I,h); T=sum(float(F(f[f'{V}_{a}_term'][1])) for a in 'str'); out.append((T-lin)/q(h))
    return fe,fh
fe,fh=fit(); 
if __name__=="__main__": print("fitted F: e''",np.round(fe,1)," H",np.round(fh,1))
FE=float(np.median(fe)); FH=float(np.median(fh))
@functools.lru_cache(None)
def ev(ax,c): return jets(ax,*c,P=10)
def decide(ax,b,half=(1,1,1),k=1.0):
    c=tuple(float((x[0]+x[1])/2) for x in b); h=[float((x[1]-x[0])/2) for x in b]; hd=[h[i]*half[i] for i in range(3)]
    E,H=ev(ax,c); v,lin,q=parts(E,h); w=lin+k*FE*q(hd)+.0015
    if v+w<0: return 'e2'
    if float(b[2][0])==0: return 'H' if v-w>0 else None     # H(r)=int_0^1 e''(vr)dv on a box that starts at r=0
    vh,lh,qh=parts(H,h); wh=lh+k*FH*qh(hd)+.0015
    return 'H' if abs(vh)>wh else None
def tree(ax,par,mode,cap=120,k=1.0,maxd=24):
    P=parent(*par); w0=[x[1]-x[0] for x in P]; st=[(P,0)]; cost=0;n=0;dm={};left=0
    while st:
        b,d=st.pop(); s_t=float(b[0][1]*b[1][1]); u=.33+max(0,(s_t-3.6))*.035; n+=1
        cost+=.1; r=None
        for name,c,half in ((('q10',u,(1,1,1)),('q14',3.4*u,(.5,.5,1)),('q16',7.9*u,(.5,.5,.5))) if mode=='four' else (('q10',u,(1,1,1)),)):
            cost+=c; r=decide(ax,b,half,k)
            if r: break
        if r: dm[d]=dm.get(d,0)+1
        elif d>=maxd: left+=1
        else:
            rel=[(b[i][1]-b[i][0])/w0[i] for i in range(3)]; i=rel.index(max(rel)); m=(b[i][0]+b[i][1])/2
            lo=[list(x) for x in b]; hi=[list(x) for x in b]; lo[i][1]=m; hi[i][0]=m; st+=[(hi,d+1),(lo,d+1)]
        if cost>cap: return dict(done=False,boxes=n,cpu=round(cost),depths=dm,open=len(st))
    return dict(done=left==0,boxes=n,cpu=round(cost),depths=dm,left=left)
if __name__=="__main__":
    pil={tuple(x['root']) for x in json.load(open('/home/claude/pil/inputs/pilot.json'))}
    for ax,par in ((2,(3,6,8)),(2,(2,5,10)),(1,(0,1,13)),(2,(1,2,6)),(1,(3,6,6)),(1,(1,2,6)),(2,(3,7,10))):
        if (ax,)+par in pil: print("pilot parent, skipped",(ax,)+par); continue
        for mode in ('four','q10'):
            for k in (1.0,2.0): print((ax,)+par,mode,"fat x%g"%k,tree(ax,par,mode,cap=300,k=k),flush=True)
