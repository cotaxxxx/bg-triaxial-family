"""Theorem 5: one Psi (one lambda, one eps) and one metric; (a) and (b); full paths, both time directions."""
import sys
from core_v09 import *
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
d=int(sys.argv[1]); i=int(sys.argv[2])-1; lam,eps=12.,.01
lo=np.linspace(-.9,-.35,i) if i>1 else np.array([-.6]); hi=np.linspace(.15,.5,d-i-2) if d-i-2>0 else np.array([])
mk=lambda x:(lambda a:a-a.mean())(np.concatenate([lo,[0.],hi,[x]]))
top=(hi[-1] if len(hi) else 0)+1e-3
gh=lambda a:psi(a,lam)+eps*g(a)
shapes={}
for nm,f in (('S',S),('C',C)):
    shapes[nm]=mk(brentq(lambda x:f(mk(x),i),top,9))
print(f'd={d} axis={i+1} lambda={lam} eps={eps}')
for nm,s in (('S',1),('C',0)):
    a=shapes[nm]; v=gh(a); G=g(a)
    E=np.outer(v,v)/(G@v)+np.eye(d)-np.outer(G,G)/(G@G); P=np.eye(d)-1/d
    print(f' {nm}_i=0 shape ratios',np.exp(a-a[0]).round(4),'min gap',np.diff(a).min().round(3))
    print('   Phi flow d/dt',dA(a,i,s,G),' Psi flow d/dt',dA(a,i,s,v),' |E g-ghat|',np.abs(E@G-v).max(),' min eig E on H',np.sort(np.linalg.eigvalsh(P@E@P))[1])
def path(a,Tb,Tf,vf):
    out=[]
    for sg,Te in ((-1,Tb),(1,Tf)):
        sol=solve_ivp(lambda t,x:-sg*vf(x),(0,Te),a,method='LSODA',rtol=1e-8,atol=1e-10,dense_output=True)
        ts=np.concatenate([np.linspace(0,min(4,Te),160,endpoint=False),np.linspace(min(4,Te),Te,160)])
        rows=[(sg*t,C(sol.sol(t),i),S(sol.sol(t),i),np.diff(sol.sol(t)).min()) for t in ts]
        out+=rows[::-1] if sg<0 else rows[1:]
    return np.array(out)
for nm in ('S','C'):
    R=path(shapes[nm],260,60,gh); ev=[]
    for c,l in ((1,'C'),(2,'S')):
        z=R[:,c].copy(); z[np.abs(z)<1e-9]=0; idx=np.nonzero(z)[0]
        for p,q in zip(idx[:-1],idx[1:]):
            if z[p]*z[q]<0: ev.append((round(float((R[p,0]+R[q,0])/2),2),l+('+' if z[q]>0 else '-')))
    b=R[R[:,0]<=0]
    print(f' path through {nm}_i=0 at time 0: events',sorted(ev),'| start C,S',R[0,1:3].round(3),'| max S_i for t<=0',b[:,2].max().round(5),'bound 1/d-1/(d-1)=',round(1/d-1/(d-1),5))
