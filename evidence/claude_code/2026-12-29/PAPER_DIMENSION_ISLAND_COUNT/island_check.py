"""定理 7 の照合：Q_p、α、β、目盛り Φ とその逆、島の数、接し方、角、球へ行く道。
浮動小数の補助であり、証明ではない。設計と監査のコードは使っていない。"""
import numpy as np, itertools, sys
xg,wg=np.polynomial.legendre.leggauss(100); ph=(xg+1)*np.pi/4
def Q(p,r,l):
    """(1+y) = 1/x、x = sin^2 と置いた Q_p(r; l)。長さ 0 も許す。"""
    # 因子 (1+c y)^(-1/2) = sqrt(x)/sqrt(x + c(1-x))。最長の因子から sqrt(x) を取り出して端を滑らかにする
    X=np.sin(ph)**2; W=wg*np.pi/4*2*np.sin(ph)*np.cos(ph); l=np.asarray(l,float); d=len(l); c=(l/r)**2
    f=X**(p-2.)
    for cj in c: f=f*np.sqrt(X/(X+cj*(1-X)))
    return d/2*(W*f).sum()
def root(p,v,l):
    a,b=1e-7*max(l),max(l)
    for _ in range(60):
        m=(a+b)/2
        if Q(p,m,l)<v:a=m
        else:b=m
    return (a+b)/2
def ab(l): d=len(l); return root(1,1/d,l),root(d/2,1/(d-1),l)
def Phi(x):
    a,b=ab(np.r_[x,1.]); return np.interp(x,[0,a,b,1],[0,1,2,3])
def Psi(z,x):
    a,b=ab(np.r_[x,1.]); return np.interp(z,[0,1,2,3],[0,a,b,1])
def inv(z,it=400,tol=1e-12):
    x=np.zeros(len(z)); mono=True
    for t in range(it):
        y=Psi(z,x); mono&=(y>=x-1e-13).all()
        if abs(y-x).max()<tol: break
        x=y
    return y,mono,t+1
# 本文 (11) をそのまま積分する別の道
from scipy.integrate import quad
def CS(l):
    d=len(l); o=[]
    for i in range(d):
        def f(v,s):
            y=(1-v*v)/(v*v); g=(1+y)**(-(d+1)/2)*(1+(1-s)*y)**(d/2-1)
            for j in range(d):
                if j!=i: g/=np.sqrt(1+(l[j]/l[i])**2*y)
            return g*2/v**3
        o.append([d/2*quad(f,1e-9,1,args=(s,),epsabs=1e-11,limit=200)[0]-c for s,c in ((0,1/d),(1,1/(d-1)))])
    return np.array(o)
rng=np.random.default_rng(7)
if __name__=="__main__":
    e=0
    for d in (3,4,5):
        l=np.r_[np.sort(rng.uniform(.05,.95,d-1)),1.]; c=CS(l); e=max([e]+[abs(Q(p,l[i],l)-v-c[i,j]) for i in range(d) for j,(p,v) in enumerate(((1,1/d),(d/2,1/(d-1))))])
    print("(B)：Q_p から出した C、S と (11) の差の最大 %.1e"%e)
    for d in (3,4,5,6):
        n=d-1; N=40; bad=rt=0; mo=True; its=0; hom=mn=0
        for _ in range(N):
            z=np.sort(rng.uniform(0,3,n)); x,m,t=inv(z); mo&=m; its=max(its,t); rt=max(rt,abs(Phi(x)-z).max())
            c=CS(np.r_[x,1.])[:n]; pr=(c[:,0]>0)&(c[:,1]<0); bad+=(pr!=((z>1)&(z<2))).any()
            x0=np.sort(rng.uniform(0,1,n)); rt=max(rt,abs(inv(Phi(x0))[0]-x0).max())
            l=np.r_[x0,1.]; a=np.array(ab(l)); hom=max(hom,abs(np.array(ab(2.7*l))-2.7*a).max()); u=l.copy(); u[rng.integers(d)]*=1.05; mn+=(np.array(ab(u))>a).all()
        zero=np.r_[np.zeros(n),1.]; a0,b0=ab(zero)
        print(f"d={d} 往復の差の最大 {rt:.1e} 対の判定の違い {bad}/{N} 反復は増える {mo} 最大 {its} 回 同次性の差 {hom:.1e} 単調 {mn}/{N} 長さ0の端で 0<α<β<1: {0<a0<b0<1} ({a0:.4f}, {b0:.4f})",flush=True)
    # 島の数：各 R_k の代表点を戻し、(11) で個数と k を数え直す
    for d in (3,4,5):
        n=d-1; r=[]
        for m in range(d):
            ks=set()
            for k in range(n-m+1):
                z=np.r_[np.linspace(.2,.9,k),np.linspace(1.2,1.8,m),np.linspace(2.1,2.8,n-m-k)]; c=CS(np.r_[inv(z)[0],1.])[:n]; pr=(c[:,0]>0)&(c[:,1]<0)
                if pr.sum()==m and (c[:,0]<=0).sum()==k: ks.add(k)
            r.append(len(ks))
        print(f"d={d} 代表点から数えた島の数 m=0..{d-1}: {r}")
    # 接し方 (F)：境目の格子点で、二つの閉包が出会うかを総当たり
    for n in (2,3,4,5):
        g=[.3,.4,.5,.6,.7,1,1.2,1.3,1.4,1.5,1.6,2,2.2,2.3,2.4,2.5,2.6]
        R=[(k,b) for k in range(n+1) for b in range(k,n+1)]
        cl=lambda z,k,b: all(v<=1 for v in z[:k]) and all(1<=v<=2 for v in z[k:b]) and all(v>=2 for v in z[b:])
        meet=set()
        for z in itertools.combinations(g,n):
            i=[r for r in R if cl(z,*r)]; meet|={(p,q) for p in i for q in i}
        F=lambda p,q: abs(p[0]-q[0])<=1 and abs(p[1]-q[1])<=1 and max(p[0],q[0])<=min(p[1],q[1])
        print(f"d={n+1} 条件 (F) の違反", sum(((p,q) in meet)!=F(p,q) for p in R for q in R),"/",len(R)**2)
    x=inv(np.array([1.,2.]))[0]; print("角 (z1,z2)=(1,2) の軸の比 %.7f %.7f"%tuple(x),"C1 %.1e S2 %.1e"%(CS(np.r_[x,1.])[0,0],CS(np.r_[x,1.])[1,1]))
    # 球へ行く道
    for d in (3,4,5):
        z0=np.linspace(1.2,1.8,d-1); s=[]
        for t in np.linspace(0,.999,60):
            c=CS(np.r_[inv(z0+(3-z0)*t)[0],1.])[:-1]; s.append(tuple((np.flatnonzero((c[:,0]>0)&(c[:,1]<0))+1).tolist()))
        print(f"d={d} 球への道で対を持つ軸",[k for k,_ in itertools.groupby(s)],"終点の最短軸 %.4f"%inv(z0+(3-z0)*.999)[0][0])
