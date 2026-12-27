# the design's formulas (5)-(9), coded from DESIGN.md; c,h,y,z may be complex. Float only.
import numpy as np
from numpy.polynomial.legendre import leggauss
def f3(g):
    g=np.asarray(g,complex); u=1-g; small=abs(u)<.3
    f=np.zeros(g.shape,complex);f1=f.copy();f2=f.copy();f3_=f.copy()
    a=2.; us=np.where(small,u,0)
    for n in range(1,60):
        f+=a*us**n; f1-=a*n*us**(n-1); f2+=(a*n*(n-1)*us**(n-2) if n>1 else 0); f3_-=(a*n*(n-1)*(n-2)*us**(n-3) if n>2 else 0); a*=n*n/((n+1)*(2*n+1))
    gb=np.where(small,0,g); w=np.sqrt(1-gb*gb); ac=np.arccos(gb); b1=-2*ac/w; b2=(2+gb*b1)/(1-gb*gb); b3=(3*gb*b2+b1)/(1-gb*gb)
    return tuple(np.where(small,p,q) for p,q in ((f,ac*ac),(f1,b1),(f2,b2),(f3_,b3)))
def grid(nm,nf):
    x,w=leggauss(nm); ps=(x+1)*np.pi/4; w=w*np.pi/4; ph=np.pi*(np.arange(nf)+.5)/nf
    P,F=np.meshgrid(ps,ph,indexing='ij'); return P,F,(w*np.sin(2*ps))[:,None]/nf
def setup(P,F):
    s,c=np.sin(P),np.cos(P); return s,(np.cos(2*P),np.sin(2*P)*np.cos(F),np.sin(2*P)*np.sin(F)),(-s,c*np.cos(F),c*np.sin(F))
def abm(c,w,y,z,u,v):
    d=1/y**2-1
    A=v[0]**2+v[1]**2+z*z*v[2]**2-y*y/2*(d*((1-c)*v[0]**2+(1+c)*v[1]**2)+2*w*v[0]*v[1])
    B=u[0]**2+u[1]**2+u[2]**2/z**2+.5*(d*((1-c)*u[0]**2+(1+c)*u[1]**2)+2*w*u[0]*u[1])
    return A,B,u[0]+.5*(d*(1-c)*u[0]+w*u[1])
def F1(s,A,B,M,D):
    g=s/np.sqrt(A+0j)/np.sqrt(B+0j); f,p1,p2,_=f3(g); G=-g*p1; Gp=-p1-g*p2; Ph=G-f; Pp=Gp-p1; P=s*s/A; dA,dB,dM=D
    dg=-g/2*(dA/A+dB/B); return dM*Ph+M*Pp*dg-P*dA/A*G+P*Gp*dg
def F2(s,A,B,M,D):   # second derivative along D (A,B,M affine)
    g=s/np.sqrt(A+0j)/np.sqrt(B+0j); f,p1,p2,p3=f3(g); G=-g*p1; Gp=-p1-g*p2; Gq=-2*p2-g*p3; Pp=Gp-p1; Pq=Gq-p2; P=s*s/A; a,b,m=D[0]/A,D[1]/B,D[2]
    g1=-g/2*(a+b); g2=-g1*0+g*((a+b)**2/4+(a*a+b*b)/2)
    return 2*m*Pp*g1+M*(Pq*g1**2+Pp*g2)+2*P*a*a*G-2*P*a*Gp*g1+P*(Gq*g1**2+Gp*g2)
def dirs(y,u,v): return (y*y*(v[0]**2-v[1]**2)/2,(u[1]**2-u[0]**2)/2,-u[0]/2),(-y*y*v[0]*v[1],u[0]*u[1],u[1]/2)
def R(c,h,y,z,nm=60,nf=160):
    P,F,W=grid(nm,nf); s,u,v=setup(P,F); A,B,M=abm(c,(1/y**2-1)*h,y,z,u,v); g=s/np.sqrt(A+0j)/np.sqrt(B+0j); f,p1,_,_=f3(g); G=-g*p1
    return (W*(M*(G-f)+s*s/A*G)).sum()
def K8(c,h,y,z,nm=60,nf=160,ab=False):
    P,F,W=grid(nm,nf); s,u,v=setup(P,F); X=abm(c,(1/y**2-1)*h,y,z,u,v); Dc,Dw=dirs(y,u,v); I=-2*F1(s,*X,Dc)+2*c/h*F1(s,*X,Dw)
    return ((W*I).sum(),(W*abs(I)).sum()) if ab else (W*I).sum()
def K7(c,h,y,z,nm=60,nf=160,nt=12):
    P,F,W=grid(nm,nf); s,u,v=setup(P,F); d=1/y**2-1; Dc,Dw=dirs(y,u,v); K=-2*(W*F1(s,*abm(c,d*h,y,z,u,v),Dc)).sum(); x,w=leggauss(nt)
    for a,b in zip(x,w): K+=2*c*d*b/2*(W*F2(s,*abm(c,(a+1)/2*d*h,y,z,u,v),Dw)).sum()
    return K
