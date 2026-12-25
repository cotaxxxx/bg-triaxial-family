"""Audit planning check (floats, no guarantee): for v3 centre boxes with r>0 whose e'' was positive, is e'' also positive on [0,b] for the same shapes? Also l=0 parents and DEPTH_LIMIT boxes."""
import sys,glob,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from collections import Counter,defaultdict
from v4_design_pole import g12,quad
Q=quad(8,8,1.,5)
print('quad check',g12(1,1.3,3.8,.05,Q)[1],g12(1,1.3,3.8,.05)[1])
memo={}
def e2(ax,s,t,r):
    k=(ax,s,t,r)
    if k not in memo: memo[k]=g12(ax,float(s),float(t),float(r),Q)[1]
    return memo[k]
R=sys.argv[1];tot=Counter();ma=defaultdict(list)
for p in '1_0_4_0 2_0_4_0 2_1_7_0 2_3_6_0'.split():
    pos=set();nd={}
    for l in open(f'{R}/{p}_parent.jsonl'):
        r=json.loads(l)
        if r['type']=='stage' and 'e2' in r['raw'] and F(r['raw']['e2'][0])>0: pos.add(r['path'])
        if r['type']=='node': nd[r['path']]=r
    for path,n in nd.items():
        b=[F(x) for x in n['box']]
        if b[4]==0: continue
        c='E>0' if path in pos else None
        if n['status']=='DEPTH_LIMIT': c='DEPTH'
        if not c: continue
        v=[e2(int(p[0]),s,t,r) for s in b[:2] for t in b[2:4] for r in (0,b[5]/2,b[5])]
        tot[p,c,'all>0' if min(v)>0 else 'all<0' if max(v)<0 else 'mixed']+=1; ma[p,c].append((min(v),max(v)-min(v)))
for k,v in sorted(tot.items()): print(k,v)
for k,v in ma.items(): print(k,'min e2 %.4f..%.4f'%(min(x[0] for x in v),max(x[0] for x in v)),'spread max %.4f'%max(x[1] for x in v))
print('parents with l=0:')
for f in sorted(glob.glob(R+'/*_parent.jsonl')):
    p=os.path.basename(f)[:-13]
    if p.split('_')[2]!='0': continue
    D=[json.loads(l) for l in open(f)]; print(p,D[-1]['statuses'],D[-1]['opened'],round(D[-1]['seconds'][0],1),'root q6',next((round(r['seconds'][0],2) for r in D if r['type']=='stage'),None))
