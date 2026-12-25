"""Audit of the main-run bundle 197bd7d: job plan, provenance table, timing, inheritance history. Runs no bundle code."""
import json,glob,os,itertools,hashlib
from collections import Counter
from fractions import Fraction as F
B='/home/claude/mb/evidence/astra/2026-12-25/PROPOSITION_A_MAIN_RUN/'
J=[tuple(x) for x in json.load(open(B+'jobs.json'))]
C=list(itertools.product((1,2),range(4),range(8)));A=list(itertools.product((1,2),range(4),range(8),range(16)))
print('jobs',len(J),'equal expected order',J==C+[a for a in A if 4<=a[3]<12]+[a for a in A if a[3]>=12])
rows=[l.rstrip('\n').split('\t') for l in open(B+'SOURCES.tsv')];print(rows[0],len(rows)-1);print(rows[1])
inh=Counter();cov=Counter();st={}
for base in('v3res/x/out/result','v4res/out/result','v5res/out/result'):
    for f in glob.glob('/home/claude/'+base+'/*.jsonl'):
        n=os.path.basename(f)
        last=None
        for l in open(f):
            if '"INHERITED"' in l and '"node"' in l:
                r=json.loads(l)
                if r.get('status')=='INHERITED': inh[base[:2],n,r.get('scope')]+=1
            last=l
        st[base[:2],n[:-6]]=json.loads(last).get('statuses')
print('inherited nodes',dict(inh));print('near sphere parents k>=4 tried:',{k:v for k,v in st.items() if k[1].split('_')[1:3]==['0','0'] and int(k[1].split('_')[3])>=4})
v4=json.load(open('/home/claude/v4res/out/result/run.json'))['jobs'];S={1:0,2:0}
for k,v in v4.items():
    q=k.split('_');z=1 if 4<=int(q[3])<12 else 2 if int(q[3])>=12 else 0
    if z and q[4]=='parent': S[z]+=v['seconds'][0]
v6=json.load(open('/home/claude/v6res/out/run.json'))['rows'];c=sum(r['seconds'][0] for r in v6)
print('v6 sum',c,'middle16',S[1],'pole16',S[2],'projection h',(8618.66+S[1]*32+S[2]*16)/3600)
seen={tuple(map(int,k[1].split('_')[:4])) for k in st if len(k[1].split('_'))>=4 and k[1][0].isdigit()}
print('k>=4 parents ever computed',len([x for x in seen if x[3]>=4]),'of 768; by status',Counter('closed' if set(st[k])<={'COVERED','INHERITED'} else 'open' for k in st if k[1][0].isdigit() and int(k[1].split('_')[3])>=4))
t=json.load(open(B+'dev/timing.json'));print(json.dumps(t)[:900]);g=json.load(open(B+'dev/regression.json'));print({k:(len(v) if isinstance(v,list) else v) for k,v in g.items() if k!='gate'});print(g['point'],g['outer'])
