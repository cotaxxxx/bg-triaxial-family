# section 3.2 constants, one by one, and a sharper bound of the same kind (own derivation); arithmetic only
from math import *
s=16/5; e=log(8/5)/2
print("1 Im beta",e,"loss",(s*s-1)*sinh(.25)**2)
for n,l,r in (("s",log(3.2)/2,2.1),("t",log(6)/2,1.7)): print("2",n,"Im",l*(r-1/r)/2,"over",l*((r+1/r)/2-1))
print("  |y| range",exp(-log(3.2)-log(3.2)/2*((2.1+1/2.1)/2-1)),exp(log(3.2)/2*((2.1+1/2.1)/2-1)),"|z|",exp(-log(6)/2*((1.7+1/1.7)/2-1)),6*exp(log(6)/2*((1.7+1/1.7)/2-1)),"cos1",cos(1))
print("3 G",pi*2.5,"Phi",2*pi*2.5+pi**2/4); ch=(1.6+.625)/2; sh=(1.6-.625)/2; d=s*s-1
print("4 |M| angle",1+d/2*((1+ch)+ch),"dg",1.25*(40+80),"dF",19+25*2*pi*150+1600*8+40*pi*150,2**16)
print("5 angle K log2",log2(2*2**16*(1+ch/sh)),"shape K log2",log2(2*2**16*(1+1/sin(pi/112))),"sin(pi/112)",sin(pi/112),1/56)
for n,r,M,a in ((56,1.6,2**19,1),(40,2.1,2**23,11),(60,1.7,2**23,121)): print("rem*512",512*a*4*M*r**(1-n)/(r-1),"Leb",sqrt(2*n-1),1+2/pi*log(n))
print("budget",11**3*2**-20+3/512,1/128, "count",56*40*60, 56*40*60*256*576, 56*40*60*31.49/286929)
def need(M,r,a,eps):
    n=2
    while a*4*M*r**(1-n)/(r-1)>eps: n+=1
    return n
E1=1/512
print("same constants, smallest n:",[(need(2**19,1.6,1,E1)),need(2**23,2.1,11,E1),need(2**23,1.7,121,E1)])
# sharper bound: relative size of the increments (see REVIEW section 4)
def Dbound(gh,W,chi,Y,H): U=W/chi; return 2*pi*gh*W*U*Y+3*pi*gh*Y*U/(2*chi)+pi*gh**3*H/2+(2*pi*gh+pi*pi/4)*H
def ang(y,eps=E1):
    best=None
    for i in range(5,96):
        g=atanh(i/100*y); S=1/y; chi=1-(S*S-1)*sinh(g)**2; W=cosh(g)**2+S*S*sinh(g)**2; H=cosh(2*g)
        if chi>0:
            M=Dbound(1/chi,W,chi,S,H)/sinh(2*g); n=need(M,exp(2*g),1,eps)
            if best is None or n<best[0]: best=(n,exp(2*g),M)
    return best
def shp(lo,hi,isy,Yfix,a,nc,eps=E1):
    H=log(hi/lo)/2; best=None
    for i in range(5,99):
        al=pi/2*i/100; b=al/H; r=b+sqrt(1+b*b); c=cos(al); Y=exp(-(log(lo*hi)/2-H*sqrt(1+b*b))) if isy else Yfix
        M=Dbound(1/c,1,c,Y,1)/sin(pi/(2*nc)); n=need(M,r,a,eps)
        if best is None or n<best[0]: best=(n,r,M)
    return best
Lb=lambda n:1+2/pi*log(n)
print("design's ellipse rho=1.6, sharper M:",Dbound(1/(1-d*sinh(e)**2),cosh(e)**2+s*s*sinh(e)**2,1-d*sinh(e)**2,s,cosh(2*e))/sinh(2*e))
for cuts in ([5/16,1],[5/16,5/9,1]):
    for zc in ([1,6],[1,sqrt(6),6]):
        tot=0
        for a,b in zip(cuts,cuts[1:]):
            c=ang(a)
            for z0,z1 in zip(zc,zc[1:]):
                y=shp(a,b,1,0,Lb(c[0]),c[0]); z=shp(z0,z1,0,1/a,Lb(c[0])*Lb(y[0]),c[0]); tot+=c[0]*y[0]*z[0]; print("  y[%.3f,%.3f] z[%.2f,%.2f]"%(a,b,z0,z1),"n_c %d rho %.2f M %.0f | n_y %d rho %.2f M %.0f | n_z %d rho %.2f M %.0f | Leb %.1f"%(*c,*y,*z,Lb(c[0])*Lb(y[0])*Lb(z[0])))
        print("total",tot)
