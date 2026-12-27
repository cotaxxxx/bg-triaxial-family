"""Generic validated interval primitives; no integrand formulas here."""
from flint import arb, acb, ctx, fmpq
from functools import lru_cache
from math import comb, factorial, prod
from fractions import Fraction
def need(v,s):
    if not v: raise ValueError(s)
def a(x):
    if isinstance(x,Fraction): return arb(fmpq(x.numerator,x.denominator))
    return arb(x)
def square(x):
    if isinstance(x,acb):
        return acb(square(x.real)-square(x.imag),2*x.real*x.imag)
    # squared endpoints rather than interval multiplication, including zero
    lo=x.abs_lower(); hi=x.abs_upper()
    return (lo*lo).union(hi*hi)
def mag(x): return x.abs_upper()
def widen(x,r): return x+arb(0,r.upper())
def clipg(x):
    need(x.is_finite(),"nonfinite g")
    return x.intersection(arb(1)/2+arb(0,arb(1)/2))
def dy(x):
    need(x.is_exact() and x.is_finite(),"nonexact endpoint")
    m,e=x.man_exp()
    return [str(m),int(e)]
def bounds(x):
    need(x.is_finite(),"nonfinite interval")
    return [dy(x.lower()),dy(x.upper())]
def undy(x):
    m,e=x
    return arb(int(m))*arb(2)**e
def from_bounds(x):
    return undy(x[0]).union(undy(x[1]))
def rb(mid,rad): return arb(a(mid),a(rad).upper())
def tail(N,j):
    # 4 * derivative^j[(u/2)^(N+1)/(1-u/2)] at u=1.
    return arb(2)**(2-N)*sum(comb(j,k)*prod(range(N+2-k,N+2))*factorial(j-k) for k in range(j+1))
@lru_cache(None)
def gl(n,prec):
    need(ctx.prec==prec,"precision cache")
    roots=[arb.legendre_p_root(n,k,weight=True) for k in reversed(range(n))]
    need(all(x>-1 and x<1 and w>0 for x,w in roots),"Gauss roots/weights")
    need(all(x<y for (x,w),(y,v) in zip(roots,roots[1:])),"Gauss ordering")
    need(sum(w for x,w in roots).contains(2),"Gauss normalization")
    return tuple(roots)
def certify(A,B,g):
    for label,val,cut in (("Re A",A.real,0),("Re B",B.real,0),("Re g",g.real,-arb(1)/2)):
        if not val.is_finite() or not val>cut: raise ArithmeticError(label)
    return dict(A=dy(A.real.lower()), B=dy(B.real.lower()),g=dy(g.real.lower()))
def check_den(A,B):
    if not A.real.is_finite() or not A.real>0: raise ArithmeticError("Re A")
    if not B.real.is_finite() or not B.real>0: raise ArithmeticError("Re B")
