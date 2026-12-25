"""Audit of the v6 bundle 2c11327: own replay of the saved development ledger, node values, sample rule, cost. No bundle code is run."""
import sys,os,json,gzip,hashlib,math,itertools,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
import numpy as np, v5r_u as V
from numpy.polynomial import chebyshev as Ch, polynomial as Po
B='/home/claude/v6b/evidence/astra/2026-12-25/PROPOSITION_A_PILOT_V6/'
f=lambda p:(float(F(p[0]))+float(F(p[1])))/2
I=V.I;val=lambda ax,s,t,r:float(V.S(V.core(ax,I(s),I(t),I(r),4))[0])
S=[(7,14),(10,12),(13,11),(16,10)];T=[(6,16),(9,13),(12,12),(15,11),(18,10),(21,10),(24,9),(27,9)];Rr=[(F(29,10),24),(F(14,5),26),(F(12,5),30),(F(21,10),36)]
tab=lambda x:(S[x[1]],T[x[2]],Rr[0 if x[0]==1 else x[1]])
E=lambda r,n:4*F(2)**28/(F(r)**(n-1)*(F(r)-1));eint=lambda x:E(*tab(x)[2])+F(7,2)*E(*tab(x)[0])+F(49,4)*E(*tab(x)[1])
L=[json.loads(l) for l in gzip.open(B+'dev/full.jsonl.gz','rt')];x=tuple(L[0]['shape']);print('dev',x,L[0]['box'],L[0]['dims'],[k for k in {r['type'] for r in L}])
ns,nt,nr=[n for _,n in tab(x)];assert L[0]['dims']==[ns,nt,nr]
rows=[r['row'] for r in L if r['type']=='node'];nod=lambda n:-np.cos((2*np.arange(n)+1)*np.pi/(2*n))
sm,sh=1+.55*x[1]+.275,.275;tm,th=1+.625*x[2]+.3125,.3125;ys,yt,yr=nod(ns),nod(nt),nod(nr)
X=np.zeros((ns,nt,nr));wid=F(0);cd=0;dv=0;out=0;part=0
for (c,a,b),r in zip(itertools.product(range(nr//2),range(ns),range(nt)),rows,strict=True):
    assert r['index']==[a,b,c] and r['q']==16 and r['complete'];s,t,z=sm+sh*ys[a],tm+th*yt[b],.25*yr[c+nr//2]
    cd=max(cd,abs(f(r['s'])-s),abs(f(r['t'])-t),abs(f(r['radius'])-z));lo,hi=F(r['value'][0]),F(r['value'][1]);h=(hi-lo)/2;assert h==F(r['delta'])==sum(map(F,r['half'].values()));wid=max(wid,h)
    X[a,b,c+nr//2]=X[a,b,nr//2-1-c]=float((lo+hi)/2)
    if (a*7+b*5+c*3)%4==0: v=val(x[0],s,t,z);part+=1;dv=max(dv,abs(v-float((lo+hi)/2)));out+=not(float(lo)-1e-9<=v<=float(hi)+1e-9)
print('nodes',len(rows),'coordinate error',cd,'delta',float(wid),'values against mine:',part,'max diff',dv,'outside',out)
def dct(y): n=len(y);M=np.array([np.cos(m*np.arccos(y)) for m in range(n)])*2/n;M[0]/=2;return M
C=np.einsum('ai,bk,cr,ikr->abc',dct(ys),dct(yt),dct(yr),X);co=np.array([[float(F(v,2**128)) for v in p] for p in next(r for r in L if r['type']=='coefficients')['values']]).mean(1).reshape(ns,nt,nr)
print('coefficients max diff',abs(C-co).max())
y=nod(nr);z=(1+y)/2;BM=np.zeros((nr,nr))
for m in range(nr):
    p=Ch.cheb2poly([0]*m+[1]);BM[:,m]=dct(y)@Po.polyval(z,[p[j]/(2*(j+1)*(j+3)) for j in range(len(p))])
G=np.einsum('cm,abm->abc',BM,C);u=np.array([[float(F(v,2**128)) for v in p] for p in next(r for r in L if r['type']=='U')['values']]).mean(1).reshape(ns,nt,nr);print('U coefficients max diff',abs(G-u).max())
eps=eint(x)+F(343,8)*wid;bx=[r for r in L if r['type']=='box'];print('epsilon equal',eps==F(next(r for r in L if r['type']=='coefficients')['epsilon']),float(eps));tail=abs(G).sum()-abs(G[0,0,0]);print('upper mine',G[0,0,0]+tail+float(eps)/6,'theirs',float(F(bx[0]['U'][1])),'boxes',len(bx),bx[0]['status'],'end',L[-1]['state'],L[-1]['parents'])
for fn in('axis2.jsonl','offgrid1.jsonl'):
    n=o=0
    for l in open(B+'dev/'+fn):
        r=json.loads(l);ax=2 if 'axis2' in fn else 1;v=val(ax,f(r['s']),f(r['t']),f(r['radius']));n+=1;o+=not(float(F(r['value'][0]))-1e-9<=v<=float(F(r['value'][1]))+1e-9)
    print(fn,'rows',n,'outside',o)
# sample
inp=B+'inputs/';prior={tuple(d['root'][:3]) for g in('v3','v4','v5') for d in json.load(open(inp+g+'.json')) if d['root'][3]<4}
run=json.load(open('/home/claude/v5res/out/result/run.json'))['jobs'];stt=json.load(open(inp+'status.json'));print('status copy equal',stt=={k:v['statuses'] for k,v in run.items()})
cor=[(1,3,7),(2,3,7)];fail=sorted({tuple(map(int,k.split('_')[:3])) for k,v in run.items() if not set(v['statuses'])<={'COVERED','INHERITED'}}-set(cor))
ex=prior|set(cor)|{(1,2,7),(2,3,4),(1,0,2),(2,0,5),(1,1,2),(2,1,2),(1,2,4),(2,2,5)}
new=[min((hashlib.sha256(f'A20261208|{i}|{j}|{l}'.encode()).digest(),(i,j,l)) for l in range(8) if (i,j,l) not in ex)[1] for i in(1,2) for j in range(4)]
al=cor+fail+new;txt=open(B+'REGISTER.md').read();print('sample',[' '.join(''.join(map(str,q)) for q in g) for g in(cor,fail,new)],all(' '.join(''.join(map(str,q)) for q in g) in txt for g in(cor,fail,new)),len(set(al)))
print('v5 pilot input equal',open(inp+'v5.json').read()==open('/home/claude/v5b/evidence/astra/2026-12-25/PROPOSITION_A_PILOT_V5/inputs/pilot.json').read())
# cost: seconds per angular node on the research PC
c=n=0
for fn in glob.glob('/home/claude/v5res/out/result/*.jsonl'):
    for l in open(fn):
        if '"Q"' in l:
            r=json.loads(l)
            if r['type']=='stage' and r['task']['method']=='Q' and r['task']['n']==16: q=r['raw'][0]['_integrals']['center_e4'];c+=q['integral_cpu_s'];n+=q['nodes']
per=c/n;pan=[r['panels'] for r in rows];p2=[json.loads(l)['panels'] for l in open(B+'dev/axis2.jsonl')];dn=sum(r['cpu'] for r in rows)/sum(r['nodes'] for r in rows)
print('research PC s per angular node',per,'dev machine',dn,'ratio',dn/per,'panels',min(pan),max(pan),'axis2',min(p2),max(p2))
N=lambda q:math.prod(n for _,n in tab(q))//2
print('at 64 panels',{''.join(map(str,q)):round(N(q)*64*256*per) for q in al},'total h',sum(N(q)*64*256*per for q in al)/3600)
