"""(library) Lower bounds (float, sampled) for the enclosure widths that section 8 of the P plan can reach.
Any scheme that takes the range of the kernel at each fixed sphere node and then sums has at least the width
 <max-min> computed here.  (1) stage 1: range over the auxiliary pieces only.  (2) stage 2: C1 at the parent."""
import numpy as np
x,w=np.polynomial.legendre.leggauss(24);e=np.linspace(0,1,4);ta=np.concatenate([(e[i]+e[i+1])/2+x/6 for i in range(3)]);tw=np.concatenate([w/6]*3)
TH=np.pi*ta**2;NP=48;PH=2*np.pi*(np.arange(NP)+.5)/NP
th,ph=np.meshgrid(TH,PH,indexing='ij');Wt=((2*np.pi*ta*tw*np.sin(TH)/2)[:,None]*np.ones(NP)/NP).ravel();th=th.ravel();ph=ph.ravel()
I=np.eye(3)
def rot(i,z):
    j=1-i;b=np.arctan(z);O=np.eye(3);O[i,i]=O[j,j]=np.cos(b);O[j,i]=np.sin(b);O[i,j]=-np.sin(b);return O
def zeta(i): return np.stack([np.cos(th)*I[i][m]+np.sin(th)*(np.cos(ph)*I[1-i][m]+np.sin(ph)*I[2][m]) for m in range(3)],-1)
def Bf(s,t,q,xi):
    L=np.array([1,s,s*t]);v=xi-q;z=L*v;u=z/np.sqrt((z*z).sum(-1))[:,None];n=xi/L;n=n/np.sqrt((n*n).sum(-1))[:,None];k=(xi*v).sum(-1);g=np.clip((u*n).sum(-1),0,1);a=np.arccos(g);sn=np.sqrt(np.maximum(1-g*g,1e-300))
    return k*g*np.where(a<1e-5,2,2*a/sn)*(u[:,0]*u[:,1]-n[:,0]*n[:,1])
def Bz(s,t,i,r,z,Z): O=rot(i,z);return Bf(s,t,r*O[:,i],Z@O.T)
H=2e-4
def ker(k,m,i,p,a,b,Z):
    s,t,r,w=p
    if k==1:
        q=r*rot(i,w)[:,i];X=a*q[0];Y=b*q[1];D=2e-3;f=lambda c,d:Bf(s,t,np.array([X+c*D,Y+d*D,0]),Z)
        return (f(1,1)-f(1,-1)-f(-1,1)+f(-1,-1))/(4*D*D)
    if m==0: return (1+w*w)/r**2*(Bz(s,t,i,r,a*w+H,Z)-Bz(s,t,i,r,a*w-H,Z))/(2*H)
    return (1+w*w)/(r*r*w)*Bz(s,t,i,r,w,Z)
rn=[0,2**-20,.25,.5,.75,15/16,1];wn=[0,1/16,.25,.5,.75,1]

def box(k,m,ax,X,n=40):
    i=ax-1;Z=zeta(i);rng=np.random.default_rng(1);lo,hi=X[:,0],X[:,1];mid=(lo+hi)/2;hw=(hi-lo)/2;keep=np.ones(len(Z),bool)
    if k==5: keep=2*np.sin(th/2)>1/64
    g,gw=np.polynomial.legendre.leggauss(5);g=(g+1)/2;gw=gw/2
    def C(p):
        if k==1: return sum(u*v*(Wt*ker(k,m,i,p,a,b,Z)).sum() for a,u in zip(g,gw) for b,v in zip(g,gw))
        return sum(u*(Wt*ker(k,m,i,p,a,0,Z)).sum() for a,u in zip(g,gw))
    G=[[] for _ in range(4)]
    for _ in range(n):
        c=mid+hw*rng.uniform(-.97,.97,4);a,b=rng.random(2)
        for v in range(4):
            h=np.zeros(4);h[v]=hw[v]*.02;G[v].append((ker(k,m,i,c+h,a,b,Z)-ker(k,m,i,c-h,a,b,Z))/(2*h[v]))
    parts=[]
    for v in range(4):
        A=np.array(G[v]);parts.append(hw[v]*max(abs((Wt*keep*A.min(0)).sum()),abs((Wt*keep*A.max(0)).sum())))
    vals=[C(mid+hw*np.array(e)) for e in __import__('itertools').product((-1,1),repeat=4)]
    return C(mid),sum(parts),parts,(min(vals),max(vals))
