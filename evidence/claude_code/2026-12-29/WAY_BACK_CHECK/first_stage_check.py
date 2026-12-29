"""第一段：ANSWER_BEFORE_OPENING.md の、残った不等式の点検。浮動小数の補助であり、証明ではない。
使い方: python3 first_stage_check.py 乱数の種"""
from core import *
import sys
from scipy.optimize import brentq, minimize
rng=np.random.default_rng(int(sys.argv[1]))
def shape(th,d,i,p,c):
    s=np.exp(np.clip(th[:i],-8,3)); g=np.exp(np.clip(th[i:],-8,3)); g=g/g.max(); mk=lambda r:np.r_[-s,0.,r*g]; f=lambda r:A(mk(r),i,p)-c
    hi=1.
    while f(hi)>0:
        hi*=1.6
        if hi>18: return None
    return mk(brentq(f,0,hi,xtol=1e-11))
def q(a,i,p,d,kind):
    D,k,_,v=dA(a,i,p); L=k[i+1:]; n=d-1-i; m=(L-k[i]).sum()/k[i]
    if kind=="sign": return D/k[i]
    if kind=="id":   return -abs(2*A(a,i,p)-2*p*k[i]-k.sum())      # 部分積分の等式
    if kind=="low":  return (D-d*k[i]*v[i])/k[i]                   # A' >= d K_ii v_i
    if kind=="C":    return m*(d-1)/n                              # > 1 なら C は済む
    if kind=="A0":   return -A(a,i,1.)                             # S: d>=4 で A_i(0) < 1/2
    if kind=="S":    return m/n                                    # >= 1 なら S (d>=4) は済む
for d in (3,4,5,6,8):
    for nm,p,c in (("C",1.,1/d),("S",d/2,1/(d-1))):
        for i in range(1,d-1):
            R=[shape(rng.normal(size=d-1)*1.5,d,i,p,c) for _ in range(40)]; R=[a for a in R if a is not None]
            o=[f"{t} {min(q(a,i,p,d,t) for a in R):.3g}" for t in ("sign","id","low")]
            for t in (("C",) if nm=="C" else ("A0","S")):
                b=min((minimize(lambda th:(lambda a:9. if a is None else q(a,i,p,d,t))(shape(th,d,i,p,c)),rng.normal(size=d-1),method="Nelder-Mead",options=dict(maxiter=60*(d-1))).fun) for _ in range(2))
                o.append(f"inf[{t}] {b:.4f}")
            print(f"d={d} {nm}_{i+1}=0 ({len(R)} 形)"," ".join(o),flush=True)
if sys.argv[1]=="0":                                              # d = 3 は一変数の曲線
    for nm,p,c in (("C",1.,1/3),("S",1.5,.5)):
        r=[]
        for x in np.r_[0,np.geomspace(1e-3,40,300)]:
            z=brentq(lambda z:A([-x,0,z],1,p)-c,0,20,xtol=1e-13); D,k,_,v=dA([-x,0,z],1,p); r.append((D,D/k[1],x,z))
        r=np.array(r); print(f"d=3 {nm}_2=0 の曲線 A' の最小 {r[:,0].min():.5f} A'/K_ii の最小 {r[:,1].min():.5f} (x={r[r[:,1].argmin(),2]:.3g}) z の範囲 {r[:,3].min():.4f}..{r[:,3].max():.4f}")
