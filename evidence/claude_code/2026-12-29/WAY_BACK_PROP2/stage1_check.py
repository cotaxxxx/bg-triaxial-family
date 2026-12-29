"""Stage 1.  d=3.  Shares by Carlson R_D (not by the integrals used before):
 pibar_i = (l1 l2 l3/3) R_D(l_j^2,l_k^2,l_i^2);  pi_i = same with l -> 1/l.   B in closed form.  A_2(s) by Gauss-Legendre in v, t=1/(1+y)=v^2."""
import sys, numpy as np
from scipy.special import elliprd
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2])
def pb(a):
    L=np.exp(2*a); P=np.exp(a.sum()); return np.array([P/3*elliprd(L[(i+1)%3],L[(i+2)%3],L[i]) for i in range(3)])
def g(a): return pb(-a)-pb(a)
x,w=np.polynomial.legendre.leggauss(40); e=np.concatenate([[0],np.geomspace(1e-9,1,28)])
V=np.concatenate([(q-p)/2*x+(p+q)/2 for p,q in zip(e[:-1],e[1:])]); Wt=np.concatenate([(q-p)/2*w for p,q in zip(e[:-1],e[1:])])
t=V*V; u=1-t
def A2(a,s): # (3/2) int t^{1/2}(1-s u)^{1/2} prod (t+r^2 u)^{-1/2} dt
    r1,r3=np.exp(2*(a[0]-a[1])),np.exp(2*(a[2]-a[1])); return 1.5*(Wt*2*V*V*np.sqrt(t+(1-s)*u)/np.sqrt((t+r1*u)*(t+r3*u))).sum()
def B(m): # m=1-s
    s=1-m; q=np.sqrt(s)
    if s<1e-3: return 1/3+s/15*1.0+s*s/35
    return .5*(1/s-m/s*(np.log((1+q)**2/m)/2)/q)
def m2(a):  # 1-s_2, solved in log(1-s)
    f=lambda z:A2(a,-np.expm1(z))-B(np.exp(z))
    return np.exp(brentq(f,-600,-1e-9,xtol=1e-13,rtol=1e-14))
def rate(a,m): # (log X)' = a_2' + s_2'/(2 s_2) at shape a when 1-s_2=m, with s_2' = dA_2/dt / (B' - dA_2/ds)
    s=1-m; r1,r3=np.exp(2*(a[0]-a[1])),np.exp(2*(a[2]-a[1])); G=g(a); N=np.sqrt(t+m*u)/np.sqrt((t+r1*u)*(t+r3*u))*2*V*V*Wt*1.5
    At=(N*(r1*u/(t+r1*u)*(G[0]-G[1])+r3*u/(t+r3*u)*(G[2]-G[1]))).sum(); As=-(N*u/(2*(t+m*u))).sum()
    q=np.sqrt(s); at=(np.log((1+q)**2/m)/2)/q            # artanh(q)/q
    Bs=.5*(-1/s**2+at/s**2-m/s*((1/m-at)/(2*s)))         # derivative of B in closed form
    return -G[1]+At/(Bs-As)/(2*s)
# (i) pointwise sign of g_2 on random shapes of any order
bad=0; mn=9
for _ in range(4000):
    a=rng.normal(size=3)*rng.choice([.05,.5,2,4]); a-=a.mean(); z=g(a)[1]; bad+= z*a[1]<=0; mn=min(mn,z/a[1])
print('shapes 4000: sign(g_2)!=sign(a_2):',bad,' min g_2/a_2',mn)
# (ii) paths
viol=0; sg=0; up=dn=0; ex=[]; late=[]; chk=0
for _ in range(n):
    b=rng.choice([-1,1])*rng.uniform(.03,.9); h=rng.uniform(1.6*abs(b)+.05,1.6*abs(b)+4); a=np.array([-h-b/2,b,h-b/2])
    f=lambda T,y:-g(y)
    # go back until C_2<0, then forward until S_2>0
    C=lambda T,y:A2(y,0.)-1/3; S=lambda T,y:A2(y,1.)-.5
    if C(0,a)>0:
        C.terminal=True; q=solve_ivp(lambda T,y:g(y),(0,400),a,events=C,rtol=1e-10,atol=1e-12); a=q.y_events[0][0]
    S.terminal=True; C.terminal=False
    q=solve_ivp(f,(0,400),a,events=[C,S],rtol=1e-10,atol=1e-12,dense_output=True)
    t0=q.t_events[0][0] if len(q.t_events[0]) else 0.; T=q.t_events[1][0]
    ts=np.concatenate([np.linspace(t0+1e-3*(T-t0),T-.02*(T-t0),60),T-(T-t0)*np.geomspace(.02,1e-6,40)[1:]])
    Y=q.sol(ts); sg+= (np.sign(Y[1])!=np.sign(b)).any(); m=np.array([m2(y) for y in Y.T]); lX=Y[1]+.5*np.log1p(-m); d=np.diff(lX)
    if (np.diff(m)>=0).any(): print('s_2 not increasing',a)
    if b<0: up+=1; viol+=(d<=0).any()
    else:
        dn+=1; k=np.argmax(lX); aT=q.y_events[1][0]; chk=max(chk,abs(rate(Y[:,-5],m[-5])-(lX[-4]-lX[-6])/(ts[-4]-ts[-6])))
        if d[-1]<0: ex.append((Y[1,-1],m[k],(T-ts[k])))
        else:  # maximum closer to T than the grid: use the exact rate at the exit shape for 1-s_2 down to 1e-300
            M=np.geomspace(1e-300,1e-6,3000); R=np.array([rate(aT,z) for z in M]); j=np.nonzero(R<0)[0]; ok=len(j) and R[0]<0 and (R[:j[-1]+1]<0).all()
            viol+=not ok; late.append((aT[1],M[j[-1]] if len(j) else np.nan,R[0],ok))
print('paths',n,'a_2 changed sign:',sg,'| negative:',up,'positive:',dn,'claim violated:',viol)
ex.sort(); print('positive case: a_2(T), 1-s_2 at the maximum of X, T - time of the maximum'); [print('  %.4f  %.2e  %.2e'%z) for z in ex[::max(1,len(ex)//8)]]
print('rate formula vs differences of log X, worst:',chk)
print('maximum closer to T than the time grid (all have a_2>0): a_2(T), 1-s_2 at the maximum, rate at 1-s_2=1e-300, decreasing from there on')
for z in late: print('  %.4f  %.2e  %.3e  %s'%z)
