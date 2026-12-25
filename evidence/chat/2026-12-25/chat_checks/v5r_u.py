"""Audit re-implementation (plain floats, no outward rounding, no guarantee) of the revised v5 enclosure of U at fixed Gauss nodes.
Purpose: reproduce the design's table and see how far the plan reaches on every k=0 parent crossed by A=0."""
import numpy as np, itertools, sys, os
from math import factorial,comb,pi
C=[0,2.0]
for n in range(1,300): C.append(C[-1]*n*n/((n+1)*(2*n+1)))
C=np.array(C)
class I:
    __slots__=('l','h'); __array_ufunc__=None
    def __init__(s,l,h=None): s.l=np.asarray(l,float);s.h=s.l if h is None else np.asarray(h,float)
    def __add__(a,b): b=b if isinstance(b,I) else I(b);return I(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a): return I(-a.h,-a.l)
    def __sub__(a,b): return a+(-(b if isinstance(b,I) else I(b)))
    def __rsub__(a,b): return I(b)-a
    def __mul__(a,b):
        b=b if isinstance(b,I) else I(b);p=[a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h];return I(np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3])),np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3])))
    __rmul__=__mul__
    def inv(a): return I(1/a.h,1/a.l)
    def __truediv__(a,b): return a*(b.inv() if isinstance(b,I) else 1/b)
    def sq(a): m=np.maximum(abs(a.l),abs(a.h));return I(np.where((a.l<=0)&(a.h>=0),0,np.minimum(a.l**2,a.h**2)),m*m)
    def powm(a,p): return I(a.h**p,a.l**p)   # a>0, p<0
def fder(g,J):
    out=[]
    for j in range(J+1):
        k=np.arange(max(j,1),260);c=C[k].copy()
        for m in range(j): c=c*(k-m)
        e=lambda z:np.polynomial.polynomial.polyval(z,np.concatenate([np.zeros(k[0]-j),c]))
        a,b=e(1-g.h),e(1-g.l);out.append(I(a,b) if j%2==0 else I(-b,-a))
    return out
def smul(a,b,n):
    r=[]
    for k in range(n+1):
        s=I(0.)
        for i in range(k+1): s=s+a[i]*b[k-i]
        r.append(s)
    return r
def compose(F,gam,n):      # Taylor coefficients of F(g) with derivatives F[k] at g0, g=sum gam_j z^j/j!
    d=[I(0.)]+[gam[j]*(1/factorial(j)) for j in range(1,n+1)];out=[I(0.) for _ in range(n+1)];p=[I(1.)]+[I(0.)]*n
    for k in range(n+1):
        for i in range(n+1): out[i]=out[i]+F[k]*p[i]*(1/factorial(k))
        p=smul(p,d,n)
    return out
