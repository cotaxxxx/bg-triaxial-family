"""3V f for K_p on the axis, 1<p<inf.  I1 in tau=w^(p-1): density rho=2A b tau^b (1-tau^(1+b))^(2/p-1), b=1/(p-1),
split at the ring tau=1/zeta.  U=volume term as in kp.py.  T=3V f=I1+U.  p=1 : closed I1."""
from kp import graded,Rnodes,A,V,pi
import numpy as np
from math import gamma
def I1(p,z,n=16,ratio=.4,e=None):
    if e is None: e=1-z
    z=1-e
    if p==1: return 2*np.log(abs(e)/(1+z))
    b=1/(p-1); g,wg=graded(1.,1e-18,ratio,n)
    def rho_lo(t): return 2*A(p)*b*t**b*(-np.expm1((1+b)*np.log(t)))**(2/p-1)
    def rho_hi(d): return 2*A(p)*b*np.exp(b*np.log1p(-d))*(-np.expm1((1+b)*np.log1p(-d)))**(2/p-1)   # tau=1-d
    if e>=0:
        s=0.; t=.5*g; s+=np.sum(wg*.5*rho_lo(t)*np.log((1-z*t)/(1+z*t)))
        d=.5*g; s+=np.sum(wg*.5*rho_hi(d)*np.log((e+z*d)/(1+z*(1-d)))); return s
    d0=-e/z; t0=1/z; s=0.                       # ring at tau=t0=1-d0
    L=lambda x,t:np.log(np.abs(z*x)/(1+z*t))     # 1-z tau = -z (tau-t0)
    lo=t0/2; s+=np.sum(wg*lo*rho_lo(lo*g)*np.log((1-z*lo*g)/(1+z*lo*g)))
    x=lo*g; t=t0-x; s+=np.sum(wg*lo*(rho_lo(t) if t0<.7 else rho_hi(d0+x))*L(x,t))
    # (t0,1): d in (0,d0)
    h=d0/2; x=h*g; s+=np.sum(wg*h*(rho_hi(d0-x) if t0>.05 else rho_lo(t0+x))*L(x,t0+x))
    s+=np.sum(wg*h*rho_hi(x)*L(d0-x,1-x)); return s
def U(p,z,n=16,ratio=.4,e=None):
    if e is None: e=1-z
    z=1-e
    x,wx=Rnodes(n,ratio); S1=x**p; om1=-np.expm1(np.log1p(-S1)/p); w2=(-np.expm1(p*np.log1p(-x)))**(1/p)
    R=np.concatenate([x,1-x]);W=np.concatenate([wx*x,wx*(1-x)])*2; om=np.concatenate([om1,1-w2]); w=1-om
    t,wt=graded(pi/4,1e-12,ratio,n); N=np.cos(t)*(1+np.tan(t)**p)**(1/p); wn=wt/N**2; wn/=wn.sum()
    r2=(R[:,None]/N[None,:])**2
    return -1.5*A(p)*(W@(np.log1p(-(4*w*z)[:,None]/(r2+((w+z)**2)[:,None]))@wn)) if z<0.5 or z>3 else -1.5*A(p)*(W@(np.log((r2+((e-om)**2)[:,None])/(r2+((w+z)**2)[:,None]))@wn))
def T(p,z=None,e=None,**k):
    if e is None: e=1-z
    return I1(p,None,e=e,**k)+U(p,None,e=e,**k)
def f(p,z=None,e=None,**k): return T(p,z,e,**k)/(3*V(p))
