"""low boxes / cylinders K_{p,c}: all zeros of f on the axis, z in units of c.  usage low.py box|cyl c"""
import sys
from kp import *
import kp2
from scipy.optimize import brentq
kind,c=sys.argv[1],float(sys.argv[2])
def setup(p,n=14,ratio=.4):
    x,wx=Rnodes(n,ratio); S1=x**p; R=np.concatenate([x,1-x]);W=np.concatenate([wx*x,wx*(1-x)])*2
    Sc2=-np.expm1(p*np.log1p(-x)); om=np.concatenate([-np.expm1(np.log1p(-S1)/p),1-Sc2**(1/p)])
    if kind=="cyl": N=np.ones(1);wn=np.ones(1)
    else:
        t,wt=graded(pi/4,1e-12,ratio,n);N=np.cos(t)*(1+np.tan(t)**p)**(1/p);wn=wt/N**2;wn/=wn.sum()
    r2=(R[:,None]/N)**2; w=1-om
    Ew=W@w; 
    def G(z):
        e=1-z
        I=I1mean(p,z,n,ratio)
        r=r2+c*c*((w+z)**2)[:,None]
        U=-1.5*(W@((np.log1p(-(4*c*c*w*z)[:,None]/r) if z>3 or z<.5 else np.log((r2+c*c*((e-om)**2)[:,None])/r))@wn))
        return I+U
    return G
def I1mean(p,z,n,ratio):
    if p<=2: return kp2.I1(p,z,n,ratio)/A(p)
    # from kp.f3VA: subtract its own volume part
    x,wx=Rnodes(n,ratio);S1=x**p;om=np.concatenate([-np.expm1(np.log1p(-S1)/p),1-(-np.expm1(p*np.log1p(-x)))**(1/p)]);w=1-om
    R=np.concatenate([x,1-x]);W=np.concatenate([wx*x,wx*(1-x)])*2
    t,wt=graded(pi/4,1e-12,ratio,n);N=np.cos(t)*(1+np.tan(t)**p)**(1/p);wn=wt/N**2;wn/=wn.sum();r2=(R[:,None]/N)**2
    return f3VA(p,z,n=n,ratio=ratio)+1.5*(W@(np.log((r2+(((1-z)-om)**2)[:,None])/(r2+((w+z)**2)[:,None]))@wn))
g=np.r_[np.linspace(.45,.97,8),.985,.995,.9995,1.0005,1.004,1.012,np.geomspace(1.03,60,30)]
for p in [float(x) for x in sys.argv[3:]]:
    G=setup(p); v=[G(z) for z in g]
    print(kind,c,"p=%.3f"%p,"zeros",["%.4f"%brentq(G,g[i],g[i+1],xtol=1e-10) for i in range(len(g)-1) if v[i]*v[i+1]<0],"f(1)=%.4f"%G(1.),"f at z=60: %.1e"%v[-1],flush=True)
