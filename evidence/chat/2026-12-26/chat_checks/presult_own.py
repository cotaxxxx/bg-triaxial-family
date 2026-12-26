"""Audit of the P main run with own code (float, no guarantee); nothing imported from the bundle."""
import numpy as np,sqlite3,json,struct,subprocess,sys,time
from fractions import Fraction as F
W='/home/claude/m1/work/';O='/home/claude/m3/w/';D=2.**64
db=sqlite3.connect('file:/home/claude/m3/res/out/run.db?mode=ro',uri=True);g=lambda n:json.loads(db.execute('select data from artifact where id=?',(n,)).fetchone()[0])
cov=g('degrees');nodes=np.fromfile(W+'nodes.bin').reshape(-1,5);v=np.empty(len(nodes))
for i in(0,1):
    z=np.fromfile(W+'v%d.bin'%i).reshape(-1,2);v[z[:,0].astype(int)]=z[:,1]
L={}
for (k,d) in db.execute('select id,data from ledger'): L[tuple(json.loads(k))]=json.loads(d)
main=[k for k in L if k[0]>=0];print('ledger',len(L),'grid',len(main),'other',len(L)-len(main))
n=0;miss=0;off=0;md=0;hm=0;lo=np.empty(len(nodes));mids=np.empty(len(nodes))
for d in cov:
    for i,(_,e,_,z,_) in enumerate(d['rows']):
        for k in range(d['nt']):
            for h in range(e if d['j'] else e//2):
                for l in range(z):
                    r=L.get((d['j'],i,k,h,l))
                    if r is None: miss+=1;n+=1;continue
                    a,b=r['lo']/D,r['hi']/D;off=max(off,a-v[n],v[n]-b);md=max(md,abs((a+b)/2-v[n]));hm=max(hm,(b-a)/2);lo[n]=a;mids[n]=(a+b)/2;n+=1
print('grid points',n,'missing',miss,'| own value outside its interval by at most %.1e'%off,'| max |mid-own| %.1e'%md,'| max half %.2e'%hm)
for j in range(5):
    m=nodes[:,0]==j;q=np.where(m)[0][lo[m].argmin()];print(' table','ABGFf'[j],m.sum(),'smallest lower end %.5f at s,t,r,beta'%lo[q],nodes[q,1:].round(4))
# own coefficients: cosine sums on the midpoints
C={};n=0;dm=0
def dct(X,ax):
    N=X.shape[ax];th=np.pi*(2*np.arange(N)+1)/(2*N);M=np.cos(np.outer(np.arange(N),th))*2/N;M[0]/=2;return np.moveaxis(np.tensordot(M,X,(1,ax)),0,ax)
for d in cov:
    E=max(r[1] for r in d['rows']);Z=max(r[3] for r in d['rows']);X=np.zeros((d['ns'],d['nt'],E,Z))
    for i,(_,e,_,z,_) in enumerate(d['rows']):
        eh=e if d['j'] else e//2;Y=mids[n:n+d['nt']*eh*z].reshape(d['nt'],eh,z);n+=Y.size
        if not d['j']: Y=np.concatenate([Y,Y[:,::-1]],1)
        for ax in range(3): Y=dct(Y,ax)
        X[i,:,:e,:z]=Y
    X=dct(X,0);s,c=g('C%d'%d['j']);S=np.array([float(x) for x in c]).reshape(s)/D;assert list(X.shape)==s;dm=max(dm,abs(X-S).max());C[d['j']]=S
print('coefficients, max difference from own transform %.1e'%dm)
et=[(-np.arctanh(.25),np.arctanh(.25)),(np.arctanh(.25),np.arctanh(.75)),(np.arctanh(.75),np.arctanh(127/128))]
def coord(j,s,t,r,w,sec):
    u=0*r if j>2 else (2*np.arctanh(np.minimum(r,1-1e-16))-et[j][0]-et[j][1])/(et[j][1]-et[j][0]);z=(1-w*w)/(1+w*w)*(1 if sec==1 else -1)
    return [np.clip(q,-1,1) for q in(2*np.log(s)/np.log(3.2)-1,2*np.log(t)/np.log(6)-1,u,z)]
def ev(j,s,t,r,w,sec):
    x=coord(j,s,t,r,w,sec);T=[np.cos(np.arccos(q)[:,None]*np.arange(m)) for q,m in zip(x,C[j].shape)]
    return np.einsum('pi,pk,ph,pl,ikhl->p',*T,C[j],optimize=True)
def pol(s,t,r,w,sec):
    o=np.empty(len(s));e=127/128
    for j,m in((0,r<.25),(1,(r>=.25)&(r<.75)),(2,(r>=.75)&(r<=e)),(5,r>e)):
        if not m.any(): continue
        a=(s[m],t[m],r[m],w[m])
        if j<5:o[m]=ev(j,*a,sec)
        else:
            x=128*a[2]-127;G=ev(2,a[0],a[1],0*x+e,a[3],sec);M=ev(4,*a,sec);E=ev(3,*a,sec);o[m]=G*(1-x)*(1-2*x)+4*M*x*(1-x)+E*x*(2*x-1)
    return o
# random places that are not nodes: polynomial of the run against own quadrature
rng=np.random.default_rng(26);N=12000;rows=[];pv=[]
for sec in(1,2):
    s=rng.uniform(1,3.2,N);t=rng.uniform(1,6,N);r=np.where(rng.random(N)<.35,rng.uniform(127/128,1,N),rng.uniform(.02,1,N));w=rng.uniform(.01,1,N)
    keep=~(((s<1.55)&(t<2.25))|((s<1.55)&(t>4.125)&(t<4.75))|((s>2.65)&(t>5.375)));keep|=rng.random(N)<.5
    s,t,r,w=(q[keep] for q in(s,t,r,w));b=np.arctan(w);b=b if sec==1 else np.pi/2-b
    pv.append(pol(s,t,r,w,sec));rows.append(np.c_[np.where(r>=.75,2,0),s,t,r,b])
rows=np.concatenate(rows);pv=np.concatenate(pv);rows.astype(float).tofile(O+'rn.bin')
ps=[subprocess.Popen([W+'c',O+'rn.bin',O+'rv%d.bin'%i,str(i),'2']) for i in(0,1)];[p.wait() for p in ps];ov=np.empty(len(rows))
for i in(0,1):
    z=np.fromfile(O+'rv%d.bin'%i).reshape(-1,2);ov[z[:,0].astype(int)]=z[:,1]
c=rows[:,3]>127/128;print('off-node places',len(rows),'max |polynomial-own| below 127/128: %.1e, in the last layer: %.1e'%(abs(pv-ov)[~c].max(),abs(pv-ov)[c].max()),'(allowed 7.8e-03) min own %.4f'%ov.min())
np.savez(O+'C.npz',**{'c%d'%j:C[j] for j in C})
json.dump([g('tree0'),g('tree1')],open(O+'trees.json','w'))
