from core_v09 import *
rng=np.random.default_rng(5)
print('equal axes: A(0)=1, A(1)=d/(2(d-1)):',[(abs(A(np.zeros(d),0,0)-1),abs(A(np.zeros(d),0,1)-d/(2*(d-1)))) for d in (3,5,10)])
print('d=2 A=2/(1+R):',A(np.log([1.,4.]),0,0)-.4)
for d in (3,5):
    a=np.sort(rng.normal(size=d));a-=a.mean(); x=rng.normal(size=(2000000,d)); 
    m=(np.exp(2*a)*x*x); m/=m.sum(1)[:,None]; print(d,'share by sampling - quadrature, in std errors',((m.mean(0)-share(a))/(m.std(0)/2e6**.5)).round(2),'sum',share(a).sum())
    v=g(a,3.); h=1e-5; i=1
    for s in (0,.5,1): print('  dA formula (8) vs difference',dA(a,i,s,v),(A(a-h*v,i,s)-A(a+h*v,i,s))/(2*h))
# item 2: Phi on full SL(3)/SO(3), derivative along off-diagonal directions at a diagonal point
z,wz=np.polynomial.legendre.leggauss(80);ph=np.arange(160)*2*np.pi/160
Z,Ph=np.meshgrid(z,ph,indexing='ij');R=np.sqrt(1-Z*Z);X=np.stack([R*np.cos(Ph),R*np.sin(Ph),Z],-1).reshape(-1,3);w=np.repeat(wz,160)/320
from scipy.linalg import expm
def Phi(P): return .5*(w*np.log(((X@P)*X).sum(1))).sum()+.5*(w*np.log(((X@np.linalg.inv(P))*X).sum(1))).sum()
for a in (np.array([-.6,.1,.5]),np.array([-.4,-.4,.8])):
    Lh=np.diag(np.exp(a));out=[]
    for (p,q) in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2)):
        E=np.zeros((3,3));E[p,q]=E[q,p]=1; e=1e-4   # geodesic P(e)=L exp(2eE) L
        out.append((Phi(Lh@expm(2*e*E)@Lh)-Phi(Lh@expm(-2*e*E)@Lh))/(2*e))
    print('full-space gradient: diag',np.round(out[:3],8),'offdiag',np.array(out[3:]),'g',g(a).round(8))
