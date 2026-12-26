"""Own check of the box trees: exact coverage, and own float enclosure of every accepted box."""
import numpy as np,json,sys,itertools
from fractions import Fraction as F
from collections import defaultdict
C={int(k[1:]):v for k,v in np.load('C.npz').items()};t0,t1=json.load(open('trees.json'))
S=[1+F(11*j,20) for j in range(5)];T=[1+F(5*j,8) for j in range(9)];R=[F(0),F(1,2**20),F(1,4),F(1,2),F(3,4),F(15,16),F(1)];W=[F(0),F(1,16),F(1,4),F(1,2),F(3,4),F(1)];e=F(127,128)
def cover(t,parents):
    by=defaultdict(list)
    for x in t: by[tuple(x[0])].append(x)
    assert set(by)==parents
    for k,v in by.items():
        P=[x[1] for x in v];assert len(set(P))==len(P)
        leaf={x[1] for x in v if x[4]=='COVERED'};inner={x[1] for x in v if x[4]=='SPLIT'};assert len(leaf)+len(inner)==len(v)
        assert sum(F(1,2**len(p)) for p in leaf)==1 and all(p+d in leaf or p+d in inner for p in inner for d in '01') and all(p[:i] in inner for p in leaf for i in range(len(p)))
    return by
full={(p,q,i,k,m) for p in range(4) for q in range(8) for i in(1,2) for k in range(6) for m in range(5)}
cover(t0,full);cover(t1,{k for k in full if k[3]==5})
print('trees cover all parents exactly:',len(full),'and',320,'| accepted boxes',sum(x[4]=='COVERED' for x in t0),sum(x[4]=='COVERED' for x in t1),'| max depth',max(len(x[1]) for x in t0))
lo=[F(x[2]) for x in t0 if x[4]=='COVERED'];print('all accepted lower ends > 1/128:',all(l>F(1,128) for l in lo),'smallest %.6f'%float(min(lo)),'limit %.6f'%(1/128))
def box(k,path):
    b=[[S[k[0]],S[k[0]+1]],[T[k[1]],T[k[1]+1]],[R[k[3]],R[k[3]+1]],[W[k[4]],W[k[4]+1]]]
    for d,c in enumerate(path):
        a=b[d%4];m=(a[0]+a[1])/2;b[d%4]=[a[0],m] if c=='0' else [m,a[1]]
    return b
def Tr(n,x,y):  # range of T_0..T_{n-1} on [x,y] by angles
    k=np.arange(n);a,b=np.arccos(min(1,y)),np.arccos(max(-1,x));u=np.cos(k*a);v=np.cos(k*b);L=np.minimum(u,v);H=np.maximum(u,v)
    m0=np.ceil(k*a/np.pi-1e-12);m1=np.floor(k*b/np.pi+1e-12);n_=m1-m0;ev=(n_>=1)|((n_==0)&(m0%2==0));od=(n_>=1)|((n_==0)&(m0%2==1));H=np.where(ev,1,H);L=np.where(od,-1,L);L[0]=H[0]=1;return L,H
def mul(a,b):
    p=np.multiply.outer(a[0],b[0]),np.multiply.outer(a[0],b[1]),np.multiply.outer(a[1],b[0]),np.multiply.outer(a[1],b[1]);return np.minimum(np.minimum(p[0],p[1]),np.minimum(p[2],p[3])),np.maximum(np.maximum(p[0],p[1]),np.maximum(p[2],p[3]))
et=[(-np.arctanh(.25),np.arctanh(.25)),(np.arctanh(.25),np.arctanh(.75)),(np.arctanh(.75),np.arctanh(127/128))]
Cp={j:np.maximum(c,0) for j,c in C.items()};Cn={j:np.minimum(c,0) for j,c in C.items()}
def enc(j,b,sec):
    s=[2*np.log(float(x))/np.log(3.2)-1 for x in b[0]];t=[2*np.log(float(x))/np.log(6)-1 for x in b[1]]
    u=[0,0] if j>2 else [(2*np.arctanh(float(x))-sum(et[j]))/(et[j][1]-et[j][0]) for x in b[2]]
    z=sorted((3-2*sec)*(1-float(x)**2)/(1+float(x)**2) for x in b[3]);n=C[j].shape
    A=mul(Tr(n[0],*s),Tr(n[1],*t));B=mul(Tr(n[2],*u),Tr(n[3],*z));M=mul((A[0].ravel(),A[1].ravel()),(B[0].ravel(),B[1].ravel()))
    p=Cp[j].reshape(M[0].shape);q=Cn[j].reshape(M[0].shape);return (p*M[0]+q*M[1]).sum(),(p*M[1]+q*M[0]).sum()
def low(b,sec,first=False):
    out=[];l,h=b[2]
    if first: return min(enc(4,b,sec)[0],enc(3,b,sec)[0])
    for j,x,y in((0,F(0),F(1,4)),(1,F(1,4),F(3,4)),(2,F(3,4),e)):
        if l<y and x<h: out.append(enc(j,[b[0],b[1],[max(l,x),min(h,y)],b[3]],sec)[0])
    if h>e:
        G,M,E=enc(2,[b[0],b[1],[e,e],b[3]],sec),enc(4,b,sec),enc(3,b,sec);x=np.linspace(float(128*max(l,e)-127),float(128*h-127),4001)
        w=[(1-x)*(1-2*x),4*x*(1-x),x*(2*x-1)];out.append(sum(np.where(a>=0,a*v[0],a*v[1]) for a,v in zip(w,(G,M,E))).min()-1e-6)
    return min(out)
if __name__=='__main__':
    me=int(sys.argv[1]);bad=0;dm=0;mn=9;n=0
    L=[(x,False) for x in t0 if x[4]=='COVERED']+[(x,True) for x in t1 if x[4]=='COVERED']
    for x,f in L[me::2]:
        q=low(box(x[0],x[1]),x[0][2],f);d=float(F(x[2]));n+=1;mn=min(mn,q);bad+=q<=1/128;dm=max(dm,abs(q-d))
    print('part',me,'boxes',n,'own lower end not above 1/128:',bad,'| smallest own %.6f'%mn,'| max difference from ledger %.1e'%dm)
