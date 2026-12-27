# the proposal of REVIEW section 5 with rational ellipse parameters; arithmetic only
from math import *
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): from constants import Dbound
L=lambda n:1+2/pi*log(n); s=16/5; rows=[]
nc,ns,nt=32,14,19
e=log(5/3)/2; chi=1-(s*s-1)*sinh(e)**2; W=cosh(e)**2+s*s*sinh(e)**2; Mc=Dbound(1/chi,W,chi,s,cosh(2*e))/sinh(2*e); print("c chi",chi,"M",Mc,"<= 2^11",2**11)
hm=sin(pi/(2*nc))
def shp(l,r,mid,isy):
    al=l*(r-1/r)/2; ov=l*((r+1/r)/2); c=cos(al); Y=exp(ov-mid) if isy else s; lo,hi=exp(mid-ov),exp(mid+ov); return al,lo,hi,Dbound(1/c,1,c,Y,1)/hm
S=shp(log(3.2)/2,4.,-log(3.2)/2,1); T=shp(log(6)/2,14/5,log(6)/2,0); print("s Im,|y| range,M",S,2**14); print("t Im,|z| range,M",T,2**13)
for n,r,M,a in ((nc,5/3,2**11,1),(ns,4.,2**14,L(nc)),(nt,14/5,2**13,L(nc)*L(ns))): print(n,r,"remainder*512",512*a*4*M*r**(1-n)/(r-1))
Lam=L(nc)*L(ns)*L(nt); print("Lebesgue",L(nc),L(ns),L(nt),Lam,"nodes",nc*ns*nt,"error",Lam*2**-14+3/512,1/128,"with sqrt(2n-1):",sqrt(63*27*37))
print("CPU h by the unit of P",nc*ns*nt*31.49/286929,"x2..8", [k*nc*ns*nt*31.49/286929 for k in (2,8)])
