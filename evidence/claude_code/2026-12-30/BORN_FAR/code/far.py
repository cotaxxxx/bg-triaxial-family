"""Far field of f on the axis of K_p.  3V f = c1 z^(-p/(p-1)) + E z^-3 + ... (3/2<p), E z^-3 (1<=p<3/2)"""
from kp import *
from scipy.special import gamma as G
def beta(x,y): return G(x)*G(y)/G(x+y)
def c1(p): return 2*pi*A(p)/p/np.tan(pi/(2*(p-1)))
def M(p): # int_K x^2 = int_K z^2 : 2*int_0^1 z^2 A (1-z^p)^(2/p) dz
    return 2*A(p)/p*beta(3/p,1+2/p)
def E3(p): return -(2/3)*A(p)*(2/p)*beta(2/p,(3-2*p)/p)-3*M(p)
def ball(z):
    L=np.log((z+1)/abs(z-1)); return pi/(4*z*z)*(6*z**3-2*z-L*(z*z-1)*(3*z*z+1))
if __name__=="__main__":
    print("ball closed form vs quadrature:",[(z,ball(z)-f3VA(2,z)*A(2)) for z in (.3,.9,1.5,4)])
    print("p, z, 3Vf(quadrature), c1 z^-(p/(p-1)) + E z^-3, ratio")
    for p in (1.2,1.4,1.7,1.9,2,2.2,3,5.5,8,20):
        for z in (20.,100.):
            v=f3VA(p,z)*A(p); t=(c1(p)*z**(-p/(p-1)) if p!=2 and p>1.5 else 0)+E3(p)*z**-3
            if p<1.5: t+=c1(p)*z**(-p/(p-1))
            print(p,z,"%.6e %.6e %.5f"%(v,t,v/t)," c1 %.4f E3 %.4f"%(c1(p),E3(p)))
