"""Lower bounds (float, sampled) for the enclosure widths that section 8 of the P plan can reach.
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
rows=[((3,7),(5,0),'++ +-'),((3,7),(5,3),'++ +m'),((3,7),(3,2),'++ mm'),((0,1),(5,0),'-m +-'),((0,5),(1,0),'-m mm'),((0,0),(3,0),'m- mm')]
rng=np.random.default_rng(3)
def run(rows=rows,scale=1.,quiet=False):
  out=[]
  for (j,l),(k,m),pt in rows:
    lo=np.array([1+.55*j,1+.625*l,rn[k],wn[m]]);hi=np.array([1+.55*(j+1),1+.625*(l+1),rn[k+1],wn[m+1]])
    p0=np.array([{'-':a,'+':b,'m':(a+b)/2}[c] for a,b,c in zip(lo,hi,pt.replace(' ',''))])
    for i in(0,1):
        Z=zeta(i);keep=np.ones(len(Z),bool)
        if k==5: keep=2*np.sin(th/2)>1/64
        pcs=[(a,b) for a in range(4) for b in (range(4) if k==1 else (0,))] if (m==0 or k==1) else [(0,0)]
        wid=val=0
        for a,b in pcs:
            aa=np.linspace(a/4,(a+1)/4,4);bb=np.linspace(b/4,(b+1)/4,4) if k==1 else [0]
            V=np.array([ker(k,m,i,p0,A,Bb,Z) for A in aa for Bb in bb]);wid+=(Wt*keep*(V.max(0)-V.min(0))).sum()/len(pcs);val+=(Wt*V.mean(0)).sum()/len(pcs)
        mid=(lo+hi)/2;hw=(hi-lo)/2*scale;rad=0;cen=0;parts=np.zeros(4)
        for a,b in pcs:
            aa=np.linspace(a/4,(a+1)/4,2);S=[np.array(c) for c in np.array(np.meshgrid(*[[-1,0,1]]*4)).reshape(4,-1).T] ;S=[S[q] for q in rng.permutation(81)[:14]]
            for v in range(4):
                h=np.zeros(4);h[v]=hw[v]*.02;G=[]
                for c in S:
                    A=rng.choice(aa);Bb=(b+rng.random())/4;pp=mid+hw*c*.97;G.append((ker(k,m,i,pp+h,A,Bb,Z)-ker(k,m,i,pp-h,A,Bb,Z))/(2*h[v]))
                G=np.array(G);d0=(Wt*keep*G.min(0)).sum();d1=(Wt*keep*G.max(0)).sum();parts[v]+=hw[v]*max(abs(d0),abs(d1))/len(pcs)
            cen+=(Wt*ker(k,m,i,mid,(a+.5)/4,(b+.5)/4,Z)).sum()/len(pcs)
        out.append((cen,parts.sum()))
        if not quiet: print((j,l),(k,m),'axis',i+1,'| point: C %.3f, width from the auxiliary pieces alone >= %.4f (line 1/64=0.0156)'%(val,wid),'| parent: C %.3f, C1 radius >= %.2f'%(cen,parts.sum()),np.round(parts,2),flush=True)
  return out
run()
for sc in(.5,.25,.125):
    o=run(scale=sc,quiet=True);print('box shrunk by',sc,'(depth %d): radius/C'%round(-4*np.log2(sc)),[round(r/c,2) for c,r in o],flush=True)
