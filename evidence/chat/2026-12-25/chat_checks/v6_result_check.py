"""Audit replay of the pilot v6 result. Own code; no bundle code is run.  args: OUT part(0/1)"""
import sys,os,json,math,itertools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
import numpy as np
from numpy.polynomial import chebyshev as Ch, polynomial as Po
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'v6b_axis1.py')).read().split('rows=[')[0];exec(src)
m=lambda p:(float(F(p[0]))+float(F(p[1])))/2
OUT=sys.argv[1];part=int(sys.argv[2])
S=[(7,14),(10,12),(13,11),(16,10)];T=[(6,16),(9,13),(12,12),(15,11),(18,10),(21,10),(24,9),(27,9)];Rr=[(F(29,10),24),(F(14,5),26),(F(12,5),30),(F(21,10),36)]
tab=lambda x:(S[x[1]],T[x[2]],Rr[0 if x[0]==1 else x[1]])
E=lambda r,n:4*F(2)**28/(F(r)**(n-1)*(F(r)-1));eint=lambda x:E(*tab(x)[2])+F(7,2)*E(*tab(x)[0])+F(49,4)*E(*tab(x)[1])
al=[(1,3,7),(2,3,7),(1,0,1),(1,0,3),(1,1,1),(1,1,2),(1,2,0),(2,0,4),(2,0,7),(2,1,5),(2,1,7),(2,2,6),(2,2,7),(2,3,5),(2,3,6),(1,0,5),(1,1,5),(1,2,1),(1,3,5),(2,0,3),(2,1,4),(2,2,0),(2,3,2)]
nod=lambda n:-np.cos((2*np.arange(n)+1)*np.pi/(2*n))
def dct(y): n=len(y);M=np.array([np.cos(m*np.arccos(y)) for m in range(n)])*2/n;M[0]/=2;return M
def sub(n,side): y=nod(n);return dct(y)@np.array([np.cos(m*np.arccos((y+side)/2)) for m in range(n)]).T
fl=lambda p:np.array([float(F(a+b,2**129)) for a,b in p])
run={tuple(r['shape']):r for r in json.load(open(OUT+'/run.json'))['rows']};import hashlib;ident=hashlib.sha256(open(OUT+'/identity.json','rb').read()).hexdigest()
assert list(run)==al
for x in al[part::2]:
    L=[json.loads(l) for l in open(OUT+'/'+''.join(map(str,x))+'.jsonl')];bad=[];ck=lambda c,w:c or bad.append(w)
    ns,nt,nr=[n for _,n in tab(x)];_,j,l=x;box=[1+F(11*j,20),1+F(11*(j+1),20),1+F(5*l,8),1+F(5*(l+1),8),F(0),F(1,4)]
    ck(L[0]['type']=='begin' and L[0]['identity']==ident and [F(v) for v in L[0]['box']]==box and L[0]['dims']==[ns,nt,nr],'begin')
    rows=[r['row'] for r in L if r['type']=='node'];ck(len(rows)==ns*nt*nr//2,'node count');ys,yt,yr=nod(ns),nod(nt),nod(nr);b=list(map(float,box))
    X=np.zeros((ns,nt,nr));wid=F(0);cd=0;dv=0;out=0;ref=0;top=-9.;fb=0;cpu=0
    for (c,a,bb),r in zip(itertools.product(range(nr//2),range(ns),range(nt)),rows):
        s,t,z=(b[0]+b[1])/2+(b[1]-b[0])/2*ys[a],(b[2]+b[3])/2+(b[3]-b[2])/2*yt[bb],.25*yr[c+nr//2]
        lo,hi=map(F,r['value']);h=(hi-lo)/2;ck(r['index']==[a,bb,c] and r['q']==16 and r['complete'] and h==F(r['delta'])==sum(map(F,r['half'].values())),'ticket')
        cd=max(cd,abs(m(r['s'])-s),abs(m(r['t'])-t),abs(m(r['radius'])-z));wid=max(wid,h);fb+=r['fallback_panels'];cpu+=r['cpu'];top=max(top,float(hi))
        X[a,bb,c+nr//2]=X[a,bb,nr//2-1-c]=float((lo+hi)/2)
        v=e4(x[0],s,t,z,8)
        if not lo<=v<=hi: ref+=1;v=e4(x[0],s,t,z,24)
        out+=not lo<=v<=hi;dv=max(dv,abs(v-float((lo+hi)/2)))
    ck(cd<1e-14,'coordinates')
    cf=next(r for r in L if r['type']=='coefficients');C=np.einsum('ai,bk,cr,ikr->abc',dct(ys),dct(yt),dct(yr),X);d1=abs(C.ravel()-fl(cf['values'])).max()
    y=yr;zz=(1+y)/2;BM=np.zeros((nr,nr))
    for q in range(nr):
        p=Ch.cheb2poly([0]*q+[1]);BM[:,q]=dct(y)@Po.polyval(zz,[p[k]/(2*(k+1)*(k+3)) for k in range(len(p))])
    G=np.einsum('cm,abm->abc',BM,C);d2=abs(G.ravel()-fl(next(r for r in L if r['type']=='U')['values'])).max()
    eps=eint(x)+F(343,8)*wid;ck(eps==F(cf['epsilon']) and wid==F(cf['delta']),'epsilon')
    st=[('',G,box)];n=0;d3=0;leaf=F(0);mx=-9.
    for r in (r for r in L if r['type']=='box'):
        path,g,bx=st.pop();n+=1;tail=abs(g).sum()-abs(g[0,0,0]);up=g[0,0,0]+tail+float(eps)/6;d3=max(d3,up-float(F(r['U'][1])) if path=='' else 0)
        if path=='': d3=abs(up-float(F(r['U'][1])));root=up
        ck(r['path']==path and [F(v) for v in r['box']]==bx,'tree')
        if r['status']=='COVERED': ck(up<-1e-9 or F(r['U'][1])<0,'leaf');mx=max(mx,min(up,float(F(r['U'][1]))));leaf+=F(1,2**len(path))
        else:
            ck(r['status']=='SPLIT','status');ax=len(path)%2;M=[sub(ns if ax==0 else nt,q) for q in(-1,1)];mi=(bx[2*ax]+bx[2*ax+1])/2;ch=[]
            for i in(0,1):
                e=list(bx);e[2*ax+1-i]=mi;ch.append((path+str(i),np.einsum('xa,abc->xbc' if ax==0 else 'xb,abc->axc',M[i],g),e))
            st+=ch[::-1]
    end=L[-1];ck(end['state']=='COVERED' and leaf==1 and not st and end['parents']==[[*x,k] for k in range(4)] and end['fallback_panels']==fb,'end')
    print(''.join(map(str,x)),end['state'],'nodes',len(rows),'boxes',n,'root U upper %.5f'%root,'leaf max %.5f'%mx,'coef diff %.0e %.0e %.0e'%(d1,d2,d3),'delta %.1e'%wid,'eps/6 %.5f'%(eps/6),'E4 max %.4f'%top,'values outside',out,'refined',ref,'max diff %.1e'%dv,'fallback',fb,'sec',round(run[x]['seconds'][0],1),'BAD' if bad else 'ok',sorted(set(bad)),flush=True)
