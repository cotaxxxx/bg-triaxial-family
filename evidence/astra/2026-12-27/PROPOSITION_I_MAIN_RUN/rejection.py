"""Frozen negative tests: a rejection is required, not an exception swallowed as PASS."""
from geometry import *
from cert import *
from points import point
from coefficients import check_arb
from fractions import Fraction as F
import json,ast
from pathlib import Path
def run():
    results=[]
    def reject(name,fn):
        try:
            fn()
        except ValueError:
            results.append((name,"REJECT"));return
        raise RuntimeError("expected rejection: "+name)
    def accept(name,fn):
        fn();results.append((name,"ACCEPT"))
    def testgood(v):need(good(v,A(3)/5),"bad ratio")
    for l,h in [(-1,1),(-1,3),(-3,1)]:
        reject(f"real crosses {l},{h}",lambda l=l,h=h:testgood([Z(real_interval(A(l),A(h)),A("0.4"))]))
    reject("three zero crossing",lambda:testgood([Z(A(0,1),A("0.1"))]*3))
    reject("two crossing large imaginary",lambda:testgood([Z(A(0,1),A(1)),Z(A(0,1),A(1)),Z(A(1),A(1))]))
    accept("normal ratio",lambda:testgood([Z(A(1),A("0.1"))]))
    for x in [A(0),A(-1),A(0,1)]:
        reject("nonpositive divisor "+str(x),lambda x=x:positive(x))
    reject("sigma=2",lambda:positive(1-A(2)**2/4))
    R=A(9)/10;delta=A(1)/10
    reject("inner coordinate reaches sigma=2",lambda:coords(R,delta,(2*R.sqrt()/delta).asinh(),"inner"))
    accept("positive divisor",lambda:positive(A(1)))
    reject("Kbar denominator",lambda:positive(A(16)/25-A(16)/25))
    d=F(1,2**50)
    reject("gap",lambda:cover1([(F(0),F(1,2)),(F(1,2)+d,F(1))]))
    reject("overlap",lambda:cover1([(F(0),F(1,2)),(F(1,2)-d,F(1))]))
    reject("endpoint",lambda:cover1([(F(0),F(1)-d)]))
    accept("normal cover",lambda:cover1([(F(0),F(1,2)),(F(1,2),F(1))]))
    P=point(4);c=A(1)/100;H=A(53)/100*c
    # avoid equality ambiguity in Arb enclosure
    accept("normal surface patch",lambda:panel(P,"surface",c,H*A("0.99"),False))
    reject("surface width x1.05",lambda:panel(P,"surface",c,H*A("1.05"),False))
    reject("R2-1 old 0.5315",lambda:panel(P,"surface",A(1)/10000,A("0.5315")/10000,False))
    D=coords(P["r"],P["delta"],A("0.1"),"surface");N=phi_n(P,D)
    def rowcheck(n):need(n==phi_n(P,D) and phi_error(P,D,n)<=QPHI*P["q3"]/A("1.001"),"Nphi")
    accept("normal phi",lambda:rowcheck(N))
    reject("Nphi minus8",lambda:rowcheck(N-8))
    bad=dict(P,Kbar_exact=F(1,2),Kbar=A(1)/2)
    reject("K exceeds group",lambda:panel(bad,"surface",c,H/2,False))
    # Old and new outer h lower claim; old is too large to certify.
    r=A("0.76");c=A("2.66805");H=A("0.47354");x0=(abs(c)-5*H/4).max(A(0))
    old=1+r*r-2*r*(3*H/4).cosh()*x0.cos();new=1+r*r-2*r*x0.cos()
    def lower_claim(h):need(h<=new,"old lower not justified")
    reject("old exterior h lower",lambda:lower_claim(old))
    accept("new exterior h lower",lambda:lower_claim(new-A(1)/2**80))
    # These tags are admission tests of certificates, not alternative computations.
    def kappa_claim(tag,b):need(tag=="cosh_eta_Z" and b<1,"uncorrected kappa certificate")
    reject("I-1 unscaled ratio",lambda:kappa_claim("Z",A(45)/248))
    accept("scaled kappa certificate",lambda:kappa_claim("cosh_eta_Z",A(1)/10))
    def shape_derivative(v):need(v>=A(2)*A(2).sqrt(),"old complex shape derivative bound")
    reject("I-2 bound1",lambda:shape_derivative(A(1)))
    accept("complex shape conservative bound",lambda:shape_derivative(A(3)))
    # actual local ratio from I-3, orientation with m flipped by phi=pi
    E,M,n=orient(A("0.034"),A(0));L,B,Bf=make_basis(A(16)/5,A(6),E,M,n)
    bad=dict(P,L=L,basis=B,Kbar=A(96)/5,r=A(1),delta=A(0))
    reject("I-3 old sphere protrusion",lambda:need(box_g(bad,"surface",Z(A("-0.024"),A("0.0129")),Z(PI),A(3)/5,True) is not None,"old psi"))
    accept("normal surface complex box",lambda:need(box_g(bad,"surface",Z(A("0.1")),Z(A(0)),A(3)/5,False) is not None,"normal psi"))
    badp=A(A(1)/2**100,A(1)/2**101)
    reject("R2-3 small wide p",lambda:check_rounded(badp,2.0**-100,relative=True))
    accept("exact positive p",lambda:check_rounded(A(1)/2**100,2.0**-100,relative=True))
    accept("zero absolute component",lambda:check_rounded(A(0),0.0,A(1)))
    reject("NaN",lambda:check_rounded(A(1),float("nan"),relative=True))
    reject("inf",lambda:check_rounded(A(1),float("inf"),relative=True))
    # Ban direct abs(...).lower() outside the one helper.
    for file in Path(__file__).resolve().parent.glob('*.py'):
        tree=ast.parse(file.read_text())
        sites=[]
        for node in ast.walk(tree):
            if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr=='lower':
                v=node.func.value
                if isinstance(v,ast.Call) and isinstance(v.func,ast.Name) and v.func.id=='abs':sites.append(node.lineno)
        if file.name=='geometry.py':
            need(len(sites)==1 and any(isinstance(n,ast.FunctionDef) and n.name=='mag_lo' and n.lineno<=sites[0]<=n.end_lineno for n in ast.walk(tree)), 'mag_lo inventory')
        else:need(not sites,'direct magnitude lower')
    check_arb();results.append(('magnitude lower inventory','PASS'))
    return results
if __name__=="__main__":print(json.dumps(run(),indent=2))
