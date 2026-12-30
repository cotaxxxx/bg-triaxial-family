"""Theorem 5(a), cube: check the inside identity and the two outside bounds (floating point, sanity check of the hand check)"""
import numpy as np
from scipy.integrate import dblquad
E=lambda g:dblquad(lambda y,x:g(x*x+y*y),0,1,0,1,epsabs=1e-11,epsrel=1e-11)[0]
G=lambda z:1.5*E(lambda r:np.log((r+(z+1)**2)/(r+(z-1)**2)))+np.log(abs((1-z)/(1+z)))
dG=lambda z:3*E(lambda r:(1+z)/(r+(1+z)**2)+(1-z)/(r+(1-z)**2))-2/(1-z*z)
R=lambda y:3*E(lambda r:(1-y)/(1+r-y)/(1+4*y*r/(1+r-y)**2))-1
z=np.array([.1,.4,.7,.9,.97]); print("inside: identity error %.1e"%max(abs((1-s*s)/2*dG(s)-R(s*s)) for s in z)); r=[R(y) for y in np.linspace(0,.999,25)]; print("R decreasing:",(np.diff(r)<0).all(),"R(0)=%.4f R(.999)=%.4f"%(r[0],r[-1]))
t=np.linspace(1e-3,1/3,30); lb=2/(t*(2+t))-3*np.pi/4*t*np.log(1+2/t**2); print("outside (1,4/3]: bound min %.4f, bound<=dG:"%lb.min(),all(b<=dG(1+s)+1e-9 for b,s in zip(lb[::5],t[::5])))
print("zeta=4/3: first term/x >= %.4f, second <= %.4f"%(6/(1+5*(.75**2)/3),4/3*np.log(7)))
