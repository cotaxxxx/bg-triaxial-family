import sys,time;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s35b')
from stages34 import *;from native import Native
lib=Native('/tmp/b2/kernel.so')
for i in map(int,sys.argv[1:]):
    p=stage3_point(i);t=time.process_time()
    try:
        rec=evaluate(p,lib,HALF,lambda:None);u=time.process_time();rec=json.loads(json.dumps(rec));verify(p,rec,HALF,lambda:None,lib);print(i,p['shape'],'make %.0f verify %.0f s'%(u-t,time.process_time()-u),flush=True)
    except Exception as e:print(i,'STOP',repr(e),flush=True)
