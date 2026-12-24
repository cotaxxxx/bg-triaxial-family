"""Audit estimate (ordinary floating point, no guarantee) for the common-kernel design 972b526.
e''(s,t,r) on an axis: integrand coded afresh; derivatives in (s,t,r) by truncated multivariate Taylor arithmetic.
For each entry box: true centre value, gradient, Hessian (signed integrals) and the angle-wise absolute integrals,
which give the first-order width of an enclosure that takes the range at each angle before integrating."""
import numpy as np, itertools, sys
from fractions import Fraction as F
from math import factorial
D=4                                   # total order in (ds,dt,dr)
IDX=[a for a in itertools.product(range(D+1),repeat=3) if sum(a)<=D]; POS={a:i for i,a in enumerate(IDX)}
PAIR=[(i,j,POS[tuple(x+y for x,y in zip(a,b))]) for i,a in enumerate(IDX) for j,b in enumerate(IDX) if sum(a)+sum(b)<=D]
def con(v,n): z=np.zeros((len(IDX),n)); z[0]=v; return z
def mul(a,b):
    c=np.zeros_like(a)
    for i,j,k in PAIR: c[k]+=a[i]*b[j]
    return c
def comp(a,der):                      # f(a) with der[j]=f^(j)(a0)
    d=a.copy(); d[0]=0; out=con(der[0],a.shape[1]); p=con(1.0,a.shape[1])
    for j in range(1,D+1): p=mul(p,d); out+=p*der[j]/factorial(j)
    return out
def pw(a,q):
    x=a[0]; der=[];c=1.0
    for j in range(D+1): der.append(c*x**(q-j)); c*=q-j
    return comp(a,der)
C=[0,2.0]
for n in range(1,400): C.append(C[-1]*n*n/((n+1)*(2*n+1)))
def fder(g):
    z=1-g; out=[]
    for j in range(D+1):
        s=np.zeros_like(g)
        for n in range(max(j,1),400):
            t=C[n]
            for m in range(j): t*=n-m
            s+=t*z**(n-j)
        out.append((-1)**j*s)
    return out
def nodes(a,b,P,q,gr):
    x,w=np.polynomial.legendre.leggauss(q); e=np.linspace(0,1,P+1)**gr*(b-a)+a
    return np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(P)]),np.concatenate([(e[i+1]-e[i])/2*w for i in range(P)])
def ints(ax,s,t,r,P=14,q=8):
    w,ww=nodes(0,2,P,q,1.5); ph,wp=nodes(0,np.pi/2,max(4,P//2),q,1.0)
    W,Ph=[z.ravel() for z in np.meshgrid(w,ph,indexing='ij')]; wt=np.outer(ww*w/2,wp/(np.pi/2)).ravel()
    n=W.size; i=ax-1; j=(i+1)%3; k=(i+2)%3; mu=1-W*W/2; tr=W*np.sqrt(1-W*W/4)
    xi=[None]*3; xi[i]=mu; xi[j]=tr*np.cos(Ph); xi[k]=tr*np.sin(Ph)
    S=con(s,n);S[POS[(1,0,0)]]=1; T=con(t,n);T[POS[(0,1,0)]]=1; R=con(r,n);R[POS[(0,0,1)]]=1
    S2=mul(S,S); L2=[con(1.0,n),S2,mul(S2,mul(T,T))]
    d2=con(0.,n); b2=con(0.,n)
    for a in range(3):
        v=con(xi[a],n)-(R if a==i else 0); d2+=mul(L2[a],mul(v,v)); b2+=mul(pw(L2[a],-1.0),con(xi[a]**2,n))
    kk=con(1.0,n)-mul(R,con(mu,n)); g=mul(kk,mul(pw(d2,-.5),pw(b2,-.5))); g[0]=np.minimum(g[0],1.0)
    J=mul(kk,comp(g,fder(g[0]))); res={}
    for a in itertools.product(range(3),repeat=3):   # derivative a of J''
        if sum(a)<=2:
            m=(a[0],a[1],a[2]+2); v=J[POS[m]]*factorial(m[0])*factorial(m[1])*factorial(m[2]); res[a]=(float(wt@v),float(wt@abs(v)))
    return res
U=[(1,0,0),(0,1,0),(0,0,1)]
add=lambda a,b:tuple(x+y for x,y in zip(a,b))
sites=[("site0 (2,3,6,8)",2,{9:("117/40","479/160","81/16","329/64","1/2","65/128"),12:("117/40","947/320","81/16","653/128","1/2","129/256")},{9:(-.315897,.101420),12:(-.208863,.000674)}),
("site1 (2,2,5,10)",2,{9:("19/8","391/160","71/16","289/64","83/128","21/32"),12:("19/8","771/320","71/16","573/128","167/256","21/32")},{9:(-.497524,.030693),12:(-.368101,-.100922)}),
("site2 (1,0,1,13)",1,{9:("51/40","43/32","31/16","129/64","109/128","55/64"),12:("51/40","419/320","31/16","253/128","109/128","219/256")},{9:(-1.082488,-.269107),12:(-.937548,-.419592)})]
if __name__=="__main__":
    a=ints(2,2.,2.,0.375); print("check e2(ax2,2,2,3/8)=%.6f in [0.506407,0.510459]"%a[0,0,0][0]); a=ints(1,3.2,6.,0.375); print("check e2(ax1,16/5,6,3/8)=%.6f in [-0.304621,-0.304261]"%a[0,0,0][0])
    for name,ax,bx,old in sites:
        for d in (9,12):
            b=[float(F(x)) for x in bx[d]]; c=[(b[2*i]+b[2*i+1])/2 for i in range(3)]; h=[(b[2*i+1]-b[2*i])/2 for i in range(3)]
            I=ints(ax,*c); I2=ints(ax,*c,P=20,q=8)
            v=I2[0,0,0][0]; gr=[I2[u][0] for u in U]; ga=[I2[u][1] for u in U]
            H=[[I2[add(u,w)][0] for w in U] for u in U]; Ha=[[I2[add(u,w)][1] for w in U] for u in U]
            nat=sum(h[i]*ga[i] for i in range(3)); meas=(old[d][1]-old[d][0])/2
            idealC1=v+sum(h[i]*(abs(gr[i])+sum(h[k]*abs(H[i][k]) for k in range(3))) for i in range(3))
            f=meas/nat
            fat=[sum(h[k]*Ha[i][k] for k in range(3)) for i in range(3)]
            C1=[v+sum(h[i]*(abs(gr[i])+m*fat[i]) for i in range(3)) for m in (1,f,2*f)]
            R2=[sum(h[i]*h[k]*Ha[i][k] for i in range(3) for k in range(3))/2*m for m in (1,f,2*f)]
            lin=v+sum(h[i]*abs(gr[i]) for i in range(3))
            print(f"\n{name} depth {d}: e2(centre)={v:.5f} (quad change {abs(v-I[0,0,0][0]):.1e})  grad={np.round(gr,3)}  |Hess| max={np.abs(H).max():.2f}  abs-integral Hess max={np.max(Ha):.1f}")
            print(f"  angle-wise natural half width, first order {nat:.4f}; measured {meas:.4f}; factor f={f:.2f}")
            print(f"  C1 upper end: ideal {idealC1:.4f}; gradient fat x1 {C1[0]:.4f}, x f {C1[1]:.4f}, x 2f {C1[2]:.4f};   C2 upper end: x1 {lin+R2[0]:.4f}, x f {lin+R2[1]:.4f}, x 2f {lin+R2[2]:.4f}")
