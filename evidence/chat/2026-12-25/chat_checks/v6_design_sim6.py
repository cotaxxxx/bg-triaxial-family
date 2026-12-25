"""Audit estimate (floating point, no guarantee): run the v6 rule on all 256 centre parents with float node values."""
import numpy as np, subprocess, itertools, sys, json
from claims_t import S,T,rad,E
from numpy.polynomial import chebyshev as C, polynomial as P
half=int(sys.argv[1]); lam=3.5
def nodes(n): return np.cos((2*np.arange(n)+1)*np.pi/(2*n))
def dct(n):
    y=nodes(n); M=2/n*np.array([[np.cos(m*np.arccos(v)) for v in y] for m in range(n)]); M[0]/=2; return M   # coef=M@vals
def restr(n,sg):
    R=np.zeros((n,n))
    for m in range(n):
        c=C.chebinterpolate(lambda x:C.chebval((x+sg)/2,[0]*m+[1]),n-1); R[:,m]=c
    return R
def radial(n,a,b):
    # T_m(vz) -> B_m(z), z in [a/b,1] -> cheb coefficients on [-1,1]; evaluated by Gauss quadrature in v
    v,w=np.polynomial.legendre.leggauss(40); v=(v+1)/2; w=w/2; W=np.zeros((n,n)); lo=a/b
    for m in range(n):
        f=lambda y:np.array([.25*np.sum(w*(1-v*v)*C.chebval(v*z,[0]*m+[1])) for z in np.atleast_1d((1+lo)/2+(1-lo)/2*y)])
        W[:,m]=C.chebinterpolate(f,n-1)
    return W
out=[]
for p in [q for idx,q in enumerate(itertools.product((1,2),range(4),range(8),range(4))) if idx%2==half]:
    i,j,l,k=p; rs,ns=S[j]; rt,nt=T[l]; rr,nr=rad(i,j,k); a,b=k/16,(k+1)/16
    s=1+11*(j+.5)/20+11/40*nodes(ns); t=1+5*(l+.5)/8+5/16*nodes(nt); x=b*nodes(nr)[:nr//2]
    q=[(ss,ss*tt,xx) if i==1 else (tt,1/ss,xx) for ss in s for tt in t for xx in x]
    V=np.array(subprocess.run(['./f4'],input='\n'.join('%.17g %.17g %.17g'%z for z in q),capture_output=True,text=True).stdout.split(),float).reshape(ns,nt,nr//2)
    V=np.concatenate([V,V[:,:,::-1]],2)
    A=np.einsum('ai,bj,ck,ijk->abc',dct(ns),dct(nt),radial(nr,a,b)@dct(nr),V)
    eps=E(rr,nr)+lam*E(rs,ns)+lam**2*E(rt,nt); r={}
    Rs=[restr(ns,-1),restr(ns,1)];Rt=[restr(nt,-1),restr(nt,1)]
    for tag,e in (('own',eps+lam**3*1e-4),('flat',3/64+lam**3*3.5e-4)):
        st=[(A,0,0,1e9)];n=0;open_=0;dm=0;wr=0
        while st:
            D,cs,ct,up=st.pop();n+=1
            u=min(up,D[0,0,0]+e/6+np.abs(D).sum()-abs(D[0,0,0])); d=cs+ct; dm=max(dm,d)
            if u<0: continue
            if d==11: open_+=1; wr=max(wr,np.abs(D[0,0,1:]).sum()); continue
            if cs<=ct: st+=[(np.einsum('ab,bcd->acd',Rs[z],D),cs+1,ct,u) for z in (1,0)]
            else: st+=[(np.einsum('ab,cbd->cad',Rt[z],D),cs,ct+1,u) for z in (1,0)]
        r[tag]=(n,dm,open_)
    out.append((p,ns*nt*nr//2,float(V.max()),r)); print(p,ns*nt*nr//2,'maxF %.4f'%V.max(),'eps/6 %.4f'%(eps/6),r,flush=True)
