"""numerics for Q2,Q3,Q4,Q5,Q6.  usage: num.py part"""
import sys
from kp import f3VA
import kp2
from kp2 import *
from scipy.optimize import brentq
F=lambda p,z,**k: T(p,z,**k) if p<2 else f3VA(p,z,**k)*A(p)
def zeros(p,zs,**k):
    v=[F(p,z,**k) for z in zs]
    return [brentq(lambda z:F(p,z,**k),zs[i],zs[i+1],xtol=1e-14) for i in range(len(zs)-1) if v[i]*v[i+1]<0]
part=sys.argv[1]
if part=="inout":
    print("p<2: all sign changes of f on 0.02<z<60 (two rules), and (z* (2-p))")
    zs=np.r_[np.linspace(.02,.98,17),.995,1.003,np.geomspace(1.02,60,26)]
    for p in (1,1.02,1.1,1.2,1.25,1.26,1.3,1.4,1.5,1.7,1.9,1.97):
        r=zeros(p,zs); d=[brentq(lambda z:F(p,z,n=24,ratio=.3),x*(1-1e-4),x*(1+1e-4),xtol=1e-14)-x for x in r]
        print(p,["%.10f"%x for x in r],["%.0e"%x for x in d],["%.5f"%(x*(2-p)) for x in r])
if part=="big":
    print("p>=2: sign changes of f on 1.0005<z<60")
    zs=np.r_[1.0005,1.003,np.geomspace(1.01,60,28)]
    for p in (2,3,4,5,5.3,5.5,6,8,20): print(p,["%.8f"%x for x in zeros(p,zs)])
if part=="mono":
    print("monotonicity on grids: p<2: f/z decreasing on (0,1);  p>=3: z^2 f increasing on (1,60)")
    zi=np.linspace(.02,.995,60); zo=np.geomspace(1.002,60,60)
    for p in (1,1.02,1.1,1.25,1.4,1.6,1.8,1.95): print(p,"max increment of T/z",max(np.diff([T(p,z)/z for z in zi])))
    for p in (3,4,5.27,6,10,30): print(p,"min increment of z^2 T",min(np.diff([F(p,z)*z*z for z in zo])))
if part=="return":
    c=16/(15*pi**2); print("p->2-: z*(2-p) -> 16/(15 pi^2) =",c)
    from far import c1,E3
    for d in (1e-1,3e-2,1e-2,3e-3,1e-3,1e-4):
        p=2-d; z0=c/d; s2=(-E3(p)/c1(p))**(1/(2-1/(p-1)))
        r=brentq(lambda z:F(p,z,n=20,ratio=.35),.6*z0,3*z0,xtol=1e-9) if d>5e-3 else float('nan')
        print(d,"quadrature %.6f  two-term far field %.6f  c/d(1+d log(c/d)) %.6f  z*d %.6f"%(r,s2,z0*(1+d*np.log(z0)),s2*d))
if part=="cross":
    P=lambda n,r:brentq(lambda p:F(p,None,e=0.,n=n,ratio=r),1.1,1.5,xtol=1e-15)
    pc=P(16,.4); print("p_c",repr(pc),"other rules",repr(P(24,.3)),repr(P(12,.5)),"kp.py formula",repr(brentq(lambda p:f3VA(p,None,e=0.),1.1,1.5,xtol=1e-15)))
    from scipy.integrate import quad
    def ind(p):   # independent adaptive integral of 3Vf(1)/A
        a=1-1/p; q=lambda S:-np.expm1(a*np.log1p(-S))
        J=quad(lambda R:2*R*np.log((2-q(R**p))/q(R**p)),0,1,epsabs=1e-13,epsrel=1e-13,limit=400)[0]
        nrm=quad(lambda t:(np.cos(t)**p+np.sin(t)**p)**(-2/p),0,pi/4,epsabs=1e-14)[0]
        def I(R):
            w=(1-R**p)**(1/p)
            def g(t):
                N2=(np.cos(t)**p+np.sin(t)**p)**(2/p); return np.log((R*R/N2+(1+w)**2)/(R*R/N2+(1-w)**2))/N2
            return 2*R*quad(g,0,pi/4,epsabs=1e-13,epsrel=1e-13)[0]
        return 1.5*sum(quad(I,x,y,epsabs=1e-12,epsrel=1e-12,limit=200)[0] for x,y in ((0,.01),(.01,.5),(.5,1)))/nrm-J
    print("independent Phi at p_c-1e-10, p_c+1e-10:",ind(pc-1e-10),ind(pc+1e-10))
    h=1e-5; fp=(f(pc+h,e=0.)-f(pc-h,e=0.))/2/h
    print("one-sided difference quotients of f in zeta at zeta=1 (inside, outside):")
    for e in (1e-2,1e-4,1e-6): print(e,(f(pc,e=0.)-f(pc,e=e))/e,(f(pc,e=-e)-f(pc,e=0.))/e)
    fz=(f(pc,e=-1e-7)-f(pc,e=1e-7))/2e-7
    print("df/dp",fp,"df/dzeta",fz,"d zeta/dp at crossing",-fp/fz)
    for d in (1e-2,1e-3,1e-4):
        z=[brentq(lambda e:T(pc+s*d,e=e),-.05,.05,xtol=1e-15) for s in (1,-1)]; print("d",d,"(zeta-1)/d after, before:",-z[0]/d,z[1]/d)
    print("exponent law at the tip: [f(e)-f(0)-f_e(0)e]/(C|e|^(2/p)), predicted 1 and cos(2pi/p)")
    from kp import Cin
    for p in (1.2,4/3,1.6):
        r=[]
        # eliminate the linear term with both sides and a second scale: solve for B,Cin,Cout from e,e/4
        for e in (1e-4,1e-6):
            D=lambda x:f(p,e=x,n=20,ratio=.35)-f(p,e=0.,n=20,ratio=.35); al=2/p
            # D(4x)-4D(x)= C x^al(4^al-4)
            r.append(tuple((D(4*s*e)-4*D(s*e))/(e**al*(4**al-4))/Cin(p) for s in (1,-1)))
        print("p %.4f"%p,r,"pred 1,",np.cos(2*pi/p),"C",Cin(p))
