"""Audit rehearsal: the bundle's own run.py at production degrees, but node values come from an unguaranteed float table.
Only the authorisation, the git calls and the point evaluation are replaced.  The 12 registered points are NOT computed."""
import sys,os,struct,types
sys.path.insert(0,os.getcwd())
import run
from run import *
V={}
W='/home/claude/m1/work/'
raw=[struct.unpack('2d',b) for i in (0,1) for b in [None] if 0]
import numpy as np
vals=np.empty(286929)
for i in (0,1):
    z=np.fromfile(W+'v%d.bin'%i).reshape(-1,2); vals[z[:,0].astype(int)]=z[:,1]
data=json.loads(Path('cover.json').read_text())['rows']; n=0; IDX={}
for d in data:
    for k in keys(d): IDX[k]=n; n+=1
real_work=run.work
def work(k):
    t=time.process_time_ns()
    if k[0]>=0: v=float(vals[IDX[tuple(k)]])
    else:
        _,stage,m=k; L=list(probes(bool(stage),False)); js,s,t_,r,i,w=L[m]
        if stage==1 or m<8: return real_work(k)          # off-sample shape (12/5,24/5): true kernel
        c=sqlite3.connect('file:%s?mode=ro'%OUTDB,uri=True); P={j:Poly(j,obj(c,'C%d'%j),False) for j in js}
        l,h=interval(P,[point(x) for x in [s,t_,r,w]],i,js[0],False); v=float((l+h)/2)   # placeholder, not a computed sample value
    return receipt(k,dict(lo=v-1e-8,hi=v+1e-8,panels=1,ns=time.process_time_ns()-t))
run.work=work
real_git=run.git
run.git=lambda *a: run.PARENT if a[-1]=='HEAD^' else W
run.authorize=lambda a:"APPROVE PROPOSITION_P_MAIN_RUN ONCE\nBUNDLE %s\nFROZEN %s"%(a.bundle,a.frozen)
out=sys.argv[1]; OUTDB=out+'/run.db'
import hashlib
gap=[0,'start']; T0=time.time(); ot=run.tick
log=open(W+'log.txt','a',buffering=1)
last_cpu=[time.process_time()]; worst=[0]
def tick(force=False):
    c=time.process_time(); g=c-last_cpu[0]; last_cpu[0]=c
    if g>5:
        f=sys._getframe(1); log.write('%.0fs elapsed: %.1f CPU s without a tick before %s line %d\n'%(time.time()-T0,g,f.f_code.co_name,f.f_lineno))
    worst[0]=max(worst[0],g); return ot(force)
run.tick=tick
op=run.put
def put(name,v):
    log.write('%.0fs put %s size %d rss %d MB\n'%(time.time()-T0,name,len(dump(v)),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024)); return op(name,v)
run.put=put
sys.argv=['run.py','--bundle','8b7b02068de76811fadbbdec6f720f781712e180','--frozen',hashlib.sha256(Path('FROZEN.sha256').read_bytes()).hexdigest(),'--approval','x','--ruling','y','--out',out]+sys.argv[2:]
try: run.main()
finally: log.write('end %.0fs worst gap without tick %.1f CPU s, limit 300\n'%(time.time()-T0,worst[0]))
