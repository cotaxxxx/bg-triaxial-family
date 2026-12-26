"""Frozen test mesh, independent of future point counts or any W3 value."""
from geometry import *
from fractions import Fraction as F
# User approved the upper ends of §6.2 ranges and 48/88 for table II.
SHAPES=[(F(1),F(1)),(F(1),F(6)),(F(16,5),F(1)),(F(16,5),F(9,4)),(F(16,5),F(6))]
COUNTS=dict(t=12,s=15,alpha=48,klo=74,khi=88,z=45,lam=48,eta=88)
def roots(lo,hi,n):
    return [(lo+hi)/2+(hi-lo)/2*(PI*(2*i+1)/(2*n)).cos() for i in reversed(range(n))]
def positive_roots(hi,n):return roots(-hi,hi,n)[n//2:]
def grid(s,t):
    # shared t=9/4 boundary is assigned to lower group for the test IDs only.
    high=t>F(9,4)
    h=aa(F(24,25) if high else F(4,5));limit=h.atanh()
    m1=292000 if high else 131000;m2=230000 if high else 25000
    # dyadic downward rounding of the layer widths
    def width(m):
        n=int(((EPS/m).sqrt().lower()*2**48).floor().unique_fmpz())
        w=aa(F(n,2**48));need(w>0 and w*w*m<=EPS,"width");return w
    w1,w2=width(m1),width(m2)
    alpha=positive_roots(limit,COUNTS["alpha"])
    k0=[x.tanh() for x in positive_roots((A(3)/4).atanh(),COUNTS["klo"])]
    k1=[x.tanh() for x in roots((A(3)/4).atanh(),(1-16*w1).atanh(),COUNTS["khi"])]
    lam=positive_roots((aa(F(7,24) if high else F(3,4))).atan(),COUNTS["lam"])
    eta=[x.tanh() for x in roots(limit,(1-16*w2).atanh(),COUNTS["eta"])]
    # eta nodes are fixed even though the specified eight tests use the r=1 and r=1-w faces.
    return alpha,k0,k1,lam,eta,w1,w2
def kbar(K):
    n=0
    while min(F(96,5),F(23,20)**n)<K:n+=1
    return min(F(96,5),F(23,20)**n)
def point(i):
    si,j=divmod(i,8);s,t=SHAPES[si];a,k0,k1,la,et,w1,w2=grid(s,t)
    beta=(PI*(2*((7*i)%45)+1)/(2*45))/2
    surface=False
    if j in (5,6):
        lam=la[-1] if j==5 else la[0]
        delta=A(0) if j==5 else w2
        r=1-delta;surface=j==5
        q3=r*lam.cos()
        e,m,n=orient(lam,beta)
    else:
        alpha=[a[0],a[0],a[-1],a[len(a)//2],a[len(a)//2],None,None,a[0]][j]
        if j==0:k=k0[0]
        elif j in (1,3):k=1-w1
        elif j==2:
            k=min([k0[-1],k1[0]],key=lambda z:float(abs(z-A(3)/4).mid()))
        elif j==4:k=A(1);surface=True
        else:
            sr=alpha.tanh();cs=1/alpha.cosh()
            candidates=k0+k1
            above=[z for z in candidates if (sr*sr+(z*cs)**2).sqrt()>A(3)/4]
            need(above,"r=3/4 upper node")
            k=above[0]
        q3=alpha.tanh();qperp=k/alpha.cosh()
        r=(q3*q3+qperp*qperp).sqrt() if not surface else A(1)
        delta=(1-k)*(1+k)/(alpha.cosh()**2*(1+r)) if not surface else A(0)
        lam=(qperp/q3).atan()
        e,m,n=orient(lam,beta)
    need(q3>0 and r>0,"point position")
    L,basis,native=make_basis(aa(s),aa(t),e,m,n)
    return dict(id=i,L=L,basis=basis,native=native,frame=(e,m,n),q3=q3,r=r,delta=delta,
                Kbar=aa(kbar(s*t)),Kbar_exact=kbar(s*t),surface=surface,shape=(s,t))
def ranges(P):
    if P["surface"]:return [("surface",A(0),PI/2)]
    r=P["r"];delta=P["delta"]
    if r<=A(3)/4:return [("outer",A(0),PI)]
    need(r>A(3)/4,"ambiguous cut")
    return [("inner",A(0),(r.sqrt()/delta).asinh()),("outer",PI/3,PI)]
