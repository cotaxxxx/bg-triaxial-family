import json,sys,glob,os
from fractions import Fraction as F
from collections import defaultdict,Counter
R=sys.argv[1]; fl=lambda p:[round(float(F(x)),4) for x in p]
tot=defaultdict(float);use=Counter();spent=Counter()
def last(k): return k
unfinished=set()
rows={}
for f in sorted(glob.glob(R+'/*.jsonl')):
    n=os.path.basename(f)[:-6];L=[json.loads(l) for l in open(f)];rows[n]=L
    if L[-1]['statuses']!=['COVERED']: unfinished.add(n)
def gen(n):
    cur=[]
    for x in rows[n][1:-1]:
        if x['type']=='node': yield x,cur; cur=[]
        else: cur.append(x)
for grp,names in(('finished',set(rows)-unfinished),('unfinished',unfinished)):
    c=Counter();t=Counter();cs=Counter();ts=Counter()
    for n in names:
        for x,cur in gen(n):
            for s in cur:
                if s['type']!='stage': continue
                k=s['method']+str(s['n']); c[k]+=1;t[k]+=s['seconds'][0]
                if x['status'] in('SPLIT','DEPTH_LIMIT'): cs[k]+=1;ts[k]+=s['seconds'][0]
    print(grp,{k:(c[k],round(t[k],1),'on split boxes',cs[k],round(ts[k],1)) for k in t})
print('--- q14 sent, by quantity that opened the gate, and outcome')
o=Counter();oc=Counter()
for n in rows:
    for x,cur in gen(n):
        g=[s for s in cur if s['type']=='gate' and s['n']==10 and s['advance']]
        if g:
            q=tuple(k for k,v in g[0]['tests'].items() if v[3] and v[4]); dec=x['status']=='COVERED'; o[q,dec]+=1; oc[q,dec]+=sum(s['seconds'][0] for s in cur if s['type']=='stage' and s['n']>=14)
for k in sorted(o,key=str): print(k,o[k],round(oc[k],1))
print('--- where unfinished centre parents split: r0==0 vs r0>0, and E_star sign after E10')
for n in sorted(unfinished):
    k=int(n.split('_')[3])
    if k>3: continue
    c=Counter();dl=[]
    for x,cur in gen(n):
        if x['status'] in('SPLIT','DEPTH_LIMIT'):
            b=[F(v) for v in x['box']]; e=[s for s in cur if s['type']=='stage' and s['method']=='E']
            c['r0=0' if b[4]==0 else 'r0>0']+=1
        if x['status']=='DEPTH_LIMIT': dl.append((x,cur))
        elif x['status']=='SPLIT' and x['depth'] in(6,12,18): dl.append((x,cur))
    print(n,dict(c))
    for x,cur in dl[:3]+[d for d in dl if d[0]['status']=='DEPTH_LIMIT'][:2]:
        e=[s for s in cur if s['type']=='stage' and s['method']=='E']; d6=[s for s in cur if s['type']=='stage' and s['n']==6][0]['raw']
        print('  ',x['status'],x['depth'],fl(x['box']),{k:fl(v) for k,v in x['accepted'].items()},'E*',fl(e[0]['raw']['E_star']) if e else None,'Ec',fl(e[0]['raw']['e2_center']) if e else None,'d',[fl(e[0]['raw'][k]) for k in('e2_s','e2_t','e2_r')] if e else None,'I4/6',fl(d6['Hu_center']))
