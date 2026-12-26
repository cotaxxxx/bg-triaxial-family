"""Audit check of DESIGN_PART2 (c1f021b).  Own float code; no guarantee."""
import numpy as np, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from numpy import pi
import code_design as cd
rng=np.random.default_rng(4)
P0=lambda g:np.where(abs(1-g)<1e-6,2+2*(1-g)/3,2*np.arccos(g+0j)/np.sqrt(1-g*g+0j))
# Lemma 4 (i)
N=400000;de=10**rng.uniform(-6,np.log10(.25),N);r=1-de;t1=np.arcsinh(np.sqrt(r)/de);ka=np.minimum(t1/64,.1);x=rng.uniform(-ka,t1+ka);y=rng.uniform(-.5,.5,N)
def ang(x,y):
    tau=x+1j*y;sg=de*np.sinh(tau)/np.sqrt(r);rh=np.sqrt(1-sg*sg/4);c=1/np.cosh(tau)-(de/2/r)*np.sinh(tau)*np.tanh(tau);sn=rh*np.tanh(tau)/np.sqrt(r)
    kh=.5*(de*np.cosh(tau)+(1+r)/np.cosh(tau));w=c+1j*sn;ww=c-1j*sn   # e^{i Theta}, e^{-i Theta}
    return -np.log(abs(w)),abs(c*c+sn*sn-1),kh,(rh*rh).real,2*np.arcsin(sg/2)
im,err,kh,rr,chi=ang(x,y)
print('Lemma 4(i): max |Im Theta|/|y| %.4f, |Im chi|/|y| %.4f (1.36); |k/h| %.4f (1.15); arg(k/h)/|y| %.4f (1); min Re rho^2 %.3f (0.69); identity error %.1e'%((abs(im)/abs(y)).max(),(abs(chi.imag)/abs(y)).max(),abs(kh).max(),(abs(np.angle(kh))/abs(y)).max(),rr.min(),err.max()))
X=rng.uniform(pi/3-pi/96,pi+pi/96,N)+1j*rng.uniform(-.55,.55,N);r2=rng.uniform(.75,1,N);h2=1+r2*r2-2*r2*np.cos(X);k=1-r2*np.cos(X);h=np.sqrt(h2)
c=(np.cos(X)-r2)/h;sn=np.sin(X)/h;im=-np.log(abs(c+1j*sn));print('Lemma 4(ii): %.4f (0.85), arg(k/h) %.2f deg (26), |k| %.3f (2.16)'%((abs(im)/abs(X.imag)).max(),np.degrees(abs(np.angle(k/h))).max(),abs(k).max()))
# formula (4) at r=1 and (5) on the axis, against the earlier quadrature
gl=lambda n:np.polynomial.legendre.leggauss(n)
def T4(s,t,b,n=80,m=80):
    a,w=gl(n);v,u=gl(m);ps=((a+1)*pi/4)[:,None];ph=((v+1)*pi/2)[None,:];W=(w*pi/4)[:,None]*(u*pi/2)[None,:]
    O=lambda q:(np.cos(b)*q[0]-np.sin(b)*q[1],np.sin(b)*q[0]+np.cos(b)*q[1],q[2])
    mm=(0*ph,np.cos(ph),np.sin(ph));nu=[np.cos(ps)*mm[i]-np.sin(ps)*(i==0) for i in range(3)];ze=[np.cos(2*ps)*(i==0)+np.sin(2*ps)*mm[i] for i in range(3)]
    A=O(nu);Z=(A[0],s*A[1],s*t*A[2]);B=O(ze);U=(B[0],B[1]/s,B[2]/(s*t));E=np.sqrt(sum(q*q for q in Z));S=np.sqrt(sum(q*q for q in U));g=np.minimum(np.sin(ps)/(E*S),1)
    M=Z[0]*Z[1]/E**2-U[0]*U[1]/S**2;return (4/pi*W*np.sin(ps)**3*np.cos(ps)*g*P0(g).real*M).sum()
Q=cd.quad(40,8,256)
for s,t,b in((2.,3.,.7),(3.2,5.,.2),(1.3,1.,1.1)):
    print('r=1 formula',(s,t,b),'%.10f'%(2*T4(s,t,b)/np.sin(2*b)),'%.10f'%cd.Cz(s,t,1.,b,Q)[0].real)
