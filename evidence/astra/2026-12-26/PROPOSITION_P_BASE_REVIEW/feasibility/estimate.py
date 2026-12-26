"""Preflight only. No pilot or interpolation evaluation."""
from flint import arb as A, acb as Z, ctx
import numpy as np
import time
ctx.prec=128
pi=A.pi()
smax=A(16)/5
alpha=9*pi/20
radii=[A(0),A(1)/4,A(3)/4,A(1023)/1024,A(1)]
def eta(j):
    return (-radii[1] if not j else radii[j]).atanh(),radii[j+1].atanh()
def params(j,d):
    s,t,b,r=Z(smax),Z(3),Z(pi/4),Z(radii[j+1])
    if d in 'ts':
        if d=='t':s,t=Z(2),Z(A(6).log()/2,alpha).exp()
        else:s=Z(smax.log()/2,alpha).exp()
        U=V=g=1/alpha.cos()
    elif d=='z':
        y=(1/smax).atanh()*9/10
        b=Z(pi/4,y)
        chi=1-(smax**2-1)*y.sinh()**2
        U=V=(y.cosh()**2+smax**2*y.sinh()**2)/chi
        g=1/chi
    else:
        y=(1/smax).atan()*9/10
        r=Z(sum(eta(j))/2,y).tanh()
        h=(smax*y.tan())**2
        U,V=(1+h)/(1-h),A(1)
        g=1/(1-(1+smax**2)*y.sin()**2).sqrt()
    return (s,t,b,r),(U,V,g)
def bound(p,limits):
    s,t,b,r=p
    U,V,g=limits
    c,f=b.cos(),b.sin()
    ans=A(0)
    for i in range(32):
        a=pi*A(2*i+1,1)/64
        x,h=a.cos(),a.sin()
        k=abs(1-r*x)
        weight=((pi*i/32).cos()-(pi*(i+1)/32).cos())/128
        for l in range(64):
            v=pi*A(2*l+1,1)/64
            y,z=h*v.cos(),h*v.sin()
            X,Y,W=c*(x-r)-f*y,s*(f*(x-r)+c*y),s*t*z
            P,Q,R=c*x-f*y,(f*x+c*y)/s,z/(s*t)
            D=abs(X*X+Y*Y+W*W).lower()
            S=abs(P*P+Q*Q+R*R).lower()
            u,n,G=U/2,V/2,g
            if D>0:u=u.min(abs(X*Y)/D)
            if S>0:n=n.min(abs(P*Q)/S)
            if D>0 and S>0:G=G.min(k/(D*S).sqrt())
            ans+=weight*k*G*(u+n)
    return 2*pi*ans/abs(r*r*(2*b).sin())
def reference(p):
    s,t,b,r=map(complex,p)
    x,w=np.polynomial.legendre.leggauss(64)
    x=x[:,None]
    v=np.arange(256)*np.pi/128
    y=np.sqrt(1-x*x)*np.cos(v)
    z=np.sqrt(1-x*x)*np.sin(v)
    c,f=np.cos(b),np.sin(b)
    X,Y,W=c*(x-r)-f*y,s*(f*(x-r)+c*y),s*t*z
    P,Q,R=c*x-f*y,(f*x+c*y)/s,z/(s*t)
    D,S=X*X+Y*Y+W*W,P*P+Q*Q+R*R
    k=1-r*x
    g=k/(np.sqrt(D)*np.sqrt(S))
    g=np.where(g.real<0,-g,g)
    B=k*g*2*np.arccos(g)/np.sqrt(1-g*g)*(X*Y/D-P*Q/S)
    return float(abs(np.sum(w[:,None]*B)/256/(r*r*np.sin(2*b))))
def up(x):return int(x.upper().ceil().unique_fmpz())
def rho(y):
    v=y+(1+y*y).sqrt()
    return A(int((v*10**9).lower().floor().unique_fmpz()))/10**9
def count(M,R,L,step=1):
    n=step
    while not (L*3072*M < R**(n-1)*(R-1)):n+=step
    return n,(L*(1+2*A(n).log()/pi)).upper()
def cost(j,M):
    nt,L=count(M['t'],rho(2*alpha/A(6).log()),A(1))
    ns,L=count(M['s'],rho(2*alpha/smax.log()),L)
    total=0
    peak=A(0)
    for k in range(ns):
        s=((1+(pi*(2*k+1)/(2*ns)).cos())*smax.log()/2).exp().upper()
        ne,F=1,L
        if j<3:
            a,b=eta(j)
            ne,F=count(M['e'],rho(A(9)/5*(1/s).atan()/(b-a)),L,1 if j else 2)
        nz,F=count(M['z'],rho((A(9)/5*(1/s).atanh()).sinh()),F)
        peak=peak.max(F)
        total+=nt*(ne if j else ne//2)*nz
    return nt,ns,total,up(peak)
if __name__=='__main__':
    start=time.process_time()
    normal=fast=0
    for j,name in enumerate('ABGF'):
        M={}
        for d in ('tsez' if j<3 else 'tsz'):
            p,u=params(j,d)
            a=time.process_time()
            m=up(bound(p,u)*1024)
            elapsed=time.process_time()-a
            y=reference(p)
            assert A(y)<A(m)/1024
            M[d]=A(m)/1024
            print(name,d,m,'/1024',y,round(elapsed,5),flush=True)
        nt,ns,N,peak=cost(j,M)
        normal+=N*[300,210,600,210][j]
        fast+=N*[300,210,135,210][j]
        print('estimate',name,nt,ns,N,peak,peak<=100)
    print('hours',normal/360000,fast/360000,'cpu',time.process_time()-start)
