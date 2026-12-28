"""PRE_READ.md の式を、依頼書の定義からの直接積分と比べ、曲線の端と交点を求める。"""
import numpy as np
g,w=np.polynomial.legendre.leggauss(300); T=(g+1)/2; TW=w/2
P=(np.arange(256)+.5)*2*np.pi/256
def sph(e):                                   # e を極に、s=1-2u^2 で k=0 付近を細かく
    a=np.eye(3)[np.argmin(abs(e))]; f=np.cross(e,a); f/=np.linalg.norm(f); h=np.cross(e,f)
    s=(1-2*T**2)[:,None]; c=np.sqrt(1-s*s)
    return s[...,None]*e+(c*np.cos(P))[...,None]*f+(c*np.sin(P))[...,None]*h,(2*T*TW)[:,None]/256
def grad(l,q):
    """定義の被積分関数を q で微分して積分"""
    r=np.linalg.norm(q); x,W=sph(q/r if r else np.array([0,0,1.])); L=np.asarray(l,float); y=L*(x-q); D=(y**2).sum(-1); k=1-x@q
    lg=.5*np.log(D)+.5*np.log(((x/L)**2).sum(-1))-np.log(k)
    return (W[...,None]*(-x*lg[...,None]-(k/D)[...,None]*(L*y)+x)).sum((0,1))
def B(s):
    if s==0: return 1/3
    if s==1: return .5
    r=np.sqrt(s); return .5-(1-s)/(2*s)*(np.arctanh(r)/r-1)
def G(i,s,l):
    m=np.square(l); j,k=[a for a in range(3) if a!=i]; t=T**2; tw=TW*2*T   # t=T^2 で端を細かく
    y=t*t
    return 3*(tw*m[i]*y*np.sqrt(1-s+s*y)/np.sqrt((m[j]+(m[i]-m[j])*y)*(m[k]+(m[i]-m[k])*y))).sum()-B(s)
def root(f,a,b):
    fa=f(a)
    for _ in range(60):
        c=(a+b)/2
        if f(c)*fa>0: a=c
        else: b=c
    return a
ca=lambda v:root(lambda u:G(2,0,(1,v,u)),1e-3,1)   # 中心の曲線 u=a(v)
cb=lambda v:root(lambda u:G(2,1,(1,v,u)),1e-3,1)   # 表面の曲線 u=b(v)
if __name__=='__main__':
    R=np.random.default_rng(1); e1=0; sg=9
    for _ in range(60):
        l=np.exp(R.uniform(-1.5,1.5,3)); q=R.normal(size=3); q*=R.uniform(.1,.95)/np.linalg.norm(q); d=grad(l,q)
        for i,j in((0,1),(0,2),(1,2)): sg=min(sg,(q[i]*d[j]-q[j]*d[i])/((l[j]**2-l[i]**2)*q[i]*q[j]))
        i=R.integers(3); r=R.uniform(.1,.95); v=np.zeros(3); v[i]=r; e1=max(e1,abs(grad(l,v)-r*G(i,r*r,l)*np.eye(3)[i]).max())
    print('斜め：(q_i F_j - q_j F_i)/((m_j-m_i) q_i q_j) の最小',sg,' 軸の式の差',e1)
    print('a: v=1',ca(1.),' 対角',root(lambda u:G(2,0,(1,u,u)),1e-3,1),' v→0',ca(1e-4))
    print('b: v=1',cb(1.),' 対角',root(lambda u:G(2,1,(1,u,u)),1e-3,1),2**.5-1,' v→0',cb(1e-4))
    f=lambda x:x-cb(ca(x)); xs=root(f,.2,1); print('交点 (l2/l1,l3/l1)=',xs,ca(xs))
    for l in((1,.12,.1),(1,.25,.1),(1,.7,.1),(1,.3,.25),(1,.7,.4),(1,.8,.7)):
        s=[[int(np.sign(G(i,z,l))) for z in(0,1)] for i in range(3)]; print(l,'(G_i(0),G_i(1))の符号',s,'停留点',1+2*sum(a>0>b for a,b in s))
