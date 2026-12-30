"""value F(z)-F(0) by integrating f (own quadrature); compare tracks.csv; drop at fixed heights with p"""
import sys,csv
from kp import *
x,w=gl(10)
def val(p,z):
    s=np.geomspace(1e-9,.06,16); c=np.unique(np.r_[np.linspace(0,.94,8),1-s,1.,1+s,np.linspace(1.06,1.2,3),z]); c=c[c<=z]
    return sum((b-a)*sum(wi*f3VA(p,a+(b-a)*xi,n=10,ratio=.4) for xi,wi in zip(x,w)) for a,b in zip(c,c[1:]))*A(p)/(3*V(p))
p0=sys.argv[1]
for r in csv.DictReader(open(sys.argv[2])):
    if r["p"]==p0:
        p=float(p0); print(p,"csv minus mine: in %.1e out %.1e"%(float(r["inside_value"])-val(p,float(r["inside_height"])),float(r["outside_value"])-val(p,float(r["outside_height"]))),"| F at .94,1.0,1.06: %.5f %.5f %.5f"%(val(p,.94),val(p,1.),val(p,1.06)))
