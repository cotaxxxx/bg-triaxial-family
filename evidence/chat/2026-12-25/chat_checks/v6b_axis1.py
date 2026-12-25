"""Fourth derivative at the saved axis-1 nodes by a second own method: composite Gauss in (theta,phi), exact jets of arccos^2, refined grids."""
import json,gzip,sys,numpy as np
from fractions import Fraction as F
B='/home/claude/v6b/evidence/astra/2026-12-25/PROPOSITION_A_PILOT_V6/dev/'
def comp(a,b,m,q):
    x,w=np.polynomial.legendre.leggauss(q);e=np.linspace(a,b,m+1);h=(e[1:]-e[:-1])/2;c=(e[1:]+e[:-1])/2
    return (c[:,None]+h[:,None]*x).ravel(),(h[:,None]*w).ravel()
def e4(ax,s,t,r,m,q=16):
    A=[1,s*s,(s*t)**2];a=A[ax-1];b=A[ax%3]/a;c=A[(ax+1)%3]/a
    th,wt=comp(0,np.pi,m,q);ph,wp=comp(0,np.pi/2,m,q);C=np.cos(th)[:,None];S=np.sin(th)[:,None]**2;Bq=b*np.cos(ph)**2+c*np.sin(ph)**2;Bn=np.cos(ph)**2/b+np.sin(ph)**2/c
    N=C*C+S*Bn;D=(r-C)**2+S*Bq;w=(np.sin(th)*wt)[:,None]*wp/np.pi
    # Taylor in x about r, length 5: D(x)=D+2(r-C)h+h^2
    def mul(p,q): return [sum(p[i]*q[n-i] for i in range(n+1)) for n in range(5)]
    z=np.zeros_like(D);d=[D,2*(r-C)+z,z+1,z,z];g=[D**-.5]
    for n in range(1,5): g.append(sum((-.5*k-(n-k))*d[k]*g[n-k] for k in range(1,n+1))/(n*d[0]))
    k=[(1-r*C)+z,-C+z,z,z,z];u=[v/np.sqrt(N) for v in mul(k,g)]
    u0=np.clip(u[0],0,1)
    # y=arccos(u)^2 satisfies (1-u^2)y''-u y'=2, y'=-2 acos/sqrt(1-u^2)
    v=1-u0;ac=np.arccos(u0);small=v<1e-2
    der=[ac**2]
    with np.errstate(all='ignore'): y1=np.where(small,0,-2*ac/np.sqrt(1-u0*u0))
    ser=[0*v for _ in range(5)];cf=2.0;ks=[]
    for kk in range(1,40):
        ks.append(cf);cf*=kk*kk/((kk+1)*(2*kk+1))
    def sder(j): return sum(c_*np.prod([kk-i for i in range(j)])*v**(kk-j) for kk,c_ in enumerate(ks,1) if kk>=j)*(-1)**j
    y1=np.where(small,sder(1),y1);dd=1-u0*u0
    with np.errstate(all='ignore'):
        y2=(2+u0*y1)/dd;y3=(3*u0*y2+y1)/dd;y4=(5*u0*y3+4*y2)/dd
    y2,y3,y4=[np.where(small,sder(j),y) for j,y in((2,y2),(3,y3),(4,y4))]
    h=[z]+u[1:];P=[None,h];
    for j in(2,3,4): P.append(mul(P[-1],h))
    fy=[der[0]+z]+[sum(cj/f*P[j][n] for j,(cj,f) in enumerate(((y1,1),(y2,2),(y3,6),(y4,24)),1)) for n in range(1,5)]
    return float((mul(k,fy)[4]*24*w).sum())
rows=[json.loads(l)['row'] for l in gzip.open(B+'full.jsonl.gz','rt') if '"node"' in l[:40]];m=lambda p:(float(F(p[0]))+float(F(p[1])))/2
def test(ax,R,step):
    n=o=0;mx=0;w=0
    for r in R[::step]:
        a=[m(r['s']),m(r['t']),m(r['radius'])];v,v2=e4(ax,*a,5),e4(ax,*a,8);lo,hi=[float(F(z)) for z in r['value']];n+=1;o+=not lo<=v2<=hi;mx=max(mx,abs(v2-(lo+hi)/2));w=max(w,abs(v-v2))
    print('axis',ax,'compared',n,'outside',o,'max |diff from midpoint|',mx,'own grid change',w,flush=True)
test(1,rows,4);test(1,[json.loads(l) for l in open(B+'offgrid1.jsonl')],1);test(2,[json.loads(l) for l in open(B+'axis2.jsonl')],1)
