# real five-direction assembly of two layer faces, through the bundle's own phases (point, sample, coef, restrict); compared with my own quadrature. No sign or size of W3 reported.
import sys,os,time,json,random;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/m1')
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import run,tickets as T,mesh,maps,numpy as np
FACES=sys.argv[2].split(',')
out=run.OUT=Path(sys.argv[1]);d=out/'tickets';d.mkdir(parents=True,exist_ok=True);b=run.Budget(False)
plan=T.plan(b.tick);T.init(d,plan,'rehearsal','/tmp/b2/kernel.so')
T.INDEX={k:v for k,v in T.INDEX.items() if k[3] in FACES};full=mesh.face_names;mesh.face_names=lambda:FACES
print('tickets',len(T.INDEX),'points',sum(n for _,n in T.INDEX.values()),flush=True)
for ph in ('point','sample','coef','restrict'):
    t=time.time();run.phase(ph,2,b);c=sum(json.loads(l)['cpu_ns'] for l in open(out/'metrics.jsonl') if '"ticket":["%s"'%ph in l)/1e9
    sz=sum(p.stat().st_size for p in d.glob(ph+'_*.bin'));print(ph,'wall %.0f cpu %.0f s, files %.2f MB'%(time.time()-t,c,sz/1e6),flush=True)
