"""spheroid x^2+y^2+(z/c)^2<=1 on the axis: far coefficient of zeta^-3 (T/A, zeta in units of c), and f(1)"""
# U = 3E log.. : 6E[w]c-scaled ; log|h| part  -> +4/3 z^-3 after the 1/z cancellation; volume part from int(z^2-... )
import numpy as np
E2=lambda c:4/3+(3/1)*0
from kp import *
def Tfar(c):
    # int_K log|x-q| second moment: 3 d/dq [ (1/q^2) int (|x|^2/2 - z^2) ], q=c*zeta, V=4pi c/3, int x^2=V/5, int z^2=V c^2/5
    V=4*pi*c/3; m=(2*V/5+V*c*c/5)/2-V*c*c/5; vol=3*(-2)*m/c**3/pi     # coefficient of zeta^-3 divided by A=pi
    return 4/3+vol
for c in (1,.9,.8,.7,.6): print(c,Tfar(c))
from scipy.optimize import brentq
print("sign change of far coefficient at c =",brentq(Tfar,.5,1))
