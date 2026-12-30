"""K_{p,c}: |x|^p+|y|^p+|z/c|^p<=1, x0=(0,0,c), base point (0,0,c(1-e)).  I1 as for c=1; I2 with rho^2+c^2(w-z)^2."""
from kp import *
from scipy.optimize import brentq
def g3VA(p,c,e,n=16,ratio=0.4):
    # reuse f3VA for the log|h| part; replace the log r part
    x,wx=Rnodes(n,ratio); z=1-e
    S1=x**p; om1=-np.expm1(np.log1p(-S1)/p); w2=(-np.expm1(p*np.log1p(-x)))**(1/p)
    R=np.concatenate([x,1-x]);W=np.concatenate([wx*x,wx*(1-x)])*2; om=np.concatenate([om1,1-w2]); w=1-om
    t,wt=graded(pi/4,1e-12,ratio,n); N=np.cos(t)*(1+np.tan(t)**p)**(1/p); wn=wt/N**2; wn/=wn.sum()
    rho2=(R[:,None]/N[None,:])**2
    J=lambda c:-1.5*(W@(np.log((rho2+c*c*((e-om)**2)[:,None])/(rho2+c*c*((w+z)**2)[:,None]))@wn))
    return f3VA(p,None,e=e,n=n,ratio=ratio)-J(1.0)+J(c)
if __name__=="__main__":
    for p in (2,2.5,3,3.5,4,4.5,5,6,8):
        G=lambda c:g3VA(p,c,0.0)
        gr=np.geomspace(.05,20,40); v=[G(c) for c in gr]
        cs=[brentq(G,gr[i],gr[i+1],xtol=1e-13) for i in range(39) if v[i]*v[i+1]<0]
        print("p",p,"c* =",cs,"signs small/large c",np.sign(v[0]),np.sign(v[-1]))
        for c in cs:
            d=(g3VA(p,c*1.001,0.0)-g3VA(p,c*.999,0.0))/(.002)
            print("   c df/dc",round(d,4)," f(-e)-f(0), f(+e)-f(0) for e=1e-2,1e-4,1e-6:",[(float('%.4g'%g3VA(p,c,-e)),float('%.4g'%g3VA(p,c,e))) for e in(1e-2,1e-4,1e-6)])
