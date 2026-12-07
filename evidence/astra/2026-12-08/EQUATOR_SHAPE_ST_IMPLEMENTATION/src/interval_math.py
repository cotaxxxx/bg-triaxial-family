"""Unchanged 128-bit outward rational arithmetic from the registered runner."""
import hashlib, json, os, tempfile
from fractions import Fraction as F

def rounded(x,up):
    if not x:return F(0)
    e=x.numerator.bit_length()-x.denominator.bit_length()
    if abs(x)<F(2)**e:e-=1
    unit=F(2)**(e-127); a=x/unit
    return (-(-a.numerator//a.denominator) if up else a.numerator//a.denominator)*unit
def ri(a,b):return (rounded(a,False),rounded(b,True))
def add(A,B):return ri(A[0]+B[0],A[1]+B[1])
def mul(A,B):
    a=[x*y for x in A for y in B];return ri(min(a),max(a))
def intersect(*iv):
    a,b=max(q[0] for q in iv),min(q[1] for q in iv)
    if a>b:raise RuntimeError(f'INCONSISTENT: {a} > {b}')
    return a,b
def encode(x):
    if not x:return ['0',0]
    n=x.numerator;ex=1-x.denominator.bit_length()
    while n%2==0:n//=2;ex+=1
    return [str(n),ex]
def ivjson(iv):return [encode(x) for x in iv]
def unpack(ab):return tuple(F(int(n))*F(2)**e for n,e in ab)
def idigest(obj):return hashlib.sha256(json.dumps(obj,separators=(',',':')).encode()).hexdigest()
def atomic(path,s):
    with tempfile.NamedTemporaryFile(mode='w',dir=path.parent,prefix=path.name+'.',delete=False) as tmp:
        tmp.write(s);name=tmp.name
    os.replace(name,path)
def arr(b):return [str(v) for ab in b for v in ab]
