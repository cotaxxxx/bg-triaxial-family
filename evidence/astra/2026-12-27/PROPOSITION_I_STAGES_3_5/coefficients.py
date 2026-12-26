"""Exact rational construction of the frozen degree-18 power coefficients."""
from fractions import Fraction as F
from math import comb
import json
from pathlib import Path
N=18
M=120
U=F(1,2**53)
def power(kind,m):
    if kind=="F":
        return F(2*2**m,m*m*comb(2*m,m)) if m else F(0)
    return F(4*2**m,(m+1)*comb(2*m+2,m+1))
def data(kind):
    ts=[[1],[0,1]]
    for j in range(2,N+1):
        row=[0]*(j+1)
        for i,x in enumerate(ts[-1]):row[i+1]+=2*x
        for i,x in enumerate(ts[-2]):row[i]-=x
        ts.append(row)
    a=[sum((power(kind,m)*F((2 if j else 1)*comb(2*m,m-j),4**m)
            for m in range(j,M+1)),F(0)) for j in range(N+1)]
    # Each omitted Chebyshev coefficient is no larger than the mass of the omitted v-series.
    tail=2*power(kind,M+1)
    c=[sum((a[j]*ts[j][i] for j in range(i,N+1)),F(0)) for i in range(N+1)]
    radii=[tail*sum(abs(ts[j][i]) for j in range(i,N+1)) for i in range(N+1)]
    trunc=sum((power(kind,m)*F(2*sum(comb(2*m,m-j) for j in range(N+1,m+1)),4**m)
               for m in range(N+1,M+1)),F(0))+tail
    return c,radii,trunc
def check(path=None):
    if path is None:path=Path(__file__).with_name("coefficients.json")
    saved=json.loads(Path(path).read_text())
    for k,lim,cap in [("F",F("2.5e-16"),122),("P0",F("3.3e-15"),167)]:
        c,rad,trunc=data(k)
        vals=[float.fromhex(x) for x in saved[k]]
        if len(vals)!=19 or vals!=[float(x) for x in c]:raise ValueError("coefficients")
        err=sum(abs(F.from_float(x)-y)+r for x,y,r in zip(vals,c,rad))
        norm=sum(abs(F.from_float(x)) for x in vals)
        # exact gamma_36 for separate multiply/add; coefficient error accounted separately
        h=36*U/(1-36*U)*norm
        if not(trunc<=lim and (err+h+trunc)<=cap*U):raise ValueError("coefficient bound")
    return saved
def check_arb():
    from flint import arb as A, fmpq, ctx
    ctx.prec=128
    saved=check()
    def aa(q):return A(fmpq(q.numerator,q.denominator))
    for k,cap in (("F",122),("P0",167)):
        c,rad,trunc=data(k);vals=[F.from_float(float.fromhex(x)) for x in saved[k]]
        err=sum(abs(aa(x)-aa(y))+aa(r) for x,y,r in zip(vals,c,rad))
        norm=sum(abs(aa(x)) for x in vals)
        bound=err+aa(36*U/(1-36*U))*norm+aa(trunc)
        if not bound<=aa(cap*U):raise ValueError("Arb coefficient bound")
    return saved
if __name__=="__main__":
    out={k:[float(x).hex() for x in data(k)[0]] for k in ("F","P0")}
    print(json.dumps(out,indent=2))
