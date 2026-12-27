# every ticket (284 shapes x 37 tables): random and extreme points through the bundle's own code; reports failures and cost only
import sys,time,random,collections;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/m1')
import tickets as T,mesh,poly5 as P;from geometry import aa;from evaluate import BetaGroup
plan=T.plan(T.noop);T.init('/tmp',plan,'x','/tmp/b2/kernel.so');part=int(sys.argv[1]);random.seed(part);bad=collections.Counter();n=0;t=time.process_time();worst=0
for idx,key in enumerate(T.INDEX):
    if idx%2!=part:continue
    g,s,tt,name=key;rows=mesh.sampled_rows(plan[g]['rows'][s][tt],name)
    for i in {random.randrange(len(rows)),random.choice([0,len(rows)-1])}:
        j=random.choice([0,rows[i][0]-1,random.randrange(rows[i][0])])
        try:
            G=BetaGroup(T.actual_point(key,i,j,0))
            for k in {0,rows[i][1]-1}:
                p=T.actual_point(key,i,j,k);rec,W=G.point(p,G.table(p),T.LIB,aa(T.TOL));P.centre(W,aa(T.TOL));n+=1;worst=max(worst,float(W.rad()/aa(T.TOL)))
        except Exception as e:bad[(name[0],repr(e)[:80])]+=1;print(key,i,j,repr(e)[:120],flush=True)
print('part',part,'points',n,'failures',dict(bad),'largest halfwidth/allowed %.3g'%worst,'cpu %.0f'%(time.process_time()-t))
