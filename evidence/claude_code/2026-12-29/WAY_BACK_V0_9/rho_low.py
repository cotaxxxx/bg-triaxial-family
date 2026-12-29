"""d=3,4: is there a shape with C_i=0, dC_i/dt<0 or S_i=0, dS_i/dt<0 for some rho>=0?  net reciprocal part N>0 is needed."""
import sys,time
from core_v09 import *
from scipy.optimize import brentq,minimize
import core_v09 as c; c.T,c.U,c.W=map(np.asarray,c.nodes(lo=-60.,n=12,step=2.5))
globals().update(T=c.T,U=c.U,W=c.W)
d=int(sys.argv[1]); t0=time.time(); rng=np.random.default_rng(d)
def ev(x,i,s,where):
    x=np.clip(x,-7,5); low=-np.cumsum(np.exp(x[:i]))[::-1]; mid=np.cumsum(np.exp(x[i:])) if d-i-2>0 else np.array([])
    f=lambda L:np.concatenate([low,[0.],mid,[L]]); h=C if where=='C' else S
    b=mid[-1] if len(mid) else 0.
    if h(f(b),i)<=0: return -1.,None
    a=f(brentq(lambda L:h(f(L),i),b,b+12)); p,q=dA(a,i,s,share(a)),dA(a,i,s,share(-a)); return q/p,a
for i in range(1,d-1):
    for where,s in (('C',0.),('S',1.),('S',0.),('S',.5)):
        bst=(-9,None); n=0; te=time.time()
        while time.time()-te<(9 if d==3 else 6):
            r=minimize(lambda x:-ev(x,i,s,where)[0],rng.uniform(-2.5,1.8,d-2),method='Nelder-Mead',options=dict(maxiter=150)); n+=1
            v,a=ev(r.x,i,s,where)
            if v>bst[0]: bst=(v,a)
        v,a=bst; print(f'd={d} axis={i+1} on {where}_i=0, derivative of A_i({s}): max N/P={v:.6f} threshold rho={1/v if v>0 else np.inf:.1f} ratios',np.exp(a-a[i]).round(5),'starts',n,flush=True)
