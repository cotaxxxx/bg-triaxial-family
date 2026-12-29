"""草稿 v0.2 の図・表・式(5)・必要条件・漸近の照合。浮動小数の補助であり、証明ではない。"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'LOG_COST_DIMENSION_CHECK'))
sys.dont_write_bytecode=True
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from check_design import G,CS
from definition import Def
print("図1,3")
for l in ((.5,1),(.95,1,4),(.94,1,1.07,6.5),(.93,.98,1.03,1.08,10)):
    a=CS(l); d=len(l)
    print(l,[ (i+1,round(float(np.sqrt(brentq(lambda s:G(l,i,s),1e-9,1-1e-9))),4)) if a[i,0]>0>a[i,1] else (i+1,None) for i in range(d)], "A0",np.round(a[:,0]+1/d,3),"A1",np.round(a[:,1]+1/(d-1),3))
def A(d,T,e):   # y=z/(1-z)  e=0: s=0, e=1: s=1
    p = 1.5+(d-2)/2 if e==0 else d-.5
    f=lambda u: 2*u*np.exp(-p*np.log1p(u*u))/np.sqrt(1+T*T*u*u)
    m=1/np.sqrt(d); return d/2*sum(quad(f,a,b,epsabs=0,epsrel=1e-11,limit=500)[0] for a,b in ((0,1/T),(1/T,max(m,2/T)),(max(m,2/T),30*m+2/T),(30*m+2/T,np.inf)))
print("第7節の表と漸近")
for d in (2,3,4,5,6,7,8,30,100,1000,10000,100000):
    TS=1 if d==2 else brentq(lambda T:A(d,T,1)-1/(d-1),1,10*d**1.5); TC=brentq(lambda T:A(d,T,0)-1/d,1,10*d**1.5)
    print(d,"TS %.4f TC %.4f"%(TS,TC)," TS/d^1.5 %.4f TC/d^1.5 %.4f"%(TS/d**1.5,TC/d**1.5))
print("極限の予想", np.sqrt(np.pi)/2, np.sqrt(np.pi/2))
# (5) と定義の F
for l in ((.7,1,1.6),(.8,1,1.2,1.7)):
    l=np.array(l); d=len(l); D=Def(l,24,50); rng=np.random.default_rng(0); q=rng.normal(size=d); q*=.6/np.linalg.norm(q)
    def f(t):
        P=np.prod(1+t*l*l)**-.5; x=np.sum(t*l*l/(1+t*l*l)*q*q); return (1-(1-x)**(d/2))*P/t
    I=quad(f,0,1)[0]+quad(f,1,np.inf)[0]; k=1-D.X@q
    print("(5) 差",D.F(q)-D.F(0*q)-(I/2-D.W@(k*np.log(k))))
# (i) の短い組が二本以上: A(0) -> 0 ?
print("eps->0, d=5 短い組3本:",[round(CS((e,e,e,1,1))[0,0],4) for e in (.5,.1,.01,.001)])
# 必要条件の検査
rng=np.random.default_rng(2); n=b=0
TS={d:brentq(lambda T:A(d,T,1)-1/(d-1),1,60) for d in (3,4,5)}; TC={d:brentq(lambda T:A(d,T,0)-1/d,1,60) for d in (3,4,5)}
for _ in range(1500):
    d=rng.integers(3,6); l=np.sort(np.r_[np.exp(rng.uniform(-.25,.25,d-1)),np.exp(rng.uniform(1,2.8))]); a=CS(l)
    if a[0,0]>0 and a[d-2,1]<0: n+=1; b+= not(l[-1]/l[-2]>TS[d] and l[-1]/l[0]<TC[d])
print("2d-1 個の形",n,"必要条件の違反",b)
