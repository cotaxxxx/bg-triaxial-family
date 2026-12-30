"""next term, p=6, beta=2, inside: g=r^6+c r^8, G=5u^3+7c u^4 (u=r^2), |y|^2<U"""
from kp import *
xg,wg=graded(1.0,1e-16,.3,20)
def loc(e,c,U=.2):
    s=(e/5)**(1/3); X=[0,s,10*s,U]; t=0
    for a,b in zip(X[:-1],X[1:]): 
        u=a+(b-a)*xg; t+=np.sum(wg*np.log1p(e/(5*u**3+7*c*u**4)))*(b-a)
    return pi*t
C=pi*pi*5**(-1/3)/np.sin(pi/3)
for c in (1.,-.5):
    pr=-(pi/6)/np.sin(2*pi/3)*2*pi*7*c*5**(-5/3)
    print(c,"pred",pr,"num",[(loc(e,c)-C*e**(1/3))/e**(2/3) for e in (1e-6,1e-9,1e-12)])
