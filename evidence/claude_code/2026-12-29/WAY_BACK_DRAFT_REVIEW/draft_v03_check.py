"""草稿 v0.3 の命題 2 と定理 6 の照合。浮動小数の補助で、証明ではない。
    python3 draft_v03_check.py prop2 | path | 3 | 4 | 5 | 7      （数字は次元。NumPy と SciPy が要る）"""
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from core_v03 import A, pi, g, C, S, dA, Y, DY
def g_rho(a, rho):
    l=np.exp(a); d=len(a); return pi(l)-rho*pi(1/l)-(1-rho)/d
def Bfun(s):                       # d = 3 の閉じた形
    r=np.sqrt(s); return .5*(1/s-(1-s)/s*np.arctanh(r)/r)
def prop2():
    f=lambda R:A(1,1,np.array([1/6,1,R]))-.5
    R=brentq(f,1,5); a=np.log([1/6,1,R]); a-=a.mean(); G=g(a)
    print("命題2 R*=%.6f pi2=%.6f (>1/6) pibar2=%.6f (<1/7) da2=%.6f (<-1/42=%.6f)"%(R,pi(np.exp(a))[1],pi(np.exp(-a))[1],-G[1],-1/42))
    s=solve_ivp(lambda t,a:-g(a),(0,-.5),a,rtol=1e-10,atol=1e-12,dense_output=True)
    def dist(t):
        b=s.sol(t); q=brentq(lambda q:A(1,q,np.exp(b))-Bfun(q),1e-6,1-1e-13,xtol=1e-15); return q,np.exp(b[1])*np.sqrt(q),b
    def slope(t):                  # d/dt log(距離) = da2 + s'/(2s)
        q,_,b=dist(t); r=np.sqrt(q)
        dB=(Bfun(q*(1+1e-7*(1-q)))-Bfun(q*(1-1e-7*(1-q))))/(2e-7*q*(1-q)) if 1-q>1e-6 else np.nan
        h=1e-5; dAs=(A(1,q+h*(1-q),np.exp(b))-A(1,q-h*(1-q),np.exp(b)))/(2*h*(1-q))
        return -g(b)[1]+dA(1,q,b)/(dB-dAs)/(2*q)
    for t in(-.5,-.2,-.1,-.05,-.02,-.01,-.005,-.002,-.001):
        q,D,_=dist(t); print("  t=%.3f 割合=%.6f 距離=%.7f 対数微分=%+.4f"%(t,np.sqrt(q),D,slope(t)),flush=True)
    print("  t=0 割合=1 距離=%.7f"%np.exp(a[1]))
def thm6(d,seed,n=5000):
    rng=np.random.default_rng(seed); cnt=0; viol={r:0 for r in(0,.5,1,121/120,36/35)}; ratio=np.inf; arg=None; lam=0; gain=9
    for _ in range(n):
        a=rng.normal(size=d)*rng.choice([.3,1,2,3]); a.sort(); a-=a.mean(); l=np.exp(a); P=pi(l); Q=pi(1/l)
        for i in range(d-1):
            if A(i,1,l)>1/(d-1): continue
            for s in(0,.5,1):
                r2=(l/l[i])**2; p=np.ones_like(Y)
                for j in range(d):
                    if j!=i: p=p/np.sqrt(1+r2[j]*Y)
                N=DY*(1+Y)**(-(d+1)/2)*(1+(1-s)*Y)**(d/2-1)*p
                W=np.array([np.sum(N*r2[j]*Y/(1+r2[j]*Y)) for j in range(d)]); w=W/W[i]
                ga=np.sum(w*(P-P[i])); net=np.sum(w*(Q-Q[i])); L=np.sum((w*(Q-Q[i]))[r2<1])
                cnt+=1; lam=max(lam,L); gain=min(gain,ga)
                for r in viol: viol[r]+= ga-r*net<=0
                if net>0 and ga/net<ratio: ratio=ga/net; arg=np.round(a-a[i],3)
    print("定理6 d=%d 件数=%d 違反=%s 得の最小=%.4f 損の最大=%.4f 得/逆数側 の最小=%.4f at %s"%(d,cnt,{round(k,4):int(v) for k,v in viol.items()},gain,lam,ratio,arg))
def path():
    for d in(3,4,5):
        a=np.zeros(d);a[0]=-2;a[-1]=2
        print("道の違い d=%d"%d,"rho=1:",np.round(g_rho(a,1),6),"rho=0:",np.round(g_rho(a,0),6))
    for rho in(0,121/120):
        a=np.log([1,1.4,60.]);a-=a.mean();s=solve_ivp(lambda t,a:-g_rho(a,rho),(0,14),a,rtol=1e-8,atol=1e-10,dense_output=True)
        ts=np.linspace(0,14,701)
        print("流れ rho=%.4f"%rho,{n+str(i+1):[round(ts[k],2) for k in np.where(np.diff(np.sign([f(i,s.sol(t)) for t in ts])))[0]] for i in(0,1) for n,f in(("C",C),("S",S))},"終点",np.round(s.y[:,-1],5))
    r=np.linspace(0,1,200001); q=3*r*(1-r*r)/(2+r); print("max 3r(1-r^2)/(2+r)=%.6f <5/11=%.6f<11/24=%.6f"%(q.max(),5/11,11/24),"d=3 max=%.6f<3/8"%(q/(1+r*r)).max())
if __name__=="__main__":
    m=sys.argv[1]
    if m=="prop2": prop2()
    elif m=="path": path()
    else: thm6(int(m),int(m))
