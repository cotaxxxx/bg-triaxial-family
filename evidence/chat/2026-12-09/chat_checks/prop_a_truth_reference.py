import numpy as np, json
from fractions import Fraction as F
def e(r,ax,s,t,n=400):
    L=np.array([1,s,s*t]); xg,wg=np.polynomial.legendre.leggauss(n); x=(xg+1)/2; w=wg/2
    v=(xg+1)/8; wv=wg/8*4
    X,V=np.meshgrid(x,v,indexing='ij'); mu=1-2*X; tr=2*np.sqrt(X*(1-X))
    xi=[None]*3; i=ax-1; j=(i+1)%3; k=(i+2)%3
    xi[i]=mu; xi[j]=tr*np.cos(2*np.pi*V); xi[k]=tr*np.sin(2*np.pi*V)
    vv=[xi[a]-(r if a==i else 0) for a in range(3)]
    d=np.sqrt(sum((L[a]*vv[a])**2 for a in range(3))); nn=np.sqrt(sum((xi[a]/L[a])**2 for a in range(3)))
    kk=1-r*mu; g=np.clip(kk/(d*nn),0,1)
    return float(np.einsum('i,j,ij',w,wv,kk*np.arccos(g)**2))
G=json.load(open('/tmp/grid_point_n64.json'))
def chk(ax,s,t,r,name,val):
    z=0 if r<=F(1,4) else (1 if r<=F(3,4) else 2)
    d=G[str((ax,z,64,str(s),str(s),str(t),str(t),str(r),str(r)))][name]; lo,hi=float(F(d[0])),float(F(d[1]))
    print(ax,s,t,r,name,"true %.6f in [%.4g, %.4g]: %s  width/|true| = %.3g"%(val,lo,hi,lo<=val<=hi,(hi-lo)/abs(val)))
    assert lo<=val<=hi
h=1e-3
for ax in (1,2):
  for s,t in ((F(2),F(2)),(F(3,2),F(7,2)),(F(16,5),F(6))):
    f=lambda r: e(r,ax,float(s),float(t))
    chk(ax,s,t,F(0),"A",(f(h)-2*f(0)+f(-h))/h**2)
    r=F(3,8); rf=float(r)
    chk(ax,s,t,r,"g",(f(rf+h)-f(rf-h))/(2*h)); chk(ax,s,t,r,"e2",(f(rf+h)-2*f(rf)+f(rf-h))/h**2)
