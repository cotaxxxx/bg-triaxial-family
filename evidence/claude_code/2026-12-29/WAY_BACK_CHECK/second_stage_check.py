"""第二段：設計（86f4104 の DESIGN.md）の式と主張の照合。浮動小数の補助であり、証明ではない。
使い方: python3 second_stage_check.py ineq|words3|words4|words5|rules"""
import numpy as np, sys, itertools
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq, fsolve
h=.4
def PS(a):
    """a: (N,d)。p_i = A_i(0)/d と A_i(1) を、共通の u の台形則で返す（設計の (1) と同じ形）。"""
    a=np.atleast_2d(a); d=a.shape[1]; lo=-2*a.max()-34; hi=-2*a.min()+44
    U=np.arange(lo,hi,h)[None,None]; L=np.logaddexp(0,2*a[:,:,None]+U); T=-.5*L.sum(1,keepdims=True)+2*a[:,:,None]+U-L
    return .5*h*np.exp(T).sum(2), d/2*h*np.exp(T-(d/2-1)*L).sum(2)
def g(a): return PS(a)[0]-PS(-np.atleast_2d(a))[0]
def flow(a0,f=g,dt=.1,T=60.,stop=True):
    a=np.atleast_2d(a0).astype(float); d=a.shape[1]; ts=[0.]; out=[a]
    while abs(ts[-1])<T:
        k1=f(a);k2=f(a-dt/2*k1);k3=f(a-dt/2*k2);k4=f(a-dt*k3); a=a-dt/6*(k1+2*k2+2*k3+k4); ts.append(ts[-1]+dt); out.append(a)
        if stop and len(ts)%10==0 and (PS(a)[1][:,0]>1/(d-1)+.02).all(): break
    return np.array(ts),np.array(out)
def events(ts,out):
    """各標本の (b_j, e_j)（長い方から）。零点が一度でなければ None。"""
    d=out.shape[2]; q=[PS(a) for a in out]; C=np.array([d*x[0]-1/d for x in q]); S=np.array([x[1]-1/(d-1) for x in q]); R=[]
    for n in range(out.shape[1]):
        r=[]
        for F in (C,S):
            r.append([CubicSpline(ts,F[:,n,i]).roots(extrapolate=False) for i in range(d-2,-1,-1)])
        ok=all(len(z)==1 for v in r for z in v); R.append(tuple(np.array([z[0] for z in v]) for v in r) if ok else None)
    return R
def start(x):  # 隣り合う対数差（長い方から）→ a（短い順、和 0）
    x=np.atleast_2d(x); a=np.concatenate([np.zeros((len(x),1)),-np.cumsum(x,1)],1)[:,::-1]; return a-a.mean(1,keepdims=True)
def word(b,e,tol=1e-6):
    ev=sorted([(t,"b") for t in b]+[(t,"e") for t in e]); w="";i=0
    while i<len(ev):
        if i+1<len(ev) and ev[i+1][0]-ev[i][0]<tol: w+="*"; i+=2
        else: w+={"b":"(","e":")"}[ev[i][1]]; i+=1
    return w
def words(n,co=True):  # '*' は退出と誕生の同時
    def go(s,hh,w):
        if w==0 and hh==0: yield s; return
        if w: yield from go(s+"(",hh+1,w-1)
        if hh: yield from go(s+")",hh-1,w)
        if co and hh and w: yield from go(s+"*",hh,w-1)
    return list(go("",0,n))
def target(w):  # 語 → 各 b_j の (h, 同時か)
    r=[];h_=0
    for c in w:
        if c==")": h_+=1
        elif c=="*": h_+=1; r.append((h_,True))
        else: r.append((h_,False))
    return r