def ax(s,t,r):
    T,W,ph=Q;z=(np.cos(T)[:,None]+0*ph,np.sin(T)[:,None]*np.cos(ph),np.sin(T)[:,None]*np.sin(ph));v=(z[0]-r,s*z[1],s*t*z[2]);U=(z[0],z[1]/s,z[2]/(s*t));D=np.sqrt(sum(a*a for a in v));S=np.sqrt(sum(a*a for a in U));k=1-r*z[0];g=np.clip(k/D/S,0,1);u=[a/D for a in v];n=[a/S for a in U];d=s-1/s
    M=u[0]*u[1]-n[0]*n[1];Mb=s*(u[0]**2+n[1]**2)-(u[1]**2+n[0]**2)/s-2*d*((u[0]*u[1])**2+(n[0]*n[1])**2);e=1e-5;G=lambda y:y*P0(y).real;gm=np.clip(g,e,1-1e-4);Gp=(G(gm+e)-G(gm-e))/2/e
    return (W[:,None]*k*(-d*g*Gp*M*M+G(g)*Mb)).sum()/len(ph)/r**2
print('axis formula (5): %.6f, small-angle value %.6f'%(ax(2.,3.,.9),cd.Cz(2.,3.,.9,1e-3,Q)[0].real))
# Lemma 7: sup of the arc derivatives of Phi for s=3.2 by sampling, against 5.34,18.1,77.1,373 (times s)
s=3.2;n0=120000;a=rng.normal(size=(n0,3));a/=np.linalg.norm(a,axis=1)[:,None];w=rng.normal(size=(n0,3));w-=(w*a).sum(1)[:,None]*a;w/=np.linalg.norm(w,axis=1)[:,None];n=rng.normal(size=(n0,3));n/=np.linalg.norm(n,axis=1)[:,None]
f0=(a*n).sum(1)<0;n[f0]*=-1;d=s-1/s
gg=np.linspace(-.05,1,200001)
def Phi(o):
    u=a*np.cos(o)+w*np.sin(o);g=(u*n).sum(1);gc=np.clip(g,-.3,1-1e-9);p=P0(gc).real;th=np.arccos(gc);pp=(2*gc*th/np.sqrt(1-gc*gc)-2)/(1-gc*gc);pp=np.where(1-gc<1e-5,-2/3,pp)
    M=u[:,0]*u[:,1]-n[:,0]*n[:,1];Mb=s*(u[:,0]**2+n[:,1]**2)-(u[:,1]**2+n[:,0]**2)/s-2*d*((u[:,0]*u[:,1])**2+(n[:,0]*n[:,1])**2);return -d*gc*(p+gc*pp)*M*M+gc*p*Mb,g
H=2e-2;F=[Phi(i*H) for i in(-2,-1,0,1,2)];ok=(np.min([v[1] for v in F],0)>0)&(np.max([v[1] for v in F],0)<.9999);F=[v[0][ok] for v in F]
print('Lemma 7 (/s): found %.2f %.2f %.2f %.2f ; stated 5.34 18.1 77.1 373'%tuple(abs(q).max()/s for q in(F[2],(F[3]-F[1])/2/H,(F[3]-2*F[2]+F[1])/H**2,(F[4]-2*F[3]+2*F[1]-F[0])/2/H**3)))
L=lambda q:None
from math import log,sqrt
for p in(8,7,6):
    d0=2.**-p;r=1-d0;Le=(log(2/d0)+1+log(3))/(2*r);kh2=.5+(1-r*r)*np.arctanh(r)/(2*r);T3=476*s**4+244*s**3*Le;T2=36.2*s*s+81.2*s**3*kh2;T1=5.34*s+18.1*s*s;T0=5.34*s;D=pi/2*(T3/r**2+6*T2/r**3+18*T1/r**4+24*T0/r**5);print('cutoff 2^-%d: third derivative %.3g remainder %.2g (line %.2g)'%(p,D,D*d0**3/(72*sqrt(3)),1/1024))
