"""命題 2 と図 4 の照合。浮動小数の補助であり、証明ではない。引数に図の出力先。"""
import sys
import numpy as np
from scipy.ndimage import label
from scipy.optimize import brentq, fsolve
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
xg,wg=np.polynomial.legendre.leggauss(80); ph=(xg+1)*np.pi/4
X=np.sin(ph)**2; W=wg*np.pi/4*2*np.sin(ph)*np.cos(ph)
def CS(l):
    """l: (..., d) 昇順。(C, S) を (..., d) で返す。x = 1/(1+y) = sin^2 と置いた (11)(12)。"""
    l=np.asarray(l,float); d=l.shape[-1]; C=[];S=[]
    for i in range(d):
        P=np.ones(l.shape[:-1]+(len(X),))
        for j in range(d):
            if j!=i: P=P/np.sqrt(X+(l[...,j]/l[...,i])[...,None]**2*(1-X))
        C.append(d/2*(P*W*X**(d/2-1)).sum(-1)-1/d); S.append(d/2*(P*W*X**(d-2)).sum(-1)-1/(d-1))
    return np.stack(C,-1),np.stack(S,-1)
# --- 図 4：d = 3、(l1/l3, l2/l3)、l1 < l2 < 1
n=900; g=(np.arange(n)+.5)/n
u,b=np.meshgrid(g,g,indexing="ij"); a=u*b; m=np.ones((n,n),bool)  # u = l1/l2, b = l2/l3：対角線 l1 = l2 の階段を避ける
C,S=CS(np.stack([a[m],b[m],np.ones(m.sum())],-1))
num=np.full((n,n),-1); num[m]=((C[:,:2]>0)&(S[:,:2]<0)).sum(-1)
kk=np.full((n,n),-1); pr=(C[:,:2]>0)&(S[:,:2]<0)
kk[m]=np.where(pr.any(-1),np.argmax(pr,-1),(C[:,:2]<=0).sum(-1))
print("d=3 の格子",n,"x",n)
for v,name in ((2,"5 個"),(1,"3 個"),(0,"1 個")):
    ks=sorted(set(kk[num==v].tolist())); print(name,"起こった k",ks,"k ごとの格子点",[int(((num==v)&(kk==t)).sum()) for t in ks],"k ごとの連結成分の数",[label((num==v)&(kk==t))[1] for t in ks])
# 個数が同じで k の違う格子点が隣り合う所（あれば、二つの部分が格子の幅より近い所）
for ax_ in (0,1):
    q=lambda z,e: np.take(z,range(1,n) if e else range(n-1),axis=ax_)
    t=np.argwhere((q(num,0)==q(num,1))&(q(kk,0)!=q(kk,1)))
    print("  k の違う隣りどうし（方向 %d）:"%ax_,[(int(num[r,c])*2+1,round(float(a[r,c]),4),round(float(b[r,c]),4)) for r,c in t])
f=lambda p:(lambda c,s:(c[0],s[1]))(*CS([p[0],p[1],1.]))
p,info,ok,_=fsolve(f,(.25,.38),full_output=True)
c,s=CS([*p,1.]); print("C1 = 0 と S2 = 0 の交点 (l1/l3, l2/l3) =",np.round(p,5),"収束",ok==1,"C",np.round(c,8),"S",np.round(s,8))
for e in (1e-3,1e-4):
    near={}
    for t in np.linspace(0,2*np.pi,72,endpoint=False):
        c,s=CS([p[0]+e*np.cos(t),p[1]+e*np.sin(t),1.]); q=(c[:2]>0)&(s[:2]<0)
        key=(1+2*int(q.sum()),int(np.argmax(q)) if q.any() else int((c[:2]<=0).sum())); near[key]=near.get(key,0)+1
    print("  交点から",e,"の円周の上 (個数, k): 点の数",near)
# 図 4 の黒い線：(a, t) の線分を figures.py と同じ端点で引き、島の中にあるかを見る
def path(x,t):
    A=.1731+(.4142-.1731)*x; E=lambda h:(lambda c,s:min(c[0],-s[1]))(*CS([A,A+h,1.])); h=t*brentq(E,1e-9,.4142-A); return [A,A+h,1.]
c,s=CS([path(x,t) for x,t in zip(np.linspace(.1,.85,40),np.linspace(.8,.35,40))]); print("黒い線の 40 点がすべて 5 個か:",bool(((c[:,:2]>0)&(s[:,:2]<0)).all()))
if len(sys.argv)>1:
    fig,ax=plt.subplots(figsize=(5,5),dpi=130)
    ax.pcolormesh(a,b,num,cmap=plt.get_cmap("YlOrBr",3),vmin=-.5,vmax=2.5,shading="nearest",rasterized=True)
    ax.plot(*p,"k.",ms=5); ax.set_xlabel("l1/l3"); ax.set_ylabel("l2/l3"); ax.set_title("d = 3: 1, 3, 5 points (light to dark)")
    fig.tight_layout(); fig.savefig(sys.argv[1])
# --- (15) と k の実現：d = 3..6
rng=np.random.default_rng(15)
for d in (3,4,5,6):
    N=40000; L=np.sort(np.exp(rng.uniform(np.log(.02),0,(N,d-1))*rng.uniform(0,1,(N,1))),-1); L=np.c_[L,np.ones(N)]
    if d>3:  # 短い軸がそろい、最長軸だけ離れた形も混ぜる
        q=N//2; L[:q,:-1]=np.sort(rng.uniform(.02,.4,(q,1))*np.exp(rng.uniform(0,.8,(q,1))*rng.uniform(-1,0,(q,d-1))),-1)
    C,S=CS(L); C,S=C[:,:-1],S[:,:-1]; pr=(C>0)&(S<0); m=pr.sum(-1)
    k=np.where(m>0,np.argmax(pr,-1),(C<=0).sum(-1)); i=np.arange(1,d)[None]; k_,m_=k[:,None],m[:,None]
    bad=((i<=k_)&~(C<=0))|((i>k_)&(i<=k_+m_)&~pr)|((i>k_+m_)&~(S>=0))
    print("d=%d (15) の違反 %d / %d、起こった k の個数 m=0..%d:"%(d,bad.any(-1).sum(),N,d-1),[len(set(k[m==v])) for v in range(d)],"予想",[d-v for v in range(d)])
# --- m = 0 の構成：短い k 本を小さく、残りをほぼ等しく
for d in (3,4,5,6):
    r=[]
    for k in range(d):
        l=np.r_[1e-3*(1+1e-3*np.arange(k)),1+1e-3*np.arange(d-k)]; C,S=CS(l); C,S=C[:-1],S[:-1]
        r.append((int(((C>0)&(S<0)).sum()),int((C<=0).sum())))
    print("d=%d m=0 の構成 (m, k):"%d,r)
# --- d = 2
t=np.array([.05,.2,.33,.3334,.5,.9,.999]); C,S=CS(np.stack([t,1+0*t],-1)); print("d=2 l1/l2",t,"個数",1+2*((C[:,0]>0)&(S[:,0]<0)))
