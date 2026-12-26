import sys,json,sqlite3,random;sys.path.insert(0,'/home/claude/k1/rep')
from sreplay import *                       # corrected certification only (compiled), panel counts
import kernel
A_=sqlite3.connect('file:/home/claude/k1/out/run.db?mode=ro&immutable=1',uri=True);B_=sqlite3.connect('file:/home/claude/p2/z/out/run.db?mode=ro&immutable=1',uri=True)
g=lambda n:json.loads(B_.execute('select data from artifact where id=?',(n,)).fetchone()[0])
i=g('info');print({k:i[k] for k in('run_id','mock','versions','bundle','approval','frozen')});print('events',B_.execute('select msg from events').fetchall(),'artifacts',[r[0] for r in B_.execute('select id from artifact')])
old={k:json.loads(d) for k,d in A_.execute('select id,data from ledger')};new={k:json.loads(d) for k,d in B_.execute('select id,data from ledger')}
D=2**64;print('rows',len(new),'same ids',set(old)==set(new),'overlap',sum(max(old[k]['lo'],new[k]['lo'])<=min(old[k]['hi'],new[k]['hi']) for k in new),'max mid diff',max(abs(old[k]['lo']+old[k]['hi']-new[k]['lo']-new[k]['hi']) for k in new)/2/D)
s=lambda p:sum(p) if isinstance(p,list) else p
print('panels changed at',sum(old[k]['panels']!=new[k]['panels'] for k in new),'fewer',sum(s(new[k]['panels'])<s(old[k]['panels']) for k in new),'total',sum(s(v['panels']) for v in old.values()),sum(s(v['panels']) for v in new.values()),'max half',max(v['hi']-v['lo'] for v in new.values())/2/D)
grid_=[k for k in new if json.loads(k)[0]>=0];random.seed(5);n=ok=0
for k in random.sample(grid_,20000):
    t=tuple(json.loads(k));v,_=one(t);p=v[:2] if t[0] in(2,4) else v[0];n+=1;ok+=p==new[k]['panels']
print('panel counts equal to the corrected compiled certification',ok,'of',n)
sys.path.insert(0,'/home/claude/r2/c/evidence/astra/2026-12-26/PROPOSITION_P_MAIN_RUN_R2')
for m in('angular','other','axis','kernel','poly','grid','bounds'): sys.modules.pop(m,None)
import kernel,grid as gr,poly;assert 'R2' in kernel.__file__
n=ok=0
for j in range(5):
    for k in random.sample([k for k in grid_ if k.startswith('[%d,'%j)],12):
        t=tuple(json.loads(k));tb=tabs[j];r=poly.receipt(t,kernel.calc(j,*gr.node(tb,t),0,False,2*t[4]+1==tb["rows"][t[1]][3]));n+=1;ok+=(r['lo'],r['hi'],r['panels'])==(new[k]['lo'],new[k]['hi'],new[k]['panels'])
print('R2 kernel rerun, identical',ok,'of',n)
