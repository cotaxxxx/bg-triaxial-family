"""What makes the widths of the V3 development boxes?  Read from the frozen records; compared with sampled true derivative ranges (own code)."""
import json,sys,os,io,contextlib,numpy as np
from fractions import Fraction as F
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import p_c1_lib as q
D='/home/claude/pb3/evidence/astra/2026-12-26/PROPOSITION_P_PILOT_V3/dev/'
fl=lambda v:float(F(v))
for n,k,m in(('corner',5,0),('band',3,0),('centre',1,0)):
    R=[json.loads(l) for l in open(D+n+'.jsonl')]
    X=None
    for r in R:
        a=(r.get('result') or r)['assembly'];rows=(r.get('result') or r)['rows'];B=[r_ for r_ in rows if r_['args'][0]==(0 if len(a['components'])>1 else -1)][0]['args'][2];X=np.array([[fl(v) for v in p] for p in B[:4]]);h=(X[:,1]-X[:,0])/2
        s=[]
        for p,c in sorted(a['components'].items(),key=lambda t:int(t[0])):
            nd=[fl(v) for v in c['nodes']];w=1 if p=='-1' else h[int(p)];s.append('%s: mid %.2f node-range %.2f gauss %.2f aux %.2f (x%.3f)'%('value' if p=='-1' else 'd/d'+'strw'[int(p)],sum(nd)/2,nd[1]-nd[0],2*fl(c['angular']),2*fl(c['auxiliary']),w))
        print(n,'integrals',len(rows),'width %.2f'%fl(a['width']),'|',' ; '.join(s))
    c,rad,parts,val=q.box(k,m,1,X);print('   sampled truth: C at centre %.3f, ideal C1 radius >= %.3f'%(c,rad),np.round(parts,3),'| true C over the box %.3f .. %.3f'%val,flush=True)
