"""numbers quoted in NOTE_FAR_FIELD.md"""
from kp2 import *
from kp import f3VA
from far import c1
from scipy.optimize import brentq
k=dict(n=24,ratio=.3)
print("p=3  z=300: z^(3/2) T/A",f3VA(3,300.,**k)*300**1.5,"limit",c1(3)/A(3))
print("p=1.9 z=300:",T(1.9,300.,**k)/A(1.9)*300**(1.9/.9),"limit",c1(1.9)/A(1.9))
print("p=2 z=30: z^3 T/A",T(2,30.,**k)/A(2)*30**3,"8/15=",8/15)
r=[brentq(lambda z:T(2-d,z,**k),a,b,xtol=1e-10) for d,a,b in ((.01,9,15),(.005,18,28))]
print("zeros delta=.01,.005:",r,"difference",r[1]-r[0])
c=16/15/pi**2; g=lambda d:c/d*(1+d*np.log(c/d)); print("leading difference",c/.005-c/.01,"with log correction",g(.005)-g(.01))
