import sys,time,json;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s35')
from points import point as spt
from primary import *
a=b=0
for i in range(40):
    r=json.load(open('/home/claude/r_s2/z/out/p%02d/record.json'%i));p=spt(i);t=time.process_time();pn=make_panels(p);q=degree(p,pn);prepare(p,pn,q);a+=time.process_time()-t;b+=r['prep_cpu']
print('prep here %.3f there %.3f s, ratio %.2f'%(a,b,a/b))
