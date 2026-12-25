"""Audit of the v5 centre design: figures cited from the v3/v4 ledgers, sample selection, and width data for the four-derivative route."""
import sys,json,glob,os,hashlib,itertools
from fractions import Fraction as F
from statistics import median as md
from collections import Counter,defaultdict
V3,V4=sys.argv[1:3]; f=lambda x:float(F(x)); zone=lambda n:0 if int(n.split('_')[3])<4 else 1
def load(R):
    for p in sorted(glob.glob(R+'/*.jsonl')):
        n='_'.join(os.path.basename(p).split('_')[:4]); kind=os.path.basename(p)[:-6].split('_')[4]; cur=[]
        L=[json.loads(l) for l in open(p)]
        for x in L[1:-1]:
            if x['type']=='node': yield n,kind,x,cur; cur=[]
            else: cur.append(x)
ang=lambda r,k:f(r['raw']['_integrals'][k]['widths']['angular'][1])
fam3=defaultdict(dict);fam4=defaultdict(dict);cnt=Counter();secs=Counter();E10=[];fl27=[];dl0=Counter();u105=[];q14=Counter();cost14=Counter()
W=[];nine=[]
for n,kind,x,cur in load(V3):
    if zone(n): continue
    b=[f(v) for v in x['box']]
    for s in cur:
        if s['type']!='stage': continue
        I=s['raw']['_integrals']
        if 'center_e4' in I:
            fam3[n,kind,x['path']][s['n']]=(ang(s,'zero_e2'),ang(s,'center_e4'))
        k='center_e4' if 'center_e4' in I else None
        if k and s['n']>=14: W.append((n,len(x['path']),b,f(I[k]['widths']['nodes'][1])/6,[f(v)/6 for v in I[k]['value']],s['n']))
for n,kind,x,cur in load(V4):
    if zone(n): continue
    b=[f(v) for v in x['box']]; st={}
    for s in cur:
        if s['type']!='stage': continue
        st[s['n'],s['method']]=s
        if s['method']=='E': E10.append(s['seconds'][0])
        I=s['raw']['_integrals']
        if 'box_g' in I and 'box_e2' in I and b[4]>0: fam4[n,kind,x['path']][s['n']]=(ang(s,'box_e2'),ang(s,'box_g')/b[4])
    if (14,'C1') in st:
        q14[x['status']]+=1
        for q in(14,16):
            if (q,'C1') in st and x['status']=='SPLIT': cost14[q]+=st[q,'C1']['seconds'][0]
        if n.endswith('_0'): q14['k0',x['status']]+=1
    if x['status']=='DEPTH_LIMIT':
        if n.endswith('_0'): dl0['r0=0' if b[4]==0 else 'r0>0']+=1
        if n=='1_1_1_0': u=st[6,'direct']['after']['Hu']; u105.append(f(u[1])-f(u[0]))
        if (10,'C1') in st:
            s=st[10,'C1'];R=s['raw'];I=R['_integrals'];m=(b[4]+b[5])/2
            o={}
            for t,g,dv in(('H','center_g',m),('e2','center_e2',1)):
                Fw=f(I[g]['widths']['angular'][1])/dv; P=(f(I[g]['widths']['nodes'][1])+f(I[g]['widths']['fallback'][1]))/dv+sum(f(R[f'{t}_{a}_term'][1])-f(R[f'{t}_{a}_term'][0]) for a in 'str'); o[t]=(P,Fw)
            if n=='2_0_7_1': fl27.append(o)
            elif n.endswith('_0') and any(p<=q for p,q in o.values()): dl0['floor']+=1
a=[v for v in fam4.values() if 16 in v]; c=[v for v in fam3.values() if 16 in v]; print('families',len(a),len(c))
for q in(6,10,14,16): print(q,*['%.5g/%.5g'%(min(z),md(z)) for z in([v[q][0] for v in a],[v[q][1] for v in a],[v[q][0] for v in c],[v[q][1] for v in c],[v[q][1]/6 for v in c])])
print('E10',len(E10),round(md(E10),4),'q14 stages',{str(k):v for k,v in q14.items()},{k:round(v,2) for k,v in cost14.items()},'DL k0',dict(dl0),'u105',len(u105),round(md(u105),3))
print('27',len(fl27),{t:(round(md(o[t][0] for o in fl27),7),round(md(o[t][1] for o in fl27),7)) for t in('H','e2')},all(p<=q for o in fl27 for p,q in o.values()))
# sample
used={tuple(map(int,os.path.basename(p).split('_')[:4])) for R in(V3,V4) for p in glob.glob(R+'/*.jsonl')}
h=lambda x:hashlib.sha256(('A20261208|%d|%d|%d|%d'%x).encode()).digest()
for i,j in itertools.product((1,2),range(4)):
    g=sorted([(i,j,l,k) for l in range(8) for k in range(4)],key=lambda x:(h(x),x)); print((i,j),[(x[2:],g.index(x)+1) for x in g if x not in used][:2],end=' ')
print()
# width of I4/6 (node part) against box size
print('I4/6 node width: parent depth ds dt b width upper lower')
seen=Counter()
for n,d,b,w,v,q in sorted(W,key=lambda z:(z[0],z[1],z[5])):
    if q!=14 or seen[n,d]>=2: continue
    seen[n,d]+=1; print(n,d,'%.4f %.4f %.4f'%(b[1]-b[0],b[3]-b[2],b[5]),'%.3f'%w,'%.3f %.3f'%(v[1],v[0]))
