
import numpy as np, mpmath as mp
from numpy.polynomial.legendre import leggauss
U,W=leggauss(600)
s=(U+1)/2; ws=W/2
X=np.concatenate([s**3,-(s**3)]); WX=np.concatenate([3*s**2*ws]*2)/2
def Bz(q3,lam):
    x=X; r2=1-x**2; r=np.sqrt(r2)
    th=np.arctan2(np.abs(r*x/lam-r*lam*(x-q3)), r2+x*(x-q3))
    F=(1-q3*x)*th**2
    return q3/3*(WX@F)+WX@(x*F)
def C_direct(lam):
    h=1e-3*min(1,lam**-1)
    return (8*(Bz(h,lam)-Bz(-h,lam))-(Bz(2*h,lam)-Bz(-2*h,lam)))/(12*h)
v=s**2; wv=2*s*ws
# split so that t~1/H region near v=1 is resolved: v=1-s^3
v=1-s**3; wv=3*s**2*ws
def JJ(H):
    T=(1-v**2)/2; z=H*T
    Q=np.where(z<1e-8,1,np.arctan(z)/np.where(z==0,1,z))/(1+z*z)
    return wv@(T**2*Q), wv@(T**3*Q)
def parts(lam):
    d=1-lam**2; J0,J1=JJ(abs(d/lam)); m=J1/J0
    return 2*d/(3*lam**2)*J0*(4*lam**2-1+5*d*m), m, 4*lam**2-1+5*d*m
for l in [.02,.1,.3,.7,.95,1.05,1.5,3,10,40]:
    print(l,C_direct(l),parts(l)[0])
ls=np.geomspace(1e-3,.999,400)
S=np.array([parts(l)[2] for l in ls])
dS=np.array([(parts(l*(1+1e-5))[2]-parts(l*(1-1e-5))[2])/(2e-5*l) for l in ls])
print("min S'/(3lam)",(dS/(3*ls)).min(),'sign changes',int((np.diff(np.sign(S))!=0).sum()))
g=np.geomspace(1.001,1000,300); print('prolate max Cz',max(parts(l)[0] for l in g))
e=lambda H:(1.5+7/6*np.log(2*H))/H
for r in [1/256,1/512,1/1000,1/4000]:
    u=r*r;d=1-u;H=d/r;L=np.log(1/r)
    a=parts(r)[0]/(np.pi*r/3)-(5-L); b=parts(1/r)[0]/(np.pi*r/3)-(5-4*L)
    J0,J1=JJ(H);D=2*H**3/np.pi*J0;N=2*H**3/np.pi*J1
    print(r,'Ro',a,'Rp',b,'bound',(13*e(H)+13*u+7*u*L)/d**2,'1-N',1-N,'e',e(H),'D-logH',D-np.log(H))
for l in (1/256,1/64): print('S at',l,parts(l)[2])
# candidate endpoints, high precision (not certified)
mp.mp.dps=40
def P(lam):
    d=1-lam**2;H=d/lam
    def f(v):
        T=(1-v*v)/2; z=H*T
        return T*T*(mp.atan(z)/z/(1+z*z) if z else 1)*(4*lam**2-1+5*d*T)
    return mp.quad(f,[0,.5,.8,.9,.95,.975,.9875,.995,1])
for n in (7918096115,7918096116): 
    p=P(mp.mpf(n)/10**12); print(n,mp.nstr(p,12), 'x 2^70 =',mp.nstr(p*2**70,6))
r=mp.findroot(P,(mp.mpf('0.0079'),mp.mpf('0.00793')),tol=1e-60); print('root',mp.nstr(r,25))

