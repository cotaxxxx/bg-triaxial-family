"""Audit of the v5 bundle: exact re-assembly of the leading receipts with my own code, sample list, hashes. Runs no bundle code."""
import json,glob,os,sys,hashlib
from fractions import Fraction as F
B='/home/claude/v5b/evidence/astra/2026-12-25/PROPOSITION_A_PILOT_V5/'
iv=lambda p:(F(p[0]),F(p[1]))
def mul(a,b): v=[x*y for x in a for y in b]; return min(v),max(v)
R=F(1,16)
def T(a):
    # own primitive of (1-v^2)(Rv-a)^2/8 on [a/R,1]
    P=lambda v: R*R*v**3/3-R*a*v*v+a*a*v-R*R*v**5/5+R*a*v**4/2-a*a*v**3/3
    return (P(F(1))-P(a/R))/8
def asm(d,n):
    P=[F(x) for x in d['P']];hs,ht=(P[1]-P[0])/2,(P[3]-P[2])/2;w=iv(d['W'])[1]/2
    lo,hi=iv(d['S0'])
    for g,h in((d['Ds'],hs),(d['Dt'],ht)):
        q=mul((-h,h),iv(g));lo+=q[0];hi+=q[1]
    lo=(lo-w)/6;hi=(hi+w)/6
    q=mul((F(0),R/16),iv(d['R5']));lo+=q[0];hi+=q[1]
    for i in range(n):
        c=T(R*i/n)-T(R*(i+1)/n);assert c>=0;q=mul((F(0),c),iv(d['R6'][i]));lo+=q[0];hi+=q[1]
    o=iv(d['old']);return (lo,hi),(max(lo,o[0]/6),min(hi,o[1]/6)),float(w/3)
print('T(0)=R^2/60',T(F(0))==R*R/60)
for f in sorted(glob.glob(B+'dev/grid-*.json')):
    r=json.load(open(f));d=r['raw'];n=len(d['R6']);new,m,w=asm(d,n)
    assert d['nodes']==d['panels']*d['q']**2 and d['fallback']==0 and m[0]<=m[1]
    print(os.path.basename(f),d['P'],'U new [%.5f, %.5f] meet up %.5f'%(new[0],new[1],m[1]),'W/6 %.5f'%w,'nodes',d['nodes'],'s %.2f'%r['seconds'])
tick=0
for l in open(B+'dev/leading.jsonl'):
    r=json.loads(l)
    if r['type']!='stage': tick+=1;continue
    d=r['raw'][0];n=len(d['R6']);new,m,_=asm(d,n);assert iv(r['result']['details']['new'])==new and iv(r['result']['after']['Hu'])==m;print('leading ticket equal',d['P'],float(m[1]))
print('reuse rows',tick)
sys.set_int_max_str_digits(0)
J=json.load(open(B+'inputs/pilot.json'));S=[(x['kind'],tuple(x['root'])) for x in J];from collections import Counter
print(Counter(k for k,_ in S),len(set(r for _,r in S)));print(S)
v3={tuple(d['root']) for d in json.load(open(B+'inputs/v3.json'))};v4={tuple(d['root']) for d in json.load(open(B+'inputs/v4.json'))}
print('new/arc overlap with v3,v4:',[r for k,r in S if k!='retry' and r in v3|v4],'dev overlap',[r for _,r in S if r in((2,3,7,0),(1,0,2,0),(1,0,2,1))],'retry in old',all(r in v3|v4 for k,r in S if k=='retry'))
print(hashlib.sha256(open(B+'inputs/pilot.json','rb').read()).hexdigest())
