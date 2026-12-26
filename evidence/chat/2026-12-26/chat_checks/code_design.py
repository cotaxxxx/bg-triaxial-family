"""Audit check of the Claude Code design for Proposition P (ed5c3ad).  Own float code, no guarantee."""
import numpy as np
from numpy import pi
rng=np.random.default_rng(2)
# Lemma 1 (zero-free strip) and the ratio used in Lemma 2
N=2000000;s=rng.uniform(1,3.2,N);t=rng.uniform(1,6,N);b=rng.uniform(0,pi/2,N);z=rng.normal(size=(N,3));z/=np.linalg.norm(z,axis=1)[:,None]
eq=rng.random(N)<.5;z[eq,2]*=rng.random(eq.sum())*.05;z/=np.linalg.norm(z,axis=1)[:,None]
c,d=np.cos(b),np.sin(b);L2,L3=s*s,(s*t)**2;p=c*c+L2*d*d;m=z[:,0]*c+L2*z[:,1]*d;q=z[:,0]**2+L2*z[:,1]**2+L3*z[:,2]**2
r=(m+1j*np.sqrt(np.maximum(p*q-m*m,0)))/p;im=abs(np.arctanh(r).imag);im=np.minimum(im,pi/2);print('Lemma 1: min of |Im eta*| / atan(1/s) = %.6f (must be >=1)'%(im/np.arctan(1/s)).min())
e=rng.exponential(1.5,N);C,S=np.cosh(e),np.sinh(e);f=lambda A,B:(A*z[:,0]-B*c)**2+L2*(A*z[:,1]-B*d)**2+L3*(A*z[:,2])**2
print('Lemma 2: max |L(z sinh-e cosh)|/(s|L(z cosh-e sinh)|) = %.6f (must be <=1)'%np.sqrt(f(S,C)/f(C,S)/L2).max())
# real constants of Lemma 3
g=np.cos(np.linspace(1e-3,pi/2,200001));th=np.arccos(g);P=2*th/np.sin(th);G=g*P;h=g*np.gradient(G,g);d1=np.gradient(h,g);d2=np.gradient(d1,g)
print('sup G %.3f (pi), G\' %.3f (pi), G\'\' %.3f (4.03), (gG\')\' %.3f (6.29), (gG\')\'\' %.3f (16)'%(abs(G).max(),abs(np.gradient(G,g)).max(),abs(np.gradient(np.gradient(G,g),g)[5:-5]).max(),abs(d1[5:-5]).max(),abs(d2[9:-9]).max()))
# complex C
def quad(nt,pan,NP):
    x,w=np.polynomial.legendre.leggauss(nt);E=np.linspace(0,1,pan+1);ta=np.concatenate([(E[i]+E[i+1])/2+(E[i+1]-E[i])/2*x for i in range(pan)]);tw=np.concatenate([(E[i+1]-E[i])/2*w for i in range(pan)])
    T=pi*ta**2;return T,2*pi*ta*tw*np.sin(T)/2,2*pi*(np.arange(NP)+.5)/NP
def Cz(s,t,r,b,Q):
    T,W,ph=Q;z1=np.cos(T)[:,None]+0*ph;z2=np.sin(T)[:,None]*np.cos(ph);z3=np.sin(T)[:,None]*np.sin(ph);c,d=np.cos(b),np.sin(b)
    x1,x2=c*z1-d*z2,d*z1+c*z2;v1,v2=c*(z1-r)-d*z2,d*(z1-r)+c*z2
    Z=(v1,s*v2,s*t*z3);U=(x1,x2/s,z3/(s*t));D2=sum(a*a for a in Z);S2=sum(a*a for a in U);k=1-r*z1;g=k/np.sqrt(D2+0j)/np.sqrt(S2+0j)
    u=1-g;ac=np.arccos(g);P0=np.where(abs(u)<1e-5,2+2*u/3,2*ac/np.sqrt(1-g*g+0j));B=k*g*P0*(Z[0]*Z[1]/D2-U[0]*U[1]/S2)
    return 2*(W[:,None]*B).sum()/len(ph)/(r*r*np.sin(2*b)),g.real.min()
Q=quad(24,5,96)
if __name__=='__main__':
    print('check real value (3.2,6,r=1,w=.03 axis1) %.5f, expected 0.09797'%Cz(3.2,6.,1.,np.arctan(.03),Q)[0].real)
    X=np.linspace(0,2*pi,24,endpoint=False)+.1
    def line(lo,hi,rho): return (lo+hi)/2+(hi-lo)/2*(rho*np.exp(1j*X)+np.exp(-1j*X)/rho)/2
    need=lambda M,rho:int(np.ceil(np.log(4*M*768*8/(rho-1))/np.log(rho)+1))
    def rep(name,vals,log2M,rho):
        M=max(abs(v[0]) for v in vals);print('%-22s log2 sup|C| on the ellipse: found %.1f, stated bound %.1f ; min Re g %.3f ; nodes with stated bound %d, with found %d'%(name,np.log2(M),log2M,min(v[1] for v in vals),need(2**log2M,rho),need(M,rho)),flush=True)
    bs=(.05,.5,1.2,1.5)
    for nm,r,l2t,l2s in(('A',.2,20.3,19.6),('B',.4,16.4,17.4),('G',.9,13.3,14.3),('F',1.,12.4,13.4)):
        rep(nm+' log t',[Cz(ss,np.exp(y),r,b,Q) for ss in(1.,3.2) for b in bs for y in line(0,np.log(6),3.27)],l2t,3.27)
        rep(nm+' log s',[Cz(np.exp(y),tt,r,b,Q) for tt in(1.,6.) for b in bs for y in line(0,np.log(3.2),4.70)],l2s,4.70)
    for nm,lo,hi,rows in(('B',.25,.75,((1.,12.6,2.76),(2.1,13.7,2.24),(3.2,14.7,1.89))),('G',.75,1-2**-10,((1.,7.9,1.60),(2.1,10.8,1.30),(3.2,12.4,1.20)))):
        for ss,l2,rho in rows: rep(nm+' eta s=%.1f'%ss,[Cz(ss,tt,np.tanh(y),b,Q) for tt in(1.,6.) for b in bs for y in line(np.arctanh(lo),np.arctanh(hi),rho)],l2,rho)
    for ss,l2,rho in((1.,3.5,97.5),(2.1,8.1,2.41),(3.2,9.8,1.78)): rep('G z s=%.1f'%ss,[Cz(ss,tt,r,.5*np.arccos(y+0j),Q) for tt in(1.,6.) for r in(.75,.95,1.) for y in line(-1,1,rho)],l2,rho)
    # second radial derivative near the sphere
    Q2=quad(24,12,192);m=0
    for ss,tt in((3.2,6.),(3.2,1.),(2.,2.),(1.,6.)):
        for b in(.03,.5,1.,1.5):
            for r in(1-2**-10+2**-12,1-2**-11):
                H=2**-13;m=max(m,abs(sum(w*Cz(ss,tt,r+a*H,b,Q2)[0].real for a,w in((-1,1),(0,-2),(1,1)))/H**2))
    print('second r-derivative of C in the last layer: largest found %.1f, Lemma 3 allows 7400'%m)
