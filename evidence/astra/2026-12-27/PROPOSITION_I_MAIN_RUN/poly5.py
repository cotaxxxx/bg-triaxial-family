"""Same common-X Chebyshev representation for numerical tables and mock.
Exact int64 storage on 2^-48 grid; Arb transforms, no float proof arithmetic.
"""
import numpy as np
from flint import arb_mat
from geometry import *
from fractions import Fraction as F
from functools import lru_cache
SCALE=2**48
CHUNK=512
def centre(W,tol):
    n=int((W.mid()*SCALE).floor().unique_fmpz())
    if not abs(W-aa(F(n,SCALE))).upper()<=tol:n+=1
    need(abs(W-aa(F(n,SCALE))).upper()<=tol,'point centre halfwidth')
    need(-(2**63)<n<2**63,'integer centre range');return n
@lru_cache(None)
def matrix(n,check=False):
    theta=[PI*(2*j+1)/(2*n) for j in range(n)]
    x=[a.cos() for a in theta]
    return arb_mat([[(x[j].chebyshev_t(k) if check else (theta[j]*k).cos())*(2 if k else 1)/n
                    for j in range(n)] for k in range(n)])
def intball(v):
    v=A(v);n=int(v.mid().floor().unique_fmpz())
    if not abs(v-n)<1:n+=1
    need(abs(v-n)<1 and -(2**63)<n<2**63,'coefficient rounding')
    return n
def apply_axis(X,axis,M,tick):
    """Stream blocks of columns: no Arb array of entire 5D tensor."""
    B=np.moveaxis(X,axis,0);n=B.shape[0];shape=B.shape[1:]
    Y=np.empty(B.shape,dtype=np.int64);N=int(np.prod(shape,dtype=np.int64))
    for i in range(0,N,CHUNK):
        tick();idx=np.unravel_index(np.arange(i,min(N,i+CHUNK)),shape)
        cols=B[(slice(None),*idx)]
        R=M*arb_mat([[int(a) for a in row] for row in cols])
        out=np.array([[intball(v) for v in row] for row in R.tolist()],dtype=np.int64)
        Y[(slice(None),*idx)]=out
    return np.moveaxis(Y,0,axis)
def transform(X,axis,tick,check=False):
    return apply_axis(X,axis,matrix(X.shape[axis],check),tick)
def mirror(X,axis):
    return np.concatenate((X,np.flip(X,axis=axis)),axis=axis)
def even_zero(X,axis,err_units):
    sl=[slice(None)]*X.ndim;sl[axis]=slice(1,None,2);sl=tuple(sl)
    need(np.all(np.abs(X[sl])<=err_units),'nonzero odd modes')
    X[sl]=0;return X
def padded(rows):
    """Pad already-transformed arrays, NOT sample arrays."""
    dim=[max(r.shape[i] for r in rows) for i in range(rows[0].ndim)]
    out=np.zeros((len(rows),*dim),dtype=np.int64)
    for i,r in enumerate(rows):out[(i,*[slice(0,n) for n in r.shape])]=r
    return out
def roll_error(d):return 2**d-1
def evaluate(C,X,err_units):
    need(C.ndim==len(X),'polynomial axes')
    T=[]
    for n,x in zip(C.shape,X):
        # The actual X is known in [-1,1]; bound via extrema, not unstable interval recurrence.
        l=max(F(-1),F(int((x.lower()*SCALE).floor().unique_fmpz()),SCALE))
        h=min(F(1),F(int((x.upper()*SCALE).ceil().unique_fmpz()),SCALE))
        T.append([real_interval(aa(F(u,SCALE)),aa(F(v,SCALE))) for u,v in basis(n,l,h)])
    out=A(0)
    for ix in zip(*np.nonzero(C)):
        v=A(int(C[ix]))
        for i,k in enumerate(ix):v*=T[i][k]
        out+=v
    return out/SCALE+radius(aa(F(C.size*err_units,SCALE)))
@lru_cache(65536)
def basis(n,l,h,check=False):
    need(F(-1)<=l<=h<=F(1),'X box')
    x,y=aa(l),aa(h);out=[(SCALE,SCALE)]
    for k in range(1,n):
        vals=[(v.chebyshev_t(k) if check else (k*v.acos()).cos()) for v in (x,y)]
        lo=min(int((v.lower()*SCALE).floor().unique_fmpz()) for v in vals)
        hi=max(int((v.upper()*SCALE).ceil().unique_fmpz()) for v in vals)
        for m in range(1,k):
            v=(PI*m/k).cos()
            if not (v<x or v>y):
                if m%2:lo=-SCALE
                else:hi=SCALE
        out.append((max(-SCALE,lo),min(SCALE,hi)))
    return out
def multiply(a,b):
    p=[x*y for x in a for y in b];return min(p),max(p)
class Poly:
    def __init__(self,C,err_units,check=False):
        self.shape=C.shape;self.check=check;self.tail=C.size*err_units
        # Trial-only threshold 2^-36; exact L1 tail included, no sign-based selection.
        keep=np.abs(C)>=SCALE//2**36
        # block sum using Python integers (no int64 overflow), including dropped coefficients
        self.tail+=sum(int(abs(c)) for c in C[~keep])
        self.terms=[(ix,int(C[ix])) for ix in zip(*np.nonzero(keep))]
    def bound(self,B):
        bs=[basis(n,l,h,self.check) for n,(l,h) in zip(self.shape,B)]
        lo=hi=0
        for ix,c in self.terms:
            p=(1,1)
            axes=range(len(ix)-1,-1,-1) if self.check else range(len(ix))
            for j in axes:p=multiply(p,bs[j][ix[j]])
            lo+=c*p[c<0];hi+=c*p[c>=0]
        D=SCALE**(len(B)+1)
        return F(lo,D)-F(self.tail,SCALE),F(hi,D)+F(self.tail,SCALE)
def restrict_matrix(n,L,H,check=False):
    """T_j((L+H)/2+(H-L)X/2), then Chebyshev transform on X."""
    x=[(L+H)/2+(H-L)/2*(PI*(2*i+1)/(2*n)).cos() for i in range(n)]
    V=arb_mat([[v.chebyshev_t(j) for j in range(n)] for v in x])
    M=matrix(n,check)*V
    # Exact row sum <=2n; return proved uniform bound for error propagation if needed.
    need(all(sum(abs(v).upper() for v in row)<=2*n+1 for row in M.tolist()),'restriction norm')
    return M
def restriction(C,intervals,err,tick,check=False):
    # Existing uniform polynomial error survives the restriction (sup norm).
    old=F(C.size*err,SCALE);units=0;R=C
    for axis,(l,h) in enumerate(intervals):
        n=R.shape[axis];R=apply_axis(R,axis,restrict_matrix(n,l,h,check),tick)
        units=(2*n+1)*units+1
    total=old+F(R.size*units,SCALE)
    return R,total
