"""Tetrahedron family of draft 0.5, Section 6: sum phi(u_i)<=1, u_i=(3 n_i.x+1)/4.  Own program.
3V f(z) = int_{dK} n_z ( log|h| - 3 log|x-q| ) dS on the axis n_1=(0,0,1); surface as r(theta,phi), n dS = grad H r^3/(x.grad H) domega.
usage: tetra.py cross | birth | scan p... | conv"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq, minimize_scalar
pi=np.pi
s8=np.sqrt(8)/3
N=np.array([[0,0,1]]+[[s8*np.cos(a),s8*np.sin(a),-1/3] for a in (0,2*pi/3,4*pi/3)])
def body(p):
    k=.5+1/p
    def phi(u): a=np.where(u>=0,u,-k*u); return a**p
    def dphi(u): a=np.where(u>=0,u,-k*u); return p*a**(p-1)*np.where(u>=0,1,-k)
    return phi,dphi
def surf(p,om):
    """r along unit vectors om (...,3): Newton from outside on the convex function H(r)-1"""
    phi,dphi=body(p); c=.75*(om@N.T); r=np.full(om.shape[:-1],3.2)
    for _ in range(60):
        u=c*r[...,None]+.25; H=phi(u).sum(-1)-1; dH=(dphi(u)*c).sum(-1); st=H/dH; r=r-st
        if np.max(np.abs(st))<1e-15: break
    u=c*r[...,None]+.25; g=.75*(dphi(u)@N)      # grad H
    return r,g
def omega(th,ph): return np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)],-1)
class Body:
    def __init__(s,p,nph=10,n=10,ratio=.3):
        s.p=p; s.n=n; s.ratio=ratio
        x,w=leggauss(nph); e=[0,pi/12,pi/6,pi/4,pi/3]
        s.ph=np.concatenate([a+(b-a)*(1+x)/2 for a,b in zip(e,e[1:])]); s.wph=np.concatenate([(b-a)/2*w for a,b in zip(e,e[1:])])*6
        x,w=leggauss(n); s.x=(1+x)/2; s.w=w/2
        s.V=None
    def h(s,th,ph,z):
        o=omega(th,ph); r,g=surf(s.p,o); X=o*r[...,None]; X[...,2]-=z
        # depth of the tip handled in double precision (enough for |z-1|>=1e-7)
        return (X*g).sum(-1)/np.sqrt((g*g).sum(-1)), o,r,g,X
    def f(s,z):
        """3V f at height z"""
        tot=0
        if z>1:   # ring h=0, one theta per azimuth: bisection
            lo=np.full(s.ph.shape,1e-9); hi=np.full(s.ph.shape,pi/2)
            for _ in range(52):
                m=(lo+hi)/2; hh=s.h(m,s.ph,z)[0]; lo=np.where(hh<0,m,lo); hi=np.where(hh<0,hi,m)
            ts=(lo+hi)/2
        else: ts=np.full(s.ph.shape,.5)
        m=22; ed=s.ratio**np.arange(m,-1,-1.); ed[0]=0
        gx=np.concatenate([a+(b-a)*s.x for a,b in zip(ed,ed[1:])]); gw=np.concatenate([(b-a)*s.w for a,b in zip(ed,ed[1:])])
        parts=[]   # [0,ts/2] graded at 0, [ts/2,ts] graded at ts, [ts,ts+d] graded at ts, rest plain pieces
        half=ts/2; up=np.minimum(ts,.5)
        parts.append((half[:,None]*gx,half[:,None]*gw)); parts.append((ts[:,None]-half[:,None]*gx,half[:,None]*gw)); parts.append((ts[:,None]+up[:,None]*gx,up[:,None]*gw))
        a=ts+up; K=6; L=np.log(pi/a)
        for i in range(K):
            A=a*np.exp(L*i/K); B=a*np.exp(L*(i+1)/K); 
            for q0,q1 in ((0,.5),(.5,1)): parts.append((A[:,None]+(B-A)[:,None]*(q0+(q1-q0)*s.x),(B-A)[:,None]*(q1-q0)*s.w))
        th=np.concatenate([q[0] for q in parts],1); wt=np.concatenate([q[1] for q in parts],1)
        hh,o,r,g,X=s.h(th,s.ph[:,None]*np.ones_like(th),z)
        jac=r**3/((o*r[...,None])*g).sum(-1)*np.sin(th)*wt*s.wph[:,None]
        s.V=(r**3/3*np.sin(th)*wt*s.wph[:,None]).sum()
        return (jac*g[...,2]*(np.log(np.abs(np.where(hh==0,1e-300,hh)))-1.5*np.log((X*X).sum(-1)))).sum()
def pstar(**k): return brentq(lambda p:Body(p,**k).f(1.),3.6,3.9,xtol=1e-8)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="conv":
        from kp import f3VA,A
        b=Body(2.); print("ball z=.7,1.3:",b.f(.7)/pi,f3VA(2.,.7),b.f(1.3)/pi,f3VA(2.,1.3),"V",b.V-4*pi/3)
        for z in (1.,1.0005,1.003,.99): print(z,[Body(3.75,**k).f(z) for k in (dict(),dict(nph=16,n=14),dict(nph=20,n=14,ratio=.2))])
    if m=="cross":
        for k in (dict(),dict(nph=16,n=14)): print("f=0 at the surface: p =",pstar(**k),k,flush=True)
    if m=="birth":
        def mn(p):
            b=Body(p,nph=8); r=minimize_scalar(lambda l:b.f(1+np.exp(l)),bounds=(np.log(1e-4),np.log(.2)),method="bounded",options=dict(xatol=1e-4)); return r.fun,1+np.exp(r.x)
        p=brentq(lambda p:mn(p)[0],3.70,3.754,xtol=1e-6); print("pair born outside: p = %.5f at height %.5f"%(p,mn(p)[1]))
    if m=="scan":
        g=np.r_[np.linspace(.3,.95,6),.98,.995,.999,.9999,1.0001,1.0004,1.001,1.002,1.004,1.008,1.015,1.03,1.06,1.12,1.25,1.5,2,3,5,9,18]
        for p in map(float,sys.argv[2:]):
            b=Body(p,nph=8); v=[b.f(z) for z in g]; Z=[brentq(b.f,g[i],g[i+1],xtol=1e-9) for i in range(len(g)-1) if v[i]*v[i+1]<0]
            print("p=%.4f"%p,"zeros",["%.5f"%q for q in Z],"f(1)=%.5f"%b.f(1.),"min outside (1,2): %.5f"%min(q for q,zz in zip(v,g) if 1<zz<2),"f(18)=%.2e"%v[-1],flush=True)
