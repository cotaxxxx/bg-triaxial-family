import sys;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/m1')
import tickets as T,mesh,numpy as np
from pathlib import Path
plan=T.plan(T.noop);T.init('/tmp/face/tickets',plan,'rehearsal','/tmp/b2/kernel.so')
raw=comp=0
for k in T.jobs('restrict'):
    if k[3] in('L05','U05'):raw+=T.load(k).nbytes;comp+=T.path(k).stat().st_size
tot=sum(int(np.prod((plan[g]['ns'],plan[g]['nt'],*map(max,zip(*[mesh.table_dims(p,n) for r in plan[g]['rows'] for p in r])))))*8 for (i,j),(g,_) in T.PARENTS.items() for n in mesh.face_names())
co=sum(T.path(('coef',g,n)).stat().st_size for g in (0,1) for n in('L05','U05'));cr=sum(T.load(('coef',g,n)).nbytes for g in (0,1) for n in('L05','U05'))
s=sum(T.path(k).stat().st_size for k in T.jobs('sample') if k[4] in('L05','U05'))
print('restrict raw %.0f MB, stored %.1f MB, ratio %.3f; all restrict raw %.2f GB -> stored about %.2f GB'%(raw/1e6,comp/1e6,comp/raw,tot/1e9,tot*comp/raw/1e9))
print('coef ratio %.3f -> about %.0f MB of 915; sample %.2f bytes per point -> about %.0f MB'%(co/cr,915*co/cr,s/253612,s/253612*20.73))
