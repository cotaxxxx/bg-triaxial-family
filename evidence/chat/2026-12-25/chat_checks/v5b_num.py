"""Audit of the v5 bundle: development receipts against my own floating point values (points) and my own enclosure (grid). Runs no bundle code."""
import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
import numpy as np, v5r_u as V, v4_points_quad as Q, v5b_plan as P
B='/home/claude/v5b/evidence/astra/2026-12-25/PROPOSITION_A_PILOT_V5/dev/'
f=lambda p:(float(F(p[0])),float(F(p[1])))
I=V.I;R=1/16
for i in(1,2):
    d=json.load(open(B+f'point{i}.json'))['raw'];s,t=float(F(d['P'][0])),float(F(d['P'][2]));z=I(0.)
    a=V.S(V.core(d['axis'],I(s),I(t),z,4));_,g=V.core(d['axis'],I(s),I(t),z,4,True)
    print('point',i,'S0 mine',a,'theirs',f(d['S0']));print('  Ds,Dt mine',[V.S(x) for x in g],'theirs',f(d['Ds']),f(d['Dt']))
    n=len(d['R6']);print('  R6 first/last mine',V.S(V.core(d['axis'],I(s),I(t),I(0.,R/n),6)),V.S(V.core(d['axis'],I(s),I(t),I(R-R/n,R),6)),'theirs',f(d['R6'][0]),f(d['R6'][-1]))
for n in(8,16,32):
    d=json.load(open(B+f'grid-{n}-14-8.json'))['raw'];C=[float(F(x)) for x in d['P']]
    print('grid',n,'U upper mine, 1 piece %.3f, 8 pieces %.3f'%(P.Uup(2,C,1),P.Uup(2,C,8)))
# component receipts: E,H at interior points
bad=0;N=0;rng=np.random.default_rng(5)
for l in open(B+'units.jsonl'):
    r=json.loads(l);b=[float(F(x)) for x in r['box']];ax=r['task']['axis'];raw=r['raw'];m=r['task']['method']
    chk=[]
    for k in range(6):
        s,t,x=[b[2*j]+(b[2*j+1]-b[2*j])*rng.random() for j in range(3)];x=max(x,1e-2)
        if x>b[5]: x=b[5]
        g,e=Q.val(ax,s,t,x);h=g/x;u=(e-h)/(2*x*x)
        for key,v in(('H',h),('e2',e),('Hu',u),('E_star',e)):
            if key in raw and not m.startswith('point'): chk.append((key,v,f(raw[key])))
    if m.startswith('point'):
        s,t,x=[(b[2*j]+b[2*j+1])/2 for j in range(3)];g,e=Q.val(ax,s,t,x);chk.append(('e2pt',e,f(raw['e2'])))
        if 'g' in raw: chk.append(('gpt',g,f(raw['g'])))
    if m=='Q':
        for k in range(4):
            s,t=[b[2*j]+(b[2*j+1]-b[2*j])*rng.random() for j in range(2)];g,e=Q.val(ax,s,t,1e-3);chk.append(('A',e,f(raw['A'])))
    for k,v,(lo,hi) in chk:
        N+=1
        if not lo-2e-6<=v<=hi+2e-6: bad+=1;print('OUT',m,r['task']['n'],k,v,lo,hi)
print('component point checks',N,'outside',bad)
