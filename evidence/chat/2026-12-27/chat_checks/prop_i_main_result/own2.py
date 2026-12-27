# Independent float quadrature against (1) registered point values, (2) the box ledger end to end. Seeds fixed.
import sys,json,time,random;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/m1')
import numpy as np
from pathlib import Path
from fractions import Fraction as F
import tickets as T,maps,mesh,boxes,counts
from geometry import aa
D=Path('/home/claude/r_main/out/out');T.init(D/'tickets',T.plan(T.noop),'ce852635fb59a682ed1743e46c9300e8e4318124','/tmp/b2/kernel.so')
gx,gw=np.polynomial.legendre.leggauss(16)
def comp(a,b,n):
    ed=np.linspace(a,b,n+1);h=np.diff(ed)/2;m=(ed[1:]+ed[:-1])/2;return (m[:,None]+h[:,None]*gx).ravel(),(h[:,None]*gw).ravel()
def E3(L,e,m1,m2,r,d,n):
    # xi at angle chi from the direction e of q; v=xi-r e. all in floats, d=1-r given separately
    ph=2*np.pi*(np.arange(8*n)+.5)/(8*n);Dd=np.cos(ph)[:,None]*m1+np.sin(ph)[:,None]*m2;z,wz=comp(0,1,n)
    if d==0:c=np.pi*z**2;w=wz*2*np.pi*z
    elif d<.5:
        t=np.arcsinh(np.pi/2/d);c=2*d*np.sinh(t*z);w=wz*t*2*d*np.cosh(t*z)
    else:c=np.pi*z;w=wz*np.pi
    s2=np.sin(c/2);h2=2*s2*s2;sc=np.sin(c);k=d+r*h2
    v=(d-h2)[:,None,None]*e+sc[:,None,None]*Dd;xi=np.cos(c)[:,None,None]*e+sc[:,None,None]*Dd
    V=v*L;N=xi/L;v2=(V*V).sum(-1)
    # sin(theta) through the cross product keeps accuracy near g=1
    cr=np.cross(V,N);si=np.sqrt((cr*cr).sum(-1)/(v2*(N*N).sum(-1)));g=k[:,None]/np.sqrt(v2*(N*N).sum(-1));th=np.arctan2(si,g)
    P=np.where(th<1e-5,2+th*th/3,2*th/np.maximum(np.sin(th),1e-300));G=g*P
    f=xi[...,2]*(G-th*th)-L[2]**2*k[:,None]*v[...,2]*G/v2
    return (w*sc*f.mean(1)).sum()/2
def frame(lam,b):
    sn,co,cb,sb=np.sin(lam),np.cos(lam),np.cos(b),np.sin(b)
    return np.array([sn*cb,sn*sb,co]),np.array([-co*cb,-co*sb,sn]),np.array([-sb,cb,0.])
def W(s,t,chart,a,b,z,sur=False,n=14):
    L=np.array([1,s,s*t]);be=np.arccos(z)/2
    if chart=='cut':
        q3=np.tanh(a);qp=b[0]/np.cosh(a);r=np.hypot(q3,qp);d=0. if b[1]==0 else b[1]*(1+b[0])/(np.cosh(a)**2*(1+r));lam=np.arctan2(qp,q3)
    else:r=b[0];d=b[1];lam=a;q3=r*np.cos(lam)
    return E3(L,*frame(lam,be),r,d,n)/q3
def cmp_n(*A,**K):
    a=W(*A,n=14);b=W(*A,n=20)
    return (b,abs(a-b)) if abs(a-b)<1e-8 else (W(*A,n=60),abs(W(*A,n=60)-W(*A,n=80)))
