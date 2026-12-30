"""(A) independent parametrisation (central projection to the sphere): 3V f = int R^3 grad_z log(|h|/r^3) dOmega
(B) lost flatness: G=eps r^2/2+(p-1)r^p, scaled profile T(eta)=pi int log|(u/2+(p-1)u^(p/2)+eta)/((p-1)u^(p/2))| du"""
from kp import *
from scipy.optimize import brentq,minimize_scalar
def alt(p,e,n=20,r=.35):
    z=1-e; x,w=graded(pi/4,1e-9,r,n)
    if e<0: # split polar angle where 1-z c_z^(p-1)=0 is phi-dependent -> only used for e>=0
        raise ValueError
    ph,wp=graded(pi/4,1e-12,r,n); tot=0
    for lo,sg in ((0,1),(pi/2,-1),(pi/2,1),(pi,-1)):
        th=lo+sg*x; st=np.where(abs(sg*x)<1,np.sin(x) if lo in(0,pi) else np.cos(x),0); ct=np.cos(x)*(1 if lo==0 else -1) if lo in(0,pi) else (-np.sin(x) if sg>0 else np.sin(x))
        X=st[:,None]*np.cos(ph);Y=st[:,None]*np.sin(ph);Z=ct[:,None]*np.ones_like(ph)
        T=(abs(X)**p+abs(Y)**p)/abs(Z)**p if lo!=pi/2 else None
        R=(abs(X)**p+abs(Y)**p+abs(Z)**p)**(-1/p); X,Y,Z=X*R,Y*R,Z*R
        gz=np.sign(Z)*abs(Z)**(p-1); gr=np.sqrt(X**(2*p-2)+Y**(2*p-2)+gz**2)
        # 1-|Z|^(p-1) accurately: |Z|=(1+T)^(-1/p)
        if lo==0: oz=-np.expm1(-np.log1p(T)/p); og=-np.expm1(-(p-1)/p*np.log1p(T)); h=e+z*og; dz=e-oz
        else: h=1-z*gz; dz=Z-z
        val=R**3*gz*(np.log(h/gr)-1.5*np.log(X*X+Y*Y+dz**2))
        tot+=8*np.sum(w*st*(val@wp))
    return tot
print("(A) p, e, alt 3Vf/A, main 3Vf/A, diff")
for p,e in ((5.263431028756783,1e-7),(5.5,1-0.9999373116764),(6,1-0.9992693016175),(8,1-0.9930326039484),(5,.3)):
    a=alt(p,e)/A(p);b=f3VA(p,None,e=e);print(p,"%.4e"%e,"%.12f %.12f %.1e"%(a,b,a-b))
print("p* from alt at e=1e-13:",brentq(lambda p:alt(p,1e-13)-0*p,5.2,5.3,xtol=1e-12)," main same e:",brentq(lambda p:f3VA(p,None,e=1e-13),5.2,5.3,xtol=1e-12))
xg,wg=graded(1.0,1e-16,.3,16)
def T(eta,p):
    k=p/2; G=lambda u:u/2+(p-1)*u**k; B=lambda u:(p-1)*u**k
    F=lambda u:np.log(abs((G(u)+eta)/B(u)))
    pts=[0,1.]
    if eta<0:
        u0=brentq(lambda u:G(u)+eta,0,1e3,xtol=1e-17,rtol=1e-14); pts=[0,u0,2*u0]
    if pts[-1]<1: pts.append(1.)
    s=0
    for a,b in zip(pts[:-1],pts[1:]):
        m=(a+b)/2
        s+=np.sum(wg*np.nan_to_num(F(a+(m-a)*xg),posinf=0,neginf=0))*(m-a)+np.sum(wg*np.nan_to_num(F(b-(b-m)*xg),posinf=0,neginf=0))*(b-m)
    L=pts[-1]; u=L/xg; s+=np.sum(wg*L/xg**2*np.log1p((u/2+eta)/B(u)))
    return pi*s
print("(B) p, D=T(0), min_{eta<0}T, eta*, delta=D-min, T far outside")
for p in (5,6,8,10):
    r=minimize_scalar(lambda l:T(-np.exp(l),p),bounds=(-9,3),method="bounded",options=dict(xatol=1e-7))
    print(p,"%.5f %.5f %.4f %.5f"%(T(0.0,p),r.fun,-np.exp(r.x),T(0.0,p)-r.fun),"%.3f"%T(-100.,p))
