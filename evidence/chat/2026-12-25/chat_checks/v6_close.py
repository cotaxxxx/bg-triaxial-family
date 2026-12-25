"""Audit estimate (floats): does the coefficient-sum test of the v6 design close, with one table over r in [0,1/4] and per k, on hard shapes?"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, v5r_u as V
from numpy.polynomial import chebyshev as Ch, polynomial as Po
I=V.I;f=lambda ax,s,t,r:float(V.S(V.core(ax,I(s),I(t),I(r),4))[0])
nodes=lambda n:np.cos((2*np.arange(n)+1)*np.pi/(2*n))
def dct(n): y=nodes(n);M=np.array([np.cos(m*np.arccos(y)) for m in range(n)])*2/n;M[0]/=2;return M
def Bmat(n,a,b): # T_m(z) -> B_m(z) on z in [a/b,1] -> Chebyshev in y
    y=nodes(n);z=(1+a/b)/2+(1-a/b)/2*y;out=np.zeros((n,n))
    for m in range(n):
        c=Ch.cheb2poly([0]*m+[1]);d=[c[j]/(2*(j+1)*(j+3)) for j in range(len(c))];out[:,m]=dct(n)@Po.polyval(z,d)
    return out
def sub(n,side): y=nodes(n);return dct(n)@np.array([np.cos(m*np.arccos((y+side)/2)) for m in range(n)]).T
def run(ax,j,l,b,ks,ns=10,nt=9,nr=14):
    s=1+.55*j+.275*(1+nodes(ns));t=1+.625*l+.3125*(1+nodes(nt));z=nodes(nr)*b;h=nr//2
    X=np.zeros((ns,nt,nr))
    for i in range(ns):
        for k in range(nt):
            for r in range(h): X[i,k,r]=X[i,k,nr-1-r]=f(ax,s[i],t[k],z[r])
    C=np.einsum('ai,bk,cr,ikr->abc',dct(ns),dct(nt),dct(nr),X);eps=3/64/6+43*2e-4/6
    for k in ks:
        G=np.einsum('cm,abm->abc',Bmat(nr,k/16,b),C);st=[(G,0)];opened=0;deep=0;fail=0
        LS=[sub(ns,-1),sub(ns,1)];LT=[sub(nt,-1),sub(nt,1)]
        while st:
            g,d=st.pop();opened+=1;up=g[0,0,0]+abs(g).sum()-abs(g[0,0,0])+eps
            if up<0: deep=max(deep,d);continue
            if d==11: fail+=1;continue
            st+=[((np.einsum('xa,abc->xbc',M,g) if d%2==0 else np.einsum('xb,abc->axc',M,g)),d+1) for M in(LS if d%2==0 else LT)]
        print((ax,j,l,k),'table to r=%.4f'%b,'opened',opened,'max depth',deep,'undecided at 11:',fail,'mean U %.3f'%G[0,0,0],flush=True)
for ax,j,l in((1,3,7),(2,3,7),(1,0,0),(2,3,0),(2,0,7),(2,2,7),(1,0,4)):
    run(ax,j,l,.25,[0,1,2,3],*( (14,16,20) if (j,l)==(0,0) else (10,16,20) if l==0 else (14,10,20) if j==0 else (11,9,20)))
