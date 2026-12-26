import sys,time;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s35')
from stages34 import *;from native import Native
lib=Native('/tmp/b1/kernel.so')
for i in map(int,sys.argv[1:]):
    p=stage3_point(i);t=time.process_time()
    try:
        rec=evaluate(p,lib,HALF,lambda:None);t1=time.process_time();n=sum(map(len,rec['paths'].values())) if rec['kind']=='4' else 0
        W=verify(p,rec,HALF,lambda:None,lib) if n<400 else None
        print(i,rec['kind'],'leaves',n,'make %.1f'%(t1-t),'verify %.1f'%(time.process_time()-t1) if W else '',flush=True)
    except Exception as x: print(i,'STOP',repr(x),'%.1f'%(time.process_time()-t),flush=True)
