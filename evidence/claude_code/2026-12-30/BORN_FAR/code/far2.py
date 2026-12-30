"""p=3/2: slope of z^3 T against log z, predicted -(8/3)A ; p=1: z^3 T -> -26/15 ; cube: z T -> 16"""
import numpy as np
from kp2 import T,A
from kp import cube3V
v=[T(1.5,z,n=20,ratio=.35)*z**3 for z in (10.,20.,40.,80.)]
print("p=1.5",[float((b-a)/np.log(2)) for a,b in zip(v,v[1:])],-8/3*A(1.5))
print("p=1",[float(T(1,z,n=20,ratio=.35)*z**3) for z in (10.,40.)],-26/15)
print("cube",[float(cube3V(z)*z) for z in (10.,100.)],16)
