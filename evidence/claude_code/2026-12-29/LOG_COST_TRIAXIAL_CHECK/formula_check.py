"""設計書の (3)(5)(6)(8)(9)-(12)、§5、§6 の検算。設計書の記号：半軸 (x,1,y)、x<=1<=y。勾配は依頼書の定義から。"""
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np
from fractions import Fraction as Q
from multiprocessing import Pool
from pre_read_check import grad,G,root,T,TW,sph
C=lambda i,x,y:G(i,0,(x,1,y)); S=lambda i,x,y:G(i,1,(x,1,y))
cur=lambda f,i,x:root(lambda y:f(i,x,y),1,20)
g1,s1,g2,s2=(lambda x,f=f,i=i:cur(f,i,x) for f,i in((C,0),(S,0),(C,1),(S,1)))
NAB=24
def M(i,j,l,q):
    """式(5)"""
    n,W=sph(np.array([0,0,1.])); W=W+0*n[...,0]; h=1-q@q; L=np.asarray(l)
    k=3-i-j; u,v,w0=q[i]*n[...,i],q[j]*n[...,j],q[k]*n[...,k]
    t,tw=np.polynomial.legendre.leggauss(NAB); I=0
    for a,wa in zip(t,tw):
        for b,wb in zip(t,tw):
            z=(w0+a*u+b*v)**2; I=I+wa*wb*(9*h*h+36*h*z+24*z*z)/(h+z)**1.5
    return (W*n[...,i]**2*n[...,j]**2/((L*n)**2).sum(-1)*I).sum()/4
def Max(i,j,l,q):
    """軸上 q=re_i での式(5)。内側の二重積分は 4 f'(v)/v と厳密に書ける（縁の近くでも精度が落ちない）"""
    n,W=sph(np.array([0,0,1.])); h=1-q@q; z2=(q[i]*n[...,i])**2
    return (W*n[...,i]**2*n[...,j]**2/((np.asarray(l)*n)**2).sum(-1)*(9*h+12*z2)/np.sqrt(h+z2)).sum()
def t35(seed):
    R=np.random.default_rng(seed); l=np.exp(R.uniform(-1,1,3)); q=R.normal(size=3); q*=R.uniform(.2,.9)/np.linalg.norm(q); g=grad(l,q); e=0
    for i,j in((0,1),(1,2)): e=max(e,abs(q[i]*g[j]-q[j]*g[i]-(l[j]**2-l[i]**2)*q[i]*q[j]*M(i,j,l,q)))
    return e
def hess(l,q,h=1e-4):
    H=np.stack([(grad(l,q+h*E)-grad(l,q-h*E))/(2*h) for E in np.eye(3)]); return (H+H.T)/2
def typ(xy):
    x,y=xy; l=(x,1,y); o=[f'中心 {np.round(np.diag(hess(l,np.zeros(3))),4)}']
    for i in range(3):
        if G(i,0,l)>0>G(i,1,l):
            s=root(lambda s:G(i,s,l),0,1); q=np.sqrt(s)*np.eye(3)[i]; H=hess(l,q)
            e8=max(abs(H[j,j]-(l[j]**2-l[i]**2)*Max(i,j,l,q)) for j in range(3) if j!=i)
            o.append(f'軸{i+1}: s={s:.4f} |∇|={np.linalg.norm(grad(l,q)):.0e} 対角 {np.round(np.diag(H),4)} (8)の差 {e8:.0e}')
    return f'  ({x:.4g},1,{y:.4g}) 個数 {2*len(o)-1}: '+'; '.join(o)
if __name__=='__main__':
    a=root(lambda x:C(0,x,1),.1,1); b=root(lambda x:S(0,x,1),.1,1); c=s1(1.); d=g1(1.)
    xs=root(lambda x:g1(x)-s2(x),a+1e-6,1); print(f'a,b,c,d={a:.6f},{b:.6f},{c:.6f},{d:.6f}  交点 x*={xs:.6f} y*={g1(xs):.6f}')
    print('左極限 γ2,σ2 (x=1e-3,1e-4):',[(round(g2(x),5),round(s2(x),5)) for x in(1e-3,1e-4)],
          ' y0=',root(lambda y:3*(TW*T**2/np.sqrt(T**2+y*y*(1-T**2))).sum()-.5,1,8))
    X=np.linspace(a+1e-4,1-1e-4,60); V=[(g1(x),s2(x),g2(x),s1(x) if x>=b else 1) for x in X]; D=np.diff(V,axis=0)
    print('単調性と (10):',(D[:,0]>0).all(),(D[:,1]<0).all(),(D[:,2]<0).all(),(D[:,3]>=0).all(),all(v[0]<v[2] and v[1]<v[2] and v[3]<v[0] and v[3]<v[1] for v in V))
    e9=0                                          # §4.1 の z 積分（両方の軸）
    for x,y in((.3,1.7),(.8,3.),(.95,6.)):
        for i in(0,1):
            m=np.square((x,1,y)); p,q=sorted([m[j]/m[i]-1 for j in range(3) if j!=i],reverse=True); zt=np.sqrt((1+p)/(1+q)); z=1+(zt-1)*T
            e9=max(e9,abs(3*(zt-1)*(TW*(1+p-(1+q)*z*z)/(p-q*z*z)**2).sum()-S(i,x,y)-.5))
    print('z 積分の差',e9)
    with Pool(4) as P:
        print('(3)(5) の差',max(P.map(t35,range(12),1)))
        print('型と個数'); pts=[(.25,2),(.5,33/32),(.95,3),(.8,1.2),(.3,4.5),(.9,5.4),(.5,9),(.61,(g1(.61)+s2(.61))/2),(.63,(g1(.63)+s2(.63))/2)]
        print('\n'.join(P.map(typ,pts,1)))
    # §5 の有理比較
    assert Q(1,4)+Q(9,80)==Q(29,80) and Q(32,33)*Q(29,80)>Q(1,3)
    assert Q(3,2)*(1-Q(9,8)*Q(2,3))==Q(3,8) and Q(19,20)**2*Q(3,8)>Q(1,3) and Q(20,19)*Q(7,16)<Q(1,2)
    print('§5 の有理比較：成立')
