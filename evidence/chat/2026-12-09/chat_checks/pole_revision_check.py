"""chat check of Astra 3d8f05a DERIVATION.md section 3 (revision).
(a) symbolic: p'', p''' formulas and norm identities, by direct differentiation of p=Lv/|Lv|
(b) numeric attack on |p''| d^2/alpha^2 <= 2/sqrt3, |p'''| d^3/alpha^3 <= 3
(c) table 3.3 recomputed with mpmath intervals, rounded up to 1e-6
"""
import sympy as sp, random, math
from mpmath import iv, mp
# (a)
r=sp.symbols('r',real=True)
l=sp.symbols('l1:4',positive=True); xi=sp.symbols('x1:4',real=True)
i=0
Lv=sp.Matrix([l[j]*(xi[j]-(r if j==i else 0)) for j in range(3)])
d=sp.sqrt(Lv.dot(Lv)); p=Lv/d
a=sp.Matrix([l[j] if j==i else 0 for j in range(3)])
c=p.dot(a); u=a-c*p; beta=a.dot(a)-c**2
p1,p2,p3=[p.diff(r,k) for k in (1,2,3)]
random.seed(1)
def num(e,sub): return [complex(z) for z in sp.Matrix(e).subs(sub).evalf(30)]
for t in range(40):
    sub={r:random.uniform(0,1)}
    sub.update({l[j]:random.uniform(.3,4) for j in range(3)})
    sub.update({xi[j]:random.uniform(-1,1) for j in range(3)})
    for lhs,rhs in ((d*p1,-u),(d**2*p2,-beta*p-2*c*u),(d**3*p3,3*((beta-2*c**2)*u-2*c*beta*p))):
        A=num(lhs,sub);B=num(rhs,sub)
        assert max(abs(x-y) for x,y in zip(A,B))<1e-12*(1+max(abs(x) for x in A)), (t,A,B)
x=sp.symbols('x')
assert sp.expand((1-x)*(1+3*x)-(sp.Rational(4,3)-3*(x-sp.Rational(1,3))**2))==0
assert sp.expand((1-x)*((1-x)**2+4*x**2)-(1-x*(5*x**2-7*x+3)))==0
assert sp.expand(5*x**2-7*x+3-(5*(x-sp.Rational(7,10))**2+sp.Rational(11,20)))==0
# norm identities with p ⟂ u, |u|^2=beta, alpha=1: beta=1-x, c^2=x
assert sp.expand((1-x)**2+4*x*(1-x)-(1-x)*(1+3*x))==0
print("(a) symbolic/numeric identities OK")
# NOTE: |(beta-2c^2)u-2c beta p|^2 = beta(beta-2c^2)^2+4c^2 beta^2 ; with alpha=1: (1-x)[(1-3x)^2+4x(1-x)]
e1=sp.expand((1-3*x)**2+4*x*(1-x)); e2=sp.expand((1-x)**2+4*x**2)
print("    third-order bracket: true",e1," Astra",e2," equal:",sp.expand(e1-e2)==0)
# (b)
import numpy as np
rng=np.random.default_rng(7); m2=m3=0
f2=sp.lambdify((r,*l,*xi),(d**2*p2).T.tolist()[0]); f3=sp.lambdify((r,*l,*xi),(d**3*p3).T.tolist()[0])
for t in range(200000):
    L=rng.uniform(.2,5,3); z=rng.normal(size=3); z/=np.linalg.norm(z); rr=rng.uniform(0,1)
    al=L[0]
    m2=max(m2,np.linalg.norm(f2(rr,*L,*z))/al**2); m3=max(m3,np.linalg.norm(f3(rr,*L,*z))/al**3)
print("(b) max |p''|d^2/a^2 = %.6f (bound %.6f); max |p'''|d^3/a^3 = %.6f (bound 3)"%(m2,2/math.sqrt(3),m3))
assert m2<=2/math.sqrt(3)+1e-9 and m3<=3+1e-9
# (c)
mp.dps=65; iv.dps=65
def up6(v):
    from fractions import Fraction as F
    import mpmath
    q=mpmath.ceil(mpmath.mpf(v.b)*10**6); return str(int(q)).rjust(7,'0')
def tab(K,old):
    K=iv.mpf(K); pi=iv.pi; s3=iv.sqrt(3)
    if old: C2=2*pi*K+(2+4*pi)*K**2; C3=3*(2+4*pi)*K**2+(31*pi+24)*K**3
    else: C2=2*pi*K+(2+2*pi/s3)*K**2; C3=3*(2+2*pi/s3)*K**2+(4*pi+4*s3)*K**3
    row=[up6(C2),up6(C3)]
    for n in (2,3,4,5):
        dl=iv.mpf(1)/10**n; r0=1-dl
        row.append(up6(C2*dl/2*(1+1/iv.sqrt(r0))+C3*dl/(2*r0)*iv.log(2/dl)))
    caps=[up6(C2*(iv.mpf(1)/2**k)/2) for k in (6,10)]
    return row,caps
for K in (1,iv.mpf(16)/5):
    for old in (True,False): print("(c)",K.a if hasattr(K,'a') else K,"old" if old else "new",*tab(K,old))
