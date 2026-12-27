"""Immutable design coordinates (strings/integers, not rounded decimal nodes)."""
from itertools import product
from flint import arb, ctx
from fractions import Fraction
ORDER = (12,16,20,24,28,32)
MAX_LEAVES = 65535
LIMIT = 36000
FORECAST = 200
NODES = 8512
SCOPE = "6e98fff56751a59f76c6dbb749f9f8a90ec0855d"
DESIGN = "e6cf88ebc0f8a09aaacae9edaf0c2cd1da361a6e"
DESIGN_SHA = "bc78feeed48b6dce5f91d3f3724ebf7ace51f5e4ece11e34efa4c146894f5510"
PILOT = tuple(("table", i,j,k) for i,j,k in product((0,15,16,31),(0,6,13),(0,18))) + tuple(
    ("axis", y,z,c) for y,z,c in product(("5/16","1"),(1,6),(-1,1))) + tuple(
    ("mid",y,z,0) for y,z in (("5/16",6),("1/2",3),("1",1),("1",6)))
# Within each group, increasing numeric tuple: (i,j,k), (y,z,c), (y,z).
assert len(PILOT)==36 and len(set(PILOT))==36
def q(x):
    f=Fraction(x)
    return arb(f.numerator)/f.denominator
def coordinates(p):
    group,a,b,d=p
    if group=="table":
        beta=arb.pi()*(2*a+1)/128
        c=(2*beta).cos()
        h=(2*beta).sin()
        s=(1+(arb.pi()*(2*b+1)/28).cos())*(arb(16)/5).log()/2
        t=(1+(arb.pi()*(2*d+1)/38).cos())*arb(6).log()/2
        y,z=(-s).exp(),t.exp()
        Q=beta.cos(),beta.sin()
        return c,h,y,z,Q,False,False
    y,z,c=q(a),q(b),q(d)
    axis=d in (-1,1)
    Q=((1+c)/2).sqrt(),((1-c)/2).sqrt()
    h=2*Q[0]*Q[1]
    return c,h,y,z,Q,axis,Fraction(a)==1
def routes(p):
    *_,axis,sym=coordinates(p)
    if axis: return ("primary7","reference7")
    return ("primary8","referenceA","reference7") if sym else ("primary8","referenceA")
