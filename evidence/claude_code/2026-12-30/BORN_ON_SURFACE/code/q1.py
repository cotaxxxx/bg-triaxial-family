"""Q1 check on K_p: [f(+-e)-f(0)]/(C_in e^(2/p)) -> 1 (inside), cos(2pi/p) (outside)"""
from kp import *
print("p e inside outside cos(2pi/p)")
for p in (3,3.5,4,4.5,5,5.5,6,8):
  for e in (1e-3,1e-6,1e-9):
    d=e**(2/p)*Cin(p);print(p,e,"%.7f %.7f %.7f"%((f(p,e=e)-f(p,e=0.))/d,(f(p,e=-e)-f(p,e=0.))/d,np.cos(2*pi/p)))
