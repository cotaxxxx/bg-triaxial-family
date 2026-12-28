"""Small floating-point look at the rim ends that section 7 leaves open.  NOT part of any proof.  Needs numpy and scipy."""
import numpy as np
from scipy.optimize import brentq
x,w=np.polynomial.legendre.leggauss(80)
P,F=(v.ravel() for v in np.meshgrid((x+1)*np.pi/4,(x+1)*np.pi/2,indexing="ij"))
W=(np.outer(w,w)*np.pi**2/8).ravel()*np.sin(2*P)/np.pi
def R(l,m,n,th):
    """sum q_i E_i/l_i^2 at q=(cos th, sin th,0) on the sphere, semi-axes l (direction 1), m (direction 2), n; formula (5)"""
    q=np.array([np.cos(th),np.sin(th)]); e=np.array([-q[1],q[0]])
    s,c,s2,c2=np.sin(P),np.cos(P),np.sin(2*P),np.cos(2*P)
    xi=[q[i]*c2+e[i]*s2*np.cos(F) for i in (0,1)]+[s2*np.sin(F)]
    nu=[-q[i]*s+e[i]*c*np.cos(F) for i in (0,1)]+[c*np.sin(F)]
    L=(l,m,n); A=sum((a*v)**2 for a,v in zip(L,nu)); B=sum((v/a)**2 for a,v in zip(L,xi)); M=sum(q[i]*xi[i]/L[i]**2 for i in (0,1))
    g=np.clip(s/np.sqrt(A*B),0,1); a=np.arccos(g); t=np.sqrt(1-g*g); f=a*a; G=2*g*np.where(t>1e-6,a/np.where(t>1e-6,t,1),1)
    return (M*(G-f)+s*s/A*G)@W
def dd(l,m,n,h=.02): return (R(l,m,n,h)-2*R(l,m,n,0)+R(l,m,n,-h))/h**2
Tx=lambda y,z:R(1,y,z,0); Ty=lambda y,z:R(y,1,z,0)
print("d_1 (T_y=0), end e_y: second angular derivative of R towards x (R lemma: >0) and towards z")
for z in (1,1.2,1.4,1.6,1.8,2.0,2.06):
    y=brentq(lambda y:Ty(y,z),.5,1.0001); print("  y=%.4f z=%.3f  x: %+.4f  z: %+.4f"%(y,z,dd(y,1,z),dd(y,z,1)))
print("d_2 (T_x=0), end e_x: towards y (<0) and towards z")
for y in (1,.9,.8,.7,.6382,.55,.48,.4,.3125):
    z=brentq(lambda z:Tx(y,z),1.9,2.6); print("  y=%.4f z=%.4f  y: %+.4f  z: %+.4f"%(y,z,dd(1,y,z),dd(1,z,y)))
