import sys,json,time;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s35fix')
from pathlib import Path
import mesh,maps,stage5
prev=Path('/tmp/r4');gi,plan,tot,L=maps.fixed_plan(16)
for n in mesh.face_names():
    c=sum(a*b for a,b in mesh.sampled_rows(plan,n));(prev/(n+'.jsonl')).write_text('{"point":{"cpu_seconds":0.0044}}\n'*c)
(prev/'VERIFY_TIMING.json').write_text(json.dumps(dict(point_verify_seconds=0.0044*mesh.total_points(plan),verified_points=mesh.total_points(plan))))
out=Path('/tmp/r5');out.mkdir()
class B:
    @staticmethod
    def tick():pass
t=time.process_time();r=stage5.run5(out,prev,16,B)
print('cpu',time.process_time()-t);r['actual'].pop('status',None);r['status']='-';print(json.dumps(r,indent=1))