fl=lambda x:float(x.mid()) if hasattr(x,'mid') else float(x)
def points(per,seed):
    R=random.Random(seed);mx=0;bad=0;N=0;t0=time.time();by={}
    for key,(start,n) in T.INDEX.items():
        g,si,ti,name=key;c=np.frombuffer(T.centre_bytes(key),dtype='<i8');plan=T.PLAN[g]['rows'][si][ti];rows=mesh.sampled_rows(plan,name);x,y=T.axes(g);s,t=fl(x[si]),fl(y[ti]);B=maps.bounds_i(g,16)
        for o in R.sample(range(n),per):
            q=o
            for i,(nj,nz) in enumerate(rows):
                if q<nj*nz:break
                q-=nj*nz
            j,k=divmod(q,nz);al,ka,z,sur=mesh.coordinates(g,16,plan,name,i,j,k)
            u=0. if sur else fl(1-ka) if name[0] not in 'LU' else int(name[1:])*fl(aa(B['w' if name[0]=='L' else 'v']))
            v,e=cmp_n(s,t,'cut' if name[0] in 'AGL' else 'pol',fl(al),(1-u,u),fl(z))
            dd=abs(v-int(c[o])/2**48);N+=1;mx=max(mx,dd);by[name[0]]=max(by.get(name[0],0),dd);bad+=dd>1/51200
        if N%(1000*per)==0:print(N,'bad',bad,'max %.2e'%mx,'%.0fs'%(time.time()-t0),flush=True)
    print('POINTS',N,'outside 1/51200:',bad,'max diff %.3e'%mx,{k:'%.1e'%v for k,v in by.items()},flush=True)
def ledger(per,seed):
    R=random.Random(seed);bad=N=0;mn=9;gap=9;base={tuple(k):(B,nm) for nm,r in boxes.parent_groups().items() for k,B in r}
    sg=[F(1)+F(11*j,20) for j in range(5)];tg=[F(1)+F(5*j,8) for j in range(9)]
    for i,j in T.PARENTS:
        g=T.PARENTS[i,j][0];tr=[r for r in json.loads(T.read(('box',i,j)))['tree'] if r[4]=='COVERED'];deep=[r for r in tr if r[1]]
        pick=R.sample(tr,per)+R.sample(deep,min(per,len(deep)));B=maps.bounds_i(g,16)
        for key,path,lo,hi,_ in pick:
            b0,nm=base[tuple(key)];b=[(F(-1),F(1))]*2+b0
            for d,ch in enumerate(path):b=boxes.split(b,d)[int(ch)]
            X=[l+(h-l)*F(R.randrange(0,1025),1024) for l,h in b]
            u=lambda x:float((x+1)/2);s=float(sg[i])*(float(sg[i+1])/float(sg[i]))**u(X[0]);t=float(tg[j])*(float(tg[j+1])/float(tg[j]))**u(X[1])
            f=lambda ax,x:fl(maps.forward(g,16,ax,aa(x)));z=float(X[-1]);n=nm[0]
            if n in 'AG':a=max(f('A',X[2]),1e-4);k=np.tanh(f('K' if n=='A' else 'G',X[3]));v,e=cmp_n(s,t,'cut',a,(k,1-k),z)
            elif n=='T':r=np.tanh(f('T',X[3]));v,e=cmp_n(s,t,'pol',f('L',X[2]),(r,1-r),z)
            else:
                w=(int(n[1:])+R.random())*fl(aa(B['w' if n[0]=='L' else 'v']));v,e=cmp_n(s,t,'cut' if n[0]=='L' else 'pol',max(f('A',X[2]),1e-4) if n[0]=='L' else f('L',X[2]),(1-w,w),z)
            N+=1;E=1/16;bad+=not(float(F(lo))-E<=v<=float(F(hi))+E);mn=min(mn,v);gap=min(gap,v-(float(F(lo))-E))
    print('LEDGER',N,'outside',bad,'smallest W met %.4f'%mn,'smallest margin above the proved lower bound %.4f'%gap,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='ledger':ledger(int(sys.argv[2]),int(sys.argv[3]))
    else:points(int(sys.argv[2]),int(sys.argv[3]))