mode=sys.argv[1]; rng=np.random.default_rng(3)
if mode=="ineq":
    import core
    for d in (3,4,5,6,8):
        m4=m6=mst=m7=99; mxN=0; cnt=0; b7=.7 if d==3 else 13/24
        for _ in range(4000):
            a=np.sort(rng.normal(size=d)*rng.choice([.3,.8,1.5,3])); a-=a.mean()
            p,A1=(v[0] for v in PS(a)); q=PS(-a)[0][0]; G=p-q
            for i in range(d-1):
                if A1[i]>1/(d-1): continue
                cnt+=1; m4=min(m4,b7-d*p[i]); r=np.exp(a-a[i])
                for s in (0.,.5,1.):
                    y=np.exp(np.arange(-40,44,.4)); lw=np.log1p(np.outer(r**2,y)).sum(0)
                    K=np.exp(np.log(y)-np.log1p(y)+(d/2-1)*np.log1p(-s*y/(1+y))-.5*lw); k=(r**2)[:,None]*y/(1+(r**2)[:,None]*y); W=(K*k).sum(1); w=W/W[i]
                    D=(w*(G-G[i])).sum(); mst=min(mst,D); o=np.arange(d)!=i; m6=min(m6,(np.sign(r-1)*(w-3*r/(2+r)))[o].min())
                    m7=min(m7,(w*(p-p[i])).sum()-(1-d*p[i])); sh=r<1; mxN=max(mxN,(w*(q-q[i]))[sh].sum())
        print(f"d={d} S_i<=0 の組 {cnt}: (4) の余り {m4:.4f} (6) の余り {m6:.1e} (7) の余り {m7:.1e} N の最大 {mxN:.4f} (*) の和の最小 {mst:.4f}",flush=True)
    r=np.linspace(0,1,100001); print("短い軸の関数の最大 d>=4: %.5f < 11/24=%.5f ; d=3: %.5f < .375"%((3*r*(1-r*r)/(2+r)).max(),11/24,(3*r*(1-r*r)/(2+r)/(1+r*r)).max()))
    J=lambda b,p:np.mean([((1-v)*(1+(1-2*p)*v))**b for v in (np.arange(20000)+.5)/20000])
    print("(4) の c J_b(p0)(d-1) > 1:",[round((.7 if d==3 else 13/24)*J(d/2-1,(.7 if d==3 else 13/24)/d)*(d-1),4) for d in (3,4,5,6,8,20,100)])
    a=np.array([[-.02,.004,.016]]); print("球の近く dC/dt",((PS(a-1e-4*g(a))[0]-PS(a)[0])*3/1e-4)[0].round(5),"(C_2 は減る)")
    for d in (3,4,6): v=rng.normal(size=d); v-=v.mean(); print(f"d={d} 原点での g/a",(g(1e-3*v)[0]/(1e-3*v)).round(5)[0],"4/(d+2)=%.5f"%(4/(d+2)))
    ts,o=flow([[-1.,1.]],T=5,stop=False); D=o[:,0,1]-o[:,0,0]; print("d=2 厳密解との差 %.1e"%abs(np.sinh(D/2)-np.exp(-ts)*np.sinh(1)).max())
    N=lambda r,w:1 if w==0 else N(r+1,w-1)+(N(r-1,w)+N(r,w-1) if r else 0)
    from math import comb
    def pre(r,w,co):
        if w==0 and r==0: return [""]
        L=[]
        if w: L+=pre(r+1,w-1,co)
        if r: L+=pre(r-1,w,co)
        if co and r and w: L+=pre(r,w-1,co)
        return L
    print("数え上げの違反",sum(len(pre(r,w,0))!=comb(2*w+r,w)-(comb(2*w+r,w-1) if w else 0) or len(pre(r,w,1))!=N(r,w) for r in range(5) for w in range(5)),"同時なし",[len(pre(0,n,0)) for n in range(1,6)],"同時あり",[len(pre(0,n,1)) for n in range(1,6)])
