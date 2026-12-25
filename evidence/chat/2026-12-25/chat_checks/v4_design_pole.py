"""Audit planning check (ordinary floats, no guarantee): on the curve T=0, is |N| larger than the error terms the v4 design leaves for boxes touching r=1?"""
import numpy as np
from math import pi,sqrt,log
def quad(P=40,q=10,gr=3.0,Pp=16):
    x,w=np.polynomial.legendre.leggauss(q); e=np.linspace(0,1,P+1)**gr*2
    W=np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(P)]);ww=np.concatenate([(e[i+1]-e[i])/2*w for i in range(P)])
    e=np.linspace(0,pi/2,Pp+1);p=np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(Pp)]);wp=np.concatenate([(e[i+1]-e[i])/2*w for i in range(Pp)])
    A,B=np.meshgrid(W,p,indexing='ij');return A.ravel(),B.ravel(),(np.outer(ww*W/2,wp/(pi/2))).ravel()
Wq,Ph,WT=quad()
def g12(ax,s,t,r,Q=None):
    W,P,wt=Q or (Wq,Ph,WT); L=[1.,s,s*t]; i=ax-1;j=(i+1)%3;k=(i+2)%3
    mu=1-W*W/2;tr=W*np.sqrt(1-W*W/4);y=tr*np.cos(P);z=tr*np.sin(P)
    x1=(1-r)-W*W/2
    d=np.sqrt((L[i]*x1)**2+(L[j]*y)**2+(L[k]*z)**2);b=np.sqrt((mu/L[i])**2+(y/L[j])**2+(z/L[k])**2)
    kk=(1-r)+r*W*W/2;U=1/(d*b);g=np.minimum(kk*U,1.);l=L[i]**2/d**2;v=l*(-x1)
    g1=-mu*U-g*v;g2=2*mu*U*v+g*(3*v*v-l)
    th=np.arccos(g);sn=np.sqrt(np.maximum(1-g*g,1e-300));f1=np.where(1-g<1e-6,-2-2*(1-g)/3,-2*th/sn)
    f2=np.where(1-g<1e-4,2/3+(1-g)*8/15,2*(sn-th*g)/sn**3)
    return float(wt@(-mu*th**2+kk*f1*g1)),float(wt@(-2*mu*f1*g1+kk*(f2*g1**2+f1*g2)))
if __name__=="__main__":
    # check second derivative against difference of first
    a=g12(2,2.,2.,.375);b=(g12(2,2.,2.,.376)[0]-g12(2,2.,2.,.374)[0])/.002;print('check e2',a[1],b,'ref 0.506407..0.510459')
    print('check quad N',g12(2,2.5,3.,1.),g12(2,2.5,3.,1.,quad(80,12,3.,24)))
    A=2+2*pi/sqrt(3)
    for ax in(1,2):
        rows=[]
        for s in np.linspace(1,3.2,23):
            T=[(t,)+g12(ax,s,t,1.) for t in np.linspace(1,6,41)]
            for p,q in zip(T,T[1:]):
                if p[1]*q[1]<=0:
                    lo,hi=p[0],q[0];sl=p[1]
                    for _ in range(30):
                        m=(lo+hi)/2;v=g12(ax,s,m,1.)[0]
                        if v*sl>0:lo=m
                        else:hi=m
                    K=1. if ax==1 else s;C2=2*pi*K+A*K*K;C3=3*A*K*K+(4*pi+4*sqrt(3))*K**3
                    M=lambda d:C2*d/2*(1+1/sqrt(1-d))+C3*d*log(2/d)/(2*(1-d))
                    need=next((n for n in range(4,40) if M(2.**-n)<-g12(ax,s,lo,1.)[1]),None)
                    rows.append((round(s,2),round(lo,3),round(g12(ax,s,lo,1.)[1],3),round(C2/32,3),round(C2/128,3),round(C2/512,3),round(M(2.**-12),3),need))
        print('axis',ax,'s  t(T=0)  N | cap q6  cap q10  cap q14 | M at delta=2^-12 (depth 24) | smallest n with M(2^-n)<|N|')
        for r in rows:print(*r)
