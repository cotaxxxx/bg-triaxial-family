"""checks of numbers quoted in the audit drafts"""
from kp import *
from scipy.optimize import brentq
p=5.4;F=lambda e:f3VA(p,None,e=e)
ei=brentq(F,1e-12,.3,xtol=1e-18);eo=-brentq(F,-.3,-1e-12,xtol=1e-18)
print("p=5.4 inside %.6e outside %.6e ratio %.4f ; law at p=5.4 %.4f ; limit at p* %.4f"%(ei,eo,eo/ei,np.cos(2*pi/p)**(-p/2),np.cos(2*pi/5.263431028756783)**(-5.263431028756783/2)))
for c in (1.,.5):  # box half-heights (1,1,c): far field 2/(3z)
    z=1e4
    def f3V(z):
        x,w=graded(1.,1e-6,.3,16); X,Y=np.meshgrid(x,x);W=np.outer(w,w)
        J=lambda d:4*np.sum(W*np.log1p((X*X+Y*Y)/d**2))+8*np.log(d)
        return 4*np.log((z-c)/(z+c))-1.5*(J(z-c)-J(z+c))
    print("box c=",c,"z*F' at z=1e4:",z*f3V(z)/(24*c)," expected 2/3")
# p=5.4 outer point: finer rule, and an independent integral (adaptive quad, no shared quadrature code)
print("finer rule outer:",-brentq(lambda e:f3VA(p,None,e=e,n=24,ratio=.3),-.3,-1e-12,xtol=1e-18))
from scipy.integrate import quad
def indep(e):
    z=1-e;a=(p-1)/p;S0=1-z**(-1/a); L=lambda S:np.log(abs(1-z*(1-S)**a))-np.log(1+z*(1-S)**a)
    U0=S0**(2/p)
    I1=sum(quad(lambda U:L(U**(p/2)),x,y,limit=500,epsabs=1e-11,epsrel=1e-11)[0] for x,y in ((0,U0),(U0,2*U0),(2*U0,20*U0),(20*U0,1)))
    def I(R):
        w=(1-R**p)**(1/p)
        g=lambda t:(lambda N2:np.log((R*R/N2+(w-z)**2)/(R*R/N2+(w+z)**2))/N2)((np.cos(t)**p+np.sin(t)**p)**(2/p))
        return quad(g,0,pi/4,epsabs=1e-11,epsrel=1e-11)[0]*2*R
    nrm=quad(lambda t:(np.cos(t)**p+np.sin(t)**p)**(-2/p),0,pi/4,epsabs=1e-13)[0]
    I2=sum(quad(I,x,y,limit=300,epsabs=1e-10,epsrel=1e-10)[0] for x,y in ((0,1e-4),(1e-4,1e-3),(1e-3,1e-2),(1e-2,.1),(.1,.9),(.9,1)))/nrm
    return I1-1.5*I2
for x in (1.97e-4,2.038211e-4): print("depth outside",x,"3Vf/A main %.6e independent %.6e"%(f3VA(p,None,e=-x),indep(-x)))
print("audit log outer heights vs main; independent quad evaluates f at both (zero expected at the true one)")
for pp,za in ((5.5,1.00061),(6,1.00511),(8,1.02551),(20,1.0524)):
    p=pp; o=-brentq(lambda e:f3VA(p,None,e=e),-.3,-1e-9,xtol=1e-17)
    print(p,"audit",za,"main %.8f"%(1+o),"indep f at audit %.3e at main %.1e"%(indep(1-za),indep(-o)))
print("change of slope outside/inside at distance 1e-4: audit log vs main")
for pp,au in ((3,-.469),(3.5,-.2215),(4,.0108),(4.5,.1905),(5,.3292),(6,.514),(8,.7056)):
    f0=f3VA(pp,None,e=0.);print(pp,au,"%.4f"%((f3VA(pp,None,e=-1e-4)-f0)/(f3VA(pp,None,e=1e-4)-f0)))
