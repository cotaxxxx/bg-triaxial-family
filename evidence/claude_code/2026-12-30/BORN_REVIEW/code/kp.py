"""K_p : |x|^p+|y|^p+|z|^p<=1, base point (0,0,zeta).
3V f / A = E[ log|1-zeta w^(p-1)| - log(1+zeta w^(p-1)) - 1.5 log((rho^2+(w-zeta)^2)/(rho^2+(w+zeta)^2)) ]
E = mean over D={|x|^p+|y|^p<1}; (x,y)=R(cos t,sin t)/N(t), N=(cos^p+sin^p)^(1/p); dA = R dR dt/N^2; w=(1-R^p)^(1/p).
Graded composite Gauss-Legendre (double precision). f = n0-derivative of F (n0=+z)."""
import numpy as np
from math import gamma, pi
def gl(n): 
    x,w=np.polynomial.legendre.leggauss(n); return (x+1)/2,w/2
def graded(L,lo=1e-18,ratio=0.4,n=16):
    """nodes on (0,L), panels geometric toward 0"""
    x,w=gl(n); X=[];W=[];b=L
    while b>lo*L:
        a=b*ratio
        X.append(a+(b-a)*x);W.append((b-a)*w);b=a
    X.append(b*x);W.append(b*w)
    return np.concatenate(X),np.concatenate(W)
def V(p): return 8*gamma(1+1/p)**3/gamma(1+3/p)
def A(p): return 4*gamma(1+1/p)**2/gamma(1+2/p)
def Rnodes(n=16,ratio=0.4):
    """R nodes on (0,1): returns R, S=R^p-safe delta=1-R, weights"""
    x,w=graded(0.5,1e-18,ratio,n)
    return x,w
def f3VA(p,z,n=16,ratio=0.4,e=None):
    """e = 1-zeta may be passed for accuracy"""
    if e is None: e=1-z
    z=1-e
    x,wx=Rnodes(n,ratio)
    # left half R=x ; right half R=1-x
    S1=x**p; om1=-np.expm1(np.log1p(-S1)/p)          # 1-w
    S2c=-np.expm1(p*np.log1p(-x)); w2=S2c**(1/p); om2=1-w2 # 1-S2 = S2c
    R=np.concatenate([x,1-x]); W=np.concatenate([wx*x,wx*(1-x)])*2
    om=np.concatenate([om1,om2]); w=1-om
    # smooth-in-theta part
    t,wt=graded(pi/4,1e-12,ratio,n)
    N=np.cos(t)*(1+np.tan(t)**p)**(1/p); wn=wt/N**2; wn/=wn.sum()
    rho2=(R[:,None]/N[None,:])**2
    I2=-1.5*np.log((rho2+((e-om)**2)[:,None])/(rho2+((w+z)**2)[:,None]))
    I2=W@(I2@wn)
    # 1-D part: 1 - z w^(p-1), split at zero (outside only)
    def D(Sv,Sc): # 1-(1-S)^((p-1)/p) accurately, Sc=1-S
        return np.where(Sv<0.5,-np.expm1((p-1)/p*np.log1p(-np.minimum(Sv,0.5))),1-Sc**((p-1)/p))
    I1b=-W@np.log(1+z*w**(p-1))
    if e>=0:
        Sv=np.concatenate([S1,1-S2c]);Sc=np.concatenate([1-S1,S2c])
        if e>0: I1a=W@np.log(e+z*D(Sv,Sc))
        else: # log D ~ p log R + log((p-1)/p) when S underflows
            lR=np.log(R); small=p*lR<-40
            DD=np.where(small,1.0,D(Sv,Sc))
            I1a=W@np.where(small,p*lR+np.log((p-1)/p),np.log(DD))
    else:
        # zero at w^(p-1)=1/z ; S0=1-z^(-p/(p-1)), U=S^(2/p) uniform on (0,1)
        S0=-np.expm1(-p/(p-1)*np.log1p(-e)); R0=S0**(1/p)
        tot=0
        def val(Rv,oneminusR=None):
            Sv=Rv**p if oneminusR is None else -np.expm1(p*np.log1p(-oneminusR))
            if oneminusR is None: return e+z*D(Rv**p,1-Rv**p)
            return e+z*D(1-Sv,Sv)
        g,wg=graded(1.0,1e-18,ratio,n)
        # near R0 use exact local difference: S-S0 -> h=(1-S0)^a-(1-S)^a , a=(p-1)/p
        a=(p-1)/p
        def loc(d): # d=R/R0-1 (signed): value z*((1-S0)^a-(1-S)^a)
            dS=S0*np.expm1(p*np.log1p(d)); return -z*(1-S0)**a*np.expm1(a*np.log1p(-dS/(1-S0)))
        # left: R=R0(1-g/2) and R=R0*g/2
        tot+=np.sum(wg*0.5*R0*2*R0*(1-g/2)*np.log(np.abs(loc(-g/2))))
        tot+=np.sum(wg*0.5*R0*2*R0*(g/2)*np.log(np.abs(e+z*D((R0*g/2)**p,1-(R0*g/2)**p))))
        # right: from R0 to Rm=(R0+1)/2 (graded at R0, enlarge by panels), then to 1 graded at 1
        Rm=R0+(1-R0)/2
        G=(Rm-R0)*g
        tot+=np.sum(wg*(Rm-R0)*2*(R0+G)*np.log(np.abs(loc(G/R0))))
        d=(1-Rm)*g
        tot+=np.sum(wg*(1-Rm)*2*(1-d)*np.log(np.abs(val(1-d,d))))
        I1a=tot
    return I1a+I1b+I2
def f(p,z=None,e=None,**k): return f3VA(p,z,e=e,**k)*A(p)/(3*V(p))
def cube3V(z,n=20,ratio=0.3):
    """cube [-1,1]^3 (V=8): 3V f, inner integral analytic, outer graded Gauss"""
    def I(c):
        c=abs(c); y,w=graded(1.0,1e-16,ratio,n)
        b=np.sqrt(y*y+c*c); return 4*(w@(np.log1p(b*b)-2+2*b*np.arctan(1/b)))
    return 4*np.log(abs(1-z)/(1+z))-1.5*(I(1-z)-I(1+z))
def Cin(p): return pi*A(p)*(p/(p-1))**(2/p)/(3*V(p)*np.sin(2*pi/p))
