"""No float angle evaluation. Every input used by the native kernel is certified."""
import math
from fractions import Fraction as F
from functools import lru_cache
from flint import arb as A,acb as Z,fmpq,ctx
ctx.prec=128
PI=A.pi()
U=A(1)/2**53
REL=A(101)/100*U
EPS=A(1)/128
HALF=EPS/3200
QCHI=HALF*3/8
QPHI=HALF*3/8
ARG=A(4899)/10000 # strictly below atan(8/15)
def aa(x):
    if isinstance(x,F):return A(fmpq(x.numerator,x.denominator))
    return A(x)
def af(x):
    if not math.isfinite(x):raise ValueError("not finite binary64")
    return aa(F.from_float(x))
def need(x,msg):
    if not x:raise ValueError(msg)
def finite(x):return x.is_finite()
def mag_lo(x):
    return abs(x).lower().max(A(0))
def positive(x):
    need(finite(x) and x>0,"nonpositive divisor")
    return x
def radius(x):return A(0,abs(x).upper())
def check_rounded(x,v,scale=None,relative=False):
    need(finite(x),"nonfinite ball")
    er=abs(x-af(v)).upper()
    if relative:
        need(x>0 and er<=REL*x.lower(),"relative table radius")
    else:
        need(scale is not None and finite(scale) and scale>0 and er<=REL*scale.lower(),"absolute table radius")
    return v
def rounded(x,scale=None,relative=False):
    return check_rounded(x,float(x.mid()),scale,relative)
def hexrow(x):return [float(t).hex() for t in x]
def unhex(x):return [float.fromhex(t) for t in x]
def box(c,h):return c+A(0,abs(h).upper())
def anglebox(c,h,ext):
    return Z(box(c,h*(A(5)/4 if ext else 1)),box(A(0),3*h/4) if ext else 0)
def real_interval(l,h):return box((l+h)/2,(h-l)/2)
def squares(xs):return sum(x*x for x in xs)
def real_lo_sq(v):return sum(mag_lo(x.real)**2 for x in v)
def imag_hi_sq(v):return sum(abs(x.imag).upper()**2 for x in v)
def good(v,limit=A(1)/2):
    if not all(finite(x) for x in v):return False
    re=real_lo_sq(v);im=imag_hi_sq(v)
    return re>0 and im<=limit**2*re
def root(v):
    w=squares(v)
    need(w.real>0 if isinstance(w,Z) else w>0,"square root branch")
    return w.sqrt()
def vector(data,basis,phi):
    x,y,a,b,p,_=data
    co,si=phi.cos(),phi.sin()
    w=[co*basis[3+j]+si*basis[6+j] for j in range(3)]
    n=[co*basis[12+j]+si*basis[15+j] for j in range(3)]
    return [a*basis[j]+b*w[j] for j in range(3)],[x*basis[9+j]+y*n[j] for j in range(3)]
def coords(r,delta,z,kind):
    if kind=="surface":
        x=(2*z).cos();y=(2*z).sin();a=-z.sin();b=z.cos();p=z.sin()
        return x,y,a,b,p,(2*z).sin()
    if kind=="inner":
        sig=delta*z.sinh()/r.sqrt();h=delta*z.cosh()
        ss=1-sig*sig/4
        # ss has positive real part on the recognized boxes; h cannot include 0.
        need(ss.real>0 if isinstance(ss,Z) else ss>0,"inner sqrt")
        need(h.real>0 if isinstance(h,Z) else h>0,"inner h")
        x=1-sig*sig/2;y=sig*ss.sqrt();k=delta+r*sig*sig/2
        return x,y,(delta-sig*sig/2)/h,y/h,k/h,sig*h/(2*r.sqrt())
    x=z.cos();y=z.sin();hh=1+r*r-2*r*x
    need(hh.real>0 if isinstance(hh,Z) else hh>0,"outer sqrt")
    h=hh.sqrt();k=1-r*x
    return x,y,(x-r)/h,y/h,k/h,y/2
@lru_cache(None)
def gauss(n):
    return [A.legendre_p_root(n,i,weight=True) for i in range(n)]
@lru_cache(None)
def trig(n):
    need(n>0 and n%8==0,"Nphi")
    ang=[2*PI*i/n for i in range(n)]
    vals=[z.cos() for z in ang]+[z.sin() for z in ang]
    return vals,[rounded(v,A(1)) for v in vals]
# The standard real F,P0, with a separate analytic series near g=1.
def functions(g):
    # g is known mathematically to lie in [0,1]. For interval loss at 1,
    # evaluate the analytic continuation using positive power series.
    v=1-g
    if abs(v).upper()<A(1)/8:
        p=A(2);f=2*v;term=2*v
        for m in range(1,40):
            # F_{m+1}/F_m = m^2/((m+1)(2m+1)) times v
            term=term*v*m*m/((m+1)*(2*m+1))
            f+=term
            # derivative term via independent power of v, safe at zero
            # P coefficients recursion, term held separately below
        pt=A(2)
        for m in range(1,40):
            pt=pt*v*m/(2*m+1);p+=pt
        # |v|<1/8, ratios <1/16, absolute tail <2^-150.
        e=A(0,A(1)/2**150)
        return f+e,p+e
    need(g>-1 and g<1,"real acos domain")
    ac=g.acos()
    return ac*ac,2*ac/(1-g*g).sqrt()
def integrand(d,basis,phi,L,reference=False):
    V,N=vector(d,basis,phi);D=positive(squares(V));S=positive(squares(N))
    g=d[4]/(D*S).sqrt()
    f,p0=functions(g);G=g*p0;Phi=G-f
    if reference:
        # Original (1), explicitly form xi,u; k/D0=p/|V|.
        return [L[j]*N[j]*Phi-L[j]*(d[4]/D.sqrt())*(V[j]/D.sqrt())*G for j in range(3)]
    # Same exact nodes, K1, unscaled; scale after summation.
    return [N[j]*Phi-d[4]*G*V[j]/D for j in range(3)]
def make_basis(s,t,e,m,n):
    L=[A(1),s,s*t];out=[];floats=[]
    for vec in (e,m,n):
        for x in vec:rounded(x,A(1))
    for inv in (False,True):
        for v in (e,m,n):
            for j in range(3):
                sc=1/L[j] if inv else L[j]
                val=v[j]*sc
                out.append(val);floats.append(rounded(val,sc))
    for v in L:rounded(v,relative=True)
    return L,out,floats
def orient(lam,beta):
    sn,co=lam.sin(),lam.cos();cb,sb=beta.cos(),beta.sin()
    return (sn*cb,sn*sb,co),(-co*cb,-co*sb,sn),(-sb,cb,A(0))
