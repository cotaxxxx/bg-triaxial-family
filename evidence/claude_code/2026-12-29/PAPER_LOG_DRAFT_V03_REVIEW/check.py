"""草稿 v0.3 の式 (1)-(14) と三つの例の検算。左辺はどれも定義 F=<k(-log cos θ)> から作る。"""
import numpy as np
from fractions import Fraction as Q
R=np.random.default_rng(3); gl,gw=np.polynomial.legendre.leggauss(300); T=(gl+1)/2; TW=gw/2
def root(f,a,b):
    fa=f(a)
    for _ in range(80):
        m=(a+b)/2; a,b=(m,b) if f(m)*fa>0 else (a,m)
    return a
# ---- 平面（第 3 節）
def F2(l,q,N=6000):
    p=(np.arange(N)+.5)*2*np.pi/N; x=np.stack([np.cos(p),np.sin(p)],1); L=np.array(l); k=1-x@q
    return -(k*np.log(k/np.linalg.norm(L*(x-q),axis=1)/np.linalg.norm(x/L,axis=1))).mean()
def D2(r): e=np.sqrt(1-r*r); return 1-e+np.log((1+e)/2)
def F3(l,q): a,b=l; return np.log((a+b)**2/4/a/b)+(a*q[0]**2+b*q[1]**2)/(a+b)-D2(np.hypot(*q))
def U2(l,q,N=2000):                 # 面積の平均を q 中心の極座標で直接
    p=(np.arange(N)+.5)*2*np.pi/N; n=np.stack([np.cos(p),np.sin(p)],1); v=n@q; Rr=v+np.sqrt(1-q@q+v*v)
    return (Rr**2*(np.log(Rr*np.linalg.norm(n*np.array(l),axis=1))-.5)).mean()
e3=e4=eD=0
for _ in range(40):
    l=np.exp(R.uniform(-1.2,1.2,2)); q=R.normal(size=2); q*=R.uniform(0,.97)/np.linalg.norm(q); r=np.hypot(*q); a,b=l
    e3=max(e3,abs(F2(l,q)-F3(l,q))); e4=max(e4,abs(U2(l,q)-((a*q[0]**2+b*q[1]**2)/(a+b)+np.log((a+b)/2)-.5)))
    p=(np.arange(6000)+.5)*2*np.pi/6000; k=1-r*np.cos(p); eD=max(eD,abs((k*np.log(k)).mean()-D2(r)))
print(f'平面：(3) の差 {e3:.1e}、(4) の差 {e4:.1e}、(3) の角括弧=D の差 {eD:.1e}')
def grad2(l,q,h=1e-5): return np.array([(F2(l,q+h*E)-F2(l,q-h*E))/2/h for E in np.eye(2)])
def hess2(l,q,h=2e-4): return np.array([[(F2(l,q+h*(E+G))-F2(l,q+h*(E-G))-F2(l,q-h*(E-G))+F2(l,q-h*(E+G)))/4/h/h for G in np.eye(2)] for E in np.eye(2)])
for t in(.2,1/3,.36,.5,.8,1.):
    l=(t,1.); c=np.round(np.linalg.eigvalsh(hess2(l,np.zeros(2))),4); o=f' t={t:.3f} 中心の固有値 {c}'
    if t==1/3: o+=f'  短軸で F(0.1)-F(0)={F2(l,np.array([.1,0]))-F2(l,np.zeros(2)):.2e}'
    if 1/3<t<1:
        r=np.sqrt(1-((1-t)/2/t)**2); q=np.array([r,0]); H=hess2(l,q)
        o+=f'  対 |q|={r:.4f} |∇|={np.linalg.norm(grad2(l,q)):.0e} (短,長)の二階微分 {np.round(np.diag(H),3)} 混合 {H[0,1]:.0e} 物理 {t*r:.6f}={.5*np.sqrt((3*t-1)*(t+1)):.6f}'
    # 斜めを含む格子で、q1 q2≠0 の勾配の最小
    if t<1: o+=f'  斜めの (q1F2-q2F1)/(q1q2) の最小 {min((lambda g:(q[0]*g[1]-q[1]*g[0])/q[0]/q[1])(grad2(l,q)) for q in (np.array([rr*np.cos(a),rr*np.sin(a)]) for rr in(.2,.6,.95) for a in(.1,.8,1.5))):.4f} (理論 {2*(1-t)/(1+t):.4f})'
    print(o)
# ---- 三次元
def sph(e):
    a=np.eye(3)[np.argmin(abs(e))]; f=np.cross(e,a); f/=np.linalg.norm(f); g=np.cross(e,f); p=(np.arange(256)+.5)*2*np.pi/256
    s=(1-2*T**2)[:,None]; c=np.sqrt(1-s*s); return s[...,None]*e+(c*np.cos(p))[...,None]*f+(c*np.sin(p))[...,None]*g,(2*T*TW)[:,None]/256
