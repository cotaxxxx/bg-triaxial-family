import numpy as np
# order (x middle=1, y short, z long)
def grid(n=400,m=400):
    a,w=np.polynomial.legendre.leggauss(n); ph=2*np.pi*(np.arange(m)+.5)/m
    A,P=np.meshgrid(a,ph,indexing='ij'); s=np.sqrt(1-A*A)
    X=np.stack([s*np.cos(P),s*np.sin(P),A],-1).reshape(-1,3); W=(w[:,None]*np.ones(m)/m/2).ravel()
    return X,W
X,W=grid()
def core(q,l):
    v=X-q; Lv=v*l; D=np.sqrt((Lv**2).sum(1)); n=X/l; S=np.sqrt((n**2).sum(1)); k=1-X@q
    g=np.minimum(k/(D*S),1-1e-15); return Lv/D[:,None],n/S[:,None],k,g,D
def grad(q,l):
    u,n,k,g,D=core(q,l); a=np.arccos(g); F=a*a; P0=2*a/np.sqrt(1-g*g); G=g*P0
    return np.array([(W*(X[:,i]*(G-F)-k*G*l[i]*u[:,i]/D)).sum() for i in range(3)])
def E(q,l):
    u,n,k,g,D=core(q,l); return (W*k*np.arccos(g)**2).sum()
def T(q,l):
    u,n,k,g,D=core(q,l); a=np.arccos(g); G=g*2*a/np.sqrt(1-g*g); return (W*k*G*(u[:,0]*u[:,1]-n[:,0]*n[:,1])).sum()
l=np.array([1,.5,2.3]); q=np.array([.3,.4,.2]); h=1e-4
print('grad',grad(q,l),[ (E(q+h*e,l)-E(q-h*e,l))/2/h for e in np.eye(3)])
g=grad(q,l); q0=np.array([.3,.4,0.]);g=grad(q0,l); print('rot', q0[1]*g[0]-q0[0]*g[1], (1/l[1]-l[1])*T(q0,l))
from scipy.optimize import brentq
for nm,y,z in [('ball',.95,1.2),('bot',.52,1.3),('corner',.35,1.2),('right5',.9,3.2),('left3',.4,4.),('top',.6,5.7),('5b',.8,2.6)]:
    l=np.array([1,y,z]); out=[]
    for i,ax in ((1,'short'),(0,'mid')):
        f=lambda r:grad(r*np.eye(3)[i],l)[i]
        rs=np.linspace(.03,.96,32); v=[f(r) for r in rs]
        out.append((ax,[round(brentq(f,rs[j],rs[j+1]),4) for j in range(31) if v[j]*v[j+1]<0]))
    print(nm,y,z,out,'N=',1+2*sum(len(o[1]) for o in out))