if mode in("words3","words4","word5"):
    n=int(mode[-1])-1; K=3.3 if n==4 else 3.                # e^K > d^2-1 で全て誕生前
    for w in (words(n) if n<4 else ["()()(())"]):
        tg=target(w)
        def f(x):
            x=np.abs(np.r_[K,x]); r=events(*flow(start(x)))[0]; b,e=r; E=np.r_[0,e]; o=[]
            for j in range(2,n+1):
                h_,c=tg[j-1]; bb=b[j-2]
                T=max(bb,E[h_]) if c else (max(bb,E[h_])+max(bb,E[h_+1]))/2 if h_<j-1 else E[j-1]+1
                o.append(b[j-1]-T)
            return np.array(o)
        ini=np.array([1.+2.5*tg[j][0] for j in range(1,n)]); x,_,ok,_=fsolve(f,ini,full_output=True,xtol=1e-9); x=np.abs(x)
        b,e=events(*flow(start(np.r_[K,x])))[0]; print(mode[-1],w,"実現" if word(b,e)==w else "不一致 "+word(b,e),"初期差",np.r_[K,x].round(4),"b",b.round(3),"e",e.round(3),flush=True)
if mode=="words5":
    for K in (3.,3.3):
        seen={}; bad=born=tot=0
        for _ in range(7):
            x=np.c_[np.full(60,K),np.exp(rng.uniform(np.log(.1),np.log(9),(60,3)))]; a=start(x); ts,o=flow(a,T=70); c0=5*PS(a)[0]-1/5
            for m,(xx,r) in enumerate(zip(x,events(ts,o))):
                tot+=1
                if (c0[m,:4]>=0).any(): born+=1; continue
                if r is None: bad+=1; continue
                seen.setdefault(word(*r),xx.round(2))
        print(f"d=5 K={K} 標本 {tot} 初めから C_i>=0 の軸があるもの {born} 残りで零点が一度でないもの {bad} 現れた語 {len(seen)} / 14 残り {set(words(4,False))-set(seen)}",flush=True)
    for k,v in seen.items(): print(" ",k,v)
if mode=="rules":
    def S2(a): return PS(a)[1][:,1]-.5
    a2=brentq(lambda z:S2(np.array([[-1.,0,z]]))[0],.1,4); a0=np.array([[-1.,0,a2]]); a0-=a0.mean()
    def mk(lam,eps):
        def v(a): w=np.exp(-lam*(a-a.min(1,keepdims=True))); return 1/3-w/w.sum(1,keepdims=True)
        return lambda a:v(a)+eps*g(a)
    def rate(f): return (S2(a0-1e-5*f(a0))-S2(a0+1e-5*f(a0)))[0]/2e-5
    lam,eps=6.,.05; H=mk(lam,eps); print("S_2=0 の形",a0.round(4),"dS_2/dt 元の流れ %.4f 替えた流れ %.4f"%(rate(g),rate(H)))
    def metric(a):
        G=g(a);hh=H(a); s=np.sort(a,1); r=np.linalg.norm(s-a0,axis=1)/.12; c=np.where(r<1,np.exp(1-1/np.maximum(1-r*r,1e-12)),0.)[:,None]; return (1-c)*G+c*hh
    for nm,f in (("ポテンシャル",H),("計量",metric)):
        t1,o1=flow(a0,f,dt=.02,T=12,stop=False); t2,o2=flow(a0,lambda a:-f(a),dt=.02,T=60,stop=False); t=np.r_[-t2[:0:-1],t1]; o=np.r_[o2[:0:-1],o1]
        q=[PS(a) for a in o]; C=np.array([3*x[0][0,1]-1/3 for x in q]); S=np.array([x[1][0,1]-.5 for x in q]); zs=CubicSpline(t,S); zc=CubicSpline(t,C)
        print(nm,"C_2=0",[(round(z,3),"+" if zc(z,1)>0 else "-") for z in zc.roots(extrapolate=False)],"S_2=0",[(round(z,3),"+" if zs(z,1)>0 else "-") for z in zs.roots(extrapolate=False)],"軸幅は減る",bool((np.diff(o[:,0,2]-o[:,0,0])<0).all()),flush=True)