def grad(l,q):
    x,W=sph(q/np.linalg.norm(q)); L=np.asarray(l,float); y=L*(x-q); D=(y**2).sum(-1); k=1-x@q
    lg=.5*np.log(D)+.5*np.log(((x/L)**2).sum(-1))-np.log(k); return (W[...,None]*(-x*lg[...,None]-(k/D)[...,None]*(L*y)+x)).sum((0,1))
def Mrhs(i,j,l,q):                  # 補題 2 の二つ目の式の右辺
    n,W=sph(q/np.linalg.norm(q)); h=1-q@q; v=n@q; return (l[j]**2-l[i]**2)*(W*n[...,i]*n[...,j]/((np.asarray(l)*n)**2).sum(-1)*np.sqrt(h+v*v)*(h+4*v*v)).sum()
def Bf(s):
    if s in(0,1): return (1/3,.5)[int(s)]
    r=np.sqrt(s); return .5-(1-s)/2/s*(np.arctanh(r)/r-1)
def G(i,s,l):
    m=np.square(np.asarray(l,float)); j,k=[a for a in range(3) if a!=i]; t=T*T; w=2*T*TW
    return 3*(w*t*t*np.sqrt(1-s+s*t*t)*m[i]/np.sqrt((m[i]*t*t+m[j]*(1-t*t))*(m[i]*t*t+m[k]*(1-t*t)))).sum()-Bf(s)
e6=e7=eS=0
for _ in range(25):
    l=np.exp(R.uniform(-1.2,1.2,3)); q=R.normal(size=3); q*=R.uniform(.1,.95)/np.linalg.norm(q); g=grad(l,q)
    e6=max(e6,abs(q[0]*g[2]-q[2]*g[0]-Mrhs(0,2,l,q))); i=R.integers(3); r=R.uniform(.05,.95); e7=max(e7,abs(grad(l,r*np.eye(3)[i])-r*G(i,r*r,l)*np.eye(3)[i]).max()); eS=max(eS,abs(sum(G(i,0,l) for i in range(3))-2))
print(f'三次元：(6) {e6:.1e}、(7) {e7:.1e}、C の和 {eS:.1e}')
I=lambda a:np.arctan(np.sqrt(a*a-1))/np.sqrt(a*a-1) if a>1 else np.arctanh(np.sqrt(1-a*a))/np.sqrt(1-a*a)
Z=lambda a:a*a/(a*a-1)*(1-I(a)); Se=lambda a:(2*a+1)/(a+1)**2-.5; Sz=lambda a:1.5*a*a*(a*a-1-np.log(a*a))/(a*a-1)**2-.5
e13=max(max(abs(G(2,0,(1,1,a))-3*Z(a)+1/3),abs(G(0,0,(1,1,a))-1.5*(1-Z(a))+1/3),abs(G(2,1,(1,1,a))-Sz(a)),abs(G(0,1,(1,1,a))-Se(a))) for a in(.2,.5,.9,1.5,4,8))
L4=[root(lambda a:Z(a)-1/9,.1,.9),root(Sz,.1,.9),1+2**.5,root(lambda a:Z(a)-7/9,1.5,20)]
print(f'(11)(13)(14) {e13:.1e}  λ1..4={np.round(L4,6)}  S_e(λ3)={Se(L4[2]):.0e}')
C=lambda i,x,y:G(i,0,(x,1,y)); S=lambda i,x,y:G(i,1,(x,1,y)); c1=lambda x:root(lambda y:C(0,x,y),1,20); s2=lambda x:root(lambda y:S(1,x,y),1,20)
xs=root(lambda x:c1(x)-s2(x),L4[0]+1e-6,1); print('交点',round(xs,4),round(c1(xs),3),' x→0 の C2=0:',round(root(lambda y:C(1,1e-4,y),1,20),3))
for x,y in((.95,3),(.5,33/32),(.25,2)): n=1+2*sum(C(i,x,y)>0>S(i,x,y) for i in(0,1)); print(f' 例 ({x},1,{y:.4f}) 個数 {n}')
assert Q(19,20)**2*Q(3,8)>Q(1,3) and Q(20,19)*Q(7,16)<Q(1,2) and Q(32,33)*Q(29,80)>Q(1,3) and Q(27,19)**2>2 and Q(1,4)+Q(9,80)==Q(29,80)
# 指摘の裏付け：D は物理的なずれの大きさでは決まらない／U も D も外へ増える
print('同じずれ 0.3 での D：半軸 0.5 の向き',round(D2(.6),4),' 半軸 1 の向き',round(D2(.3),4))
