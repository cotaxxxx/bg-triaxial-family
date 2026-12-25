import json,sys,glob,os,random
sys.path.insert(0,'/home/claude/ck')
from fractions import Fraction as F
from collections import Counter,defaultdict
from anc import *
random.seed(7); R=sys.argv[1]
won=Counter(); wt=defaultdict(float); lt=defaultdict(float); badtree=0;n=out=wrong=0; worst=[]
for f in sorted(glob.glob(R+'/result/*.jsonl')):
    D=[json.loads(l) for l in open(f)]; ax=D[0]['root'][0]; par=[F(x) for x in D[0]['box']]
    exp={'':par}; st=[]
    for r in D:
        if r['type']=='stage': st.append(r); continue
        if r['type']!='node': continue
        b=[F(x) for x in r['box']]; p=r['path']
        if exp.pop(p,None)!=b: badtree+=1
        if r['status']=='SPLIT':
            w=[(b[2*i+1]-b[2*i])/(par[2*i+1]-par[2*i]) if par[2*i+1]>par[2*i] else 0 for i in range(3)]; i=w.index(max(w)); m=(b[2*i]+b[2*i+1])/2
            lo=list(b);hi=list(b);lo[2*i+1]=m;hi[2*i]=m; exp[p+'0']=lo;exp[p+'1']=hi
            for s in st: wt[(r['depth']<0,s['method'],s['n'])]+=s['seconds'][0]
        if r['status']=='COVERED':
            won[(st[-1]['method'],st[-1]['n'])]+=1
            for s in st: lt[(s['method'],s['n'])]+=s['seconds'][0]
            A=[[float(F(x)) for x in r['accepted'][k]] if k in r['accepted'] else None for k in ('H','e2')]
            for _ in range(2):
                c=[float(b[2*i])+float(b[2*i+1]-b[2*i])*random.random() for i in range(3)]
                if c[2]<1e-3: c[2]=1e-3
                if c[2]>.97: c[2]=max(float(b[4]),.97)
                E,H=jets(ax,*c,P=12); v=[H[0,0,0][0],E[0,0,0][0]]
                for k in (0,1):
                    if A[k]:
                        n+=1
                        if not A[k][0]-4e-3<=v[k]<=A[k][1]+4e-3: out+=1; worst.append((os.path.basename(f),p,k,v[k],A[k],c))
                q=r['inequality']; ok={'H>0':v[0]>-4e-3,'H<0':v[0]<4e-3,'e2<0':v[1]<4e-3,'Hu<0':v[1]-v[0]<4e-3}[q]; wrong+=not ok
        st=[]
    if exp and set(D[-1]['statuses'])<={'COVERED'}: badtree+=1
print('tree problems',badtree); print('leaf decided by',won); print('time on leaves',{k:round(v) for k,v in lt.items()}); print('time on split boxes',{k[1:]:round(v) for k,v in wt.items()})
print('values',n,'outside',out,'wrong sign',wrong); print(*worst[:12],sep='\n')
