"""Audit planning estimate (floats): k=1..3 parents crossed by H=0 under exact ranges of H and E only; and the number of k=0 parents crossed by A=0."""
import numpy as np, itertools, sys, os
from collections import Counter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import v5_design_quad as Q
def AB(ax,s,t,r0):
    g,e=Q.val(ax,s,t,r0);return g/r0,e
def tree(ax,j,l,k,maxd=24):
    P=[1+.55*j,1+.55*(j+1),1+.625*l,1+.625*(l+1),k/16,(k+1)/16];w=[.55,.625,.0625];N=9;M=4
    S=np.linspace(P[0],P[1],N);T=np.linspace(P[2],P[3],N);R=np.linspace(P[4],P[5],M)
    G=np.array([[[AB(ax,s,t,r) for r in R] for t in T] for s in S])
    if G[...,0].min()>0 or G[...,0].max()<0: return 'no zero of H'
    def ip(s,t,r):
        x=[(s-P[0])/w[0]*(N-1),(t-P[2])/w[1]*(N-1),(r-P[4])/w[2]*(M-1)];i=[min(int(x[0]),N-2),min(int(x[1]),N-2),min(int(x[2]),M-2)];u=[x[a]-i[a] for a in range(3)];o=0
        for c in itertools.product((0,1),repeat=3): o=o+np.prod([u[a] if c[a] else 1-u[a] for a in range(3)])*G[i[0]+c[0],i[1]+c[1],i[2]+c[2]]
        return o
    st=[(P,0)];n=0;op=0;h=Counter();dm=0
    while st and n<20000:
        b,d=st.pop();n+=1;V=np.array([ip(s,t,r) for s in b[:2] for t in b[2:4] for r in b[4:]]);o='1' if V[:,0].min()>0 or V[:,0].max()<0 else '2' if V[:,1].max()<0 else None
        if o: h[o]+=1;dm=max(dm,d)
        elif d==maxd: op+=1
        else:
            i=max(range(3),key=lambda i:((b[2*i+1]-b[2*i])/w[i],-i));m=(b[2*i]+b[2*i+1])/2;L=list(b);Z=list(b);L[2*i+1]=m;Z[2*i]=m;st+=[(Z,d+1),(L,d+1)]
    return dict(boxes=n,closed=dict(h),open=op,maxdepth=dm,left=len(st))
for p in((1,0,3,1),(2,0,7,1),(2,1,7,1),(1,2,0,2),(1,1,2,2),(2,1,7,3),(2,2,7,2)): print(p,tree(*p),flush=True)
c=Counter();who=[]
for ax,j,l in itertools.product((1,2),range(4),range(8)):
    v=[Q.val(ax,1+.55*(j+a/4),1+.625*(l+b/4),.002)[1] for a in range(5) for b in range(5)]
    if min(v)<0<max(v): c[ax]+=1;who.append((ax,j,l))
print('k=0 parents crossed by A=0',dict(c),who)
