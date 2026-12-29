"""定理 6 の照合（単調性、両端の符号、所属の判定、変形の道）。浮動小数の補助であり、証明ではない。"""
import numpy as np
x_,w_=np.polynomial.legendre.leggauss(120)
ph=(x_+1)*np.pi/4; w=w_*np.pi/4; X=np.sin(ph)**2; W=w*2*np.sin(ph)*np.cos(ph)
def CS(l,i):
    d=len(l); r=np.delete(np.asarray(l,float),i)/l[i]
    P=np.prod(1/np.sqrt(X+np.outer(r*r,1-X)),axis=0)
    return d/2*(W*X**(d/2-1)*P).sum()-1/d, d/2*(W*X**(d-2)*P).sum()-1/(d-1)
def bis(f,a,b,n=60):
    for _ in range(n):
        m=(a+b)/2
        if f(m)>0:a=m
        else:b=m
    return (a+b)/2
rng=np.random.default_rng(6)
for d in (3,4,5,6,8):
    one=lambda T:np.r_[np.ones(d-1),T]
    TS=bis(lambda T:CS(one(T),0)[1],1,60);TC=bis(lambda T:CS(one(T),0)[0],1,60)
    lo,hi=1/TC,1/TS
    shape=lambda a,eta,h:np.r_[a+h*eta,1.]
    def E(a,eta,h):
        l=shape(a,eta,h);return min(CS(l,0)[0],-CS(l,d-2)[1])
    H=lambda a,eta:bis(lambda h:E(a,eta,h),0,hi-a)
    def full(l): 
        v=[CS(l,i) for i in range(d-1)];return all(c>0>s for c,s in v)
    def eta(): return np.r_[0,np.cumsum(rng.dirichlet(np.ones(d-2)))[:-1],1.] if d>3 else np.array([0.,1.])
    mono=ends=0;N=60
    for _ in range(N):
        a=rng.uniform(lo,hi);e=eta();hs=np.linspace(0,hi-a,25)
        v=np.array([(CS(shape(a,e,h),0)[0],CS(shape(a,e,h),d-2)[1]) for h in hs])
        mono+=(np.diff(v[:,0])<0).all() and (np.diff(v[:,1])>0).all()
        ends+=E(a,e,0)>0>E(a,e,hi-a)
    # membership: independent test of all axes on random shapes vs 0<h<H
    agree=mem=0;M=300
    for _ in range(M):
        s=np.sort(rng.uniform(lo*.95,hi*1.03,d-1));l=np.r_[s,1.]
        f=full(l);a=s[0];h=s[-1]-a
        g= lo<a<hi and h<H(a,(s-a)/h)
        agree+=f==g;mem+=f
    ok=0;K=25;cv=0
    for _ in range(K):
        p=[(rng.uniform(lo,hi),eta(),rng.uniform(.02,.98)) for _ in range(2)]
        good=True
        for u in np.linspace(0,1,9):
            a,e,t=[(1-u)*y+u*z for y,z in zip(*p)]
            l=shape(a,e,t*H(a,e));good&=full(l) and full(l/np.prod(l)**(1/d))
        ok+=good
    print(f"d={d} TS={TS:.4f} TC={TC:.4f} monotone {mono}/{N} endsigns {ends}/{N} membership {agree}/{M} (in M_d: {mem}) paths {ok}/{K}",flush=True)