xg,wg=np.polynomial.legendre.leggauss(12)
def comp_(a,b,n): e=np.linspace(a,b,n+1);return np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*xg for i in range(n)]),np.concatenate([(e[i+1]-e[i])/2*wg for i in range(n)])
th,wt=comp_(0,pi,6);ph,wp=comp_(0,pi/2,3);TH,PH=[a.ravel() for a in np.meshgrid(th,ph,indexing='ij')];WW=np.outer(wt*np.sin(th)/2,wp/(pi/2)).ravel()
d=np.cos(TH);X=np.sin(TH)**2*np.cos(PH)**2;Y=np.sin(TH)**2*np.sin(PH)**2
def core(ax,s,t,x,n,shape=False):
    if ax==1: B=s.sq();F=(s*t).sq()
    else: B=t.sq();F=s.sq().inv()
    v0=x-d;D=v0.sq()+B*X+F*Y;N=I(d*d)+X*B.inv()+Y*F.inv();M=(D*N).powm(-.5);L=D.inv();v=v0*L;K=1-d*x
    h=[I(1.),-v]
    for j in range(2,n+1): h.append(-(2*j-1)*(v*h[j-1])-(j-1)**2*(L*h[j-2]))
    g0=K*M;g0=I(np.maximum(g0.l,0),np.minimum(g0.h,1));gam=[g0]+[M*(K*h[j]-j*d*h[j-1]) for j in range(1,n+1)]
    f=fder(g0,n+1);cof=lambda q:(q[n]*K-d*q[n-1])*float(factorial(n))
    J=cof(compose(f,gam,n))
    if not shape: return J
    phi=[g0*f[k+1]+k*f[k] for k in range(n+1)];JM=cof(compose(phi,gam,n))
    p=[I(0.),-v]
    for j in range(2,n+1): p.append(h[j]-(2*j-1)*(v*p[j-1])-(j-1)**2*(L*p[j-2]))
    dl=[I(0.)]+[M*(K*p[j]-j*d*p[j-1]) for j in range(1,n+1)];JL=cof(smul(compose(f[1:],gam,n),[dl[j]*(1/factorial(j)) for j in range(n+1)],n))
    BX=B*X;FY=F*Y;XB=X*B.inv();YF=Y*F.inv();rest=v0.sq();dd=I(d*d)
    def fr(a,b): return I(a.l/np.maximum(a.l+b.h,1e-300),a.h/np.maximum(a.h+b.l,1e-300))
    if ax==1: ds=(2*fr(BX+FY,rest)/s,-(2*fr(XB+YF,dd))/s);dt=(2*fr(FY,rest+BX)/t,-(2*fr(YF,dd+XB))/t)
    else: ds=(-(2*fr(FY,rest+BX))/s,2*fr(YF,dd+XB)/s);dt=(2*fr(BX,rest+FY)/t,-(2*fr(XB,dd+YF))/t)
    return J,[(-(a+b)*.5)*JM-a*JL for a,b in(ds,dt)]
S=lambda q:(float((WW*q.l).sum()),float((WW*q.h).sum()))
def U(ax,P,W6,R=1/16):
    s,t=I(P[0],P[1]),I(P[2],P[3]);m=((P[0]+P[1])/2,(P[2]+P[3])/2);z=I(0.)
    a0=S(core(ax,I(m[0]),I(m[1]),z,4));_,g=core(ax,s,t,z,4,True);lo,hi=a0
    for G,hw in zip(g,((P[1]-P[0])/2,(P[3]-P[2])/2)): q=S(G);m_=max(abs(q[0]),abs(q[1]))*hw;lo-=m_;hi+=m_
    r5=S(core(ax,s,t,z,5));r6=S(core(ax,s,t,I(0.,R),6))
    return lo/6-W6/2+min(0,R*r5[0]/16)+min(0,R*R*r6[0]/60),hi/6+W6/2+max(0,R*r5[1]/16)+max(0,R*R*r6[1]/60),a0[0]/6
def cell(ax,j,l,n,i,k): return [1+.55*(j+i/n),1+.55*(j+(i+1)/n),1+.625*(l+k/n),1+.625*(l+(k+1)/n)]
if __name__=="__main__":
    for ax,j,l,s,t in((1,0,2,128/87,329/128),(2,0,5,512/511,1210/256)):
        for n in(4,8,16):
            i=min(int((s-1-.55*j)/.55*n+1e-12),n-1);k=min(int((t-1-.625*l)/.625*n+1e-12),n-1);print(ax,'P(%d)'%n,'q14-like %.4f %.4f'%U(ax,cell(ax,j,l,n,i,k),.0005)[:2],' q10-like (W/6 0.09) %.4f %.4f'%U(ax,cell(ax,j,l,n,i,k),.09)[:2])
    par=[(1,0,2),(1,0,3),(1,0,4),(1,0,5),(1,1,0),(1,1,1),(1,1,2),(1,2,0),(2,0,5),(2,0,6),(2,0,7),(2,1,7),(2,2,7),(2,3,7)]
    for ax,j,l in par:
        r={}
        for n in(8,16,32):
            v=[U(ax,cell(ax,j,l,n,i,k),0.)[:2] for i in range(0,n,1 if n<32 else 5) for k in range(0,n,1 if n<32 else 5)];h=np.array([x[1] for x in v]);r[n]=(round(float(np.mean(h+.06<0)),2),round(float(np.mean(h+.0003<0)),2),round(float(h.max()),3))
        print((ax,j,l),{n:'q10 %.2f q14 %.2f worst %.3f'%x for n,x in r.items()},flush=True)
