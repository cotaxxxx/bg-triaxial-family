"""Fresh quadrature for the v0.9 check.  With t = 1/(1+y):
 A_i(s) = (d/2) int_0^1 t^k (1-s(1-t))^k prod_{j!=i} (t+r_j^2(1-t))^(-1/2) dt,  k = d/2-1, r_j = l_j/l_i.
 Gauss-Legendre on panels graded in log t near 0 and in log(1-t) near 1."""
import numpy as np
def nodes(lo=-140., n=16, step=2.0):
    x, w = np.polynomial.legendre.leggauss(n); L=np.log(.5)
    e = np.append(np.arange(lo, L, step), L); T=[];U=[];W=[]
    for a,b in zip(e[:-1], e[1:]):
        v=np.exp((b-a)/2*x+(a+b)/2); g=w*(b-a)/2*v
        T+=[v,1-v]; U+=[1-v,v]; W+=[g,g]
    return map(np.concatenate,(T,U,W))
T,U,W=nodes()                      # t, 1-t, weights
def _base(a,i):
    r2=np.exp(2*(np.asarray(a)-a[i])); q=T[:,None]+r2[None,:]*U[:,None]; return r2,q
def A(a,i,s):
    d=len(a);k=d/2-1; r2,q=_base(a,i)
    lg=k*np.log(T)+k*np.log(T+(1-s)*U)-.5*(np.log(q).sum(1)-np.log(q[:,i]))
    return d/2*(W*np.exp(lg)).sum()
def share(a): return np.array([A(a,i,0) for i in range(len(a))])/len(a)
def g(a,rho=1.): a=np.asarray(a); return share(a)-rho*share(-a)-(1-rho)/len(a)
def weights(a,i,s):                # W_j = -(2/d) dA_i(s)/d(2 a_j) * 2 ; w_j=W_j/W_i, k_j=r^2 U/(T+r^2 U)
    d=len(a);k=d/2-1; r2,q=_base(a,i)
    N=np.exp(k*np.log(T)+k*np.log(T+(1-s)*U)-.5*(np.log(q).sum(1)-np.log(q[:,i])))
    Wj=(W[:,None]*N[:,None]*r2[None,:]*U[:,None]/q).sum(0); return Wj
def dA(a,i,s,v):                   # derivative of A_i(s) when a' = -v
    Wj=weights(a,i,s); return len(a)/2*(Wj*(v-v[i])).sum()
def C(a,i): return A(a,i,0)-1/len(a)
def S(a,i): return A(a,i,1)-1/(len(a)-1)
def psi(a,lam): a=np.asarray(a);e=np.exp(-lam*(a-a.min())); return 1/len(a)-e/e.sum()
