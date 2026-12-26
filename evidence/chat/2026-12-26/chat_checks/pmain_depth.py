import sys,os
sys.path.insert(0,os.getcwd())
from tree import *
import sqlite3,collections
db=sqlite3.connect('/home/claude/m1/work/out1/run.db');g=lambda n:json.loads(db.execute('select data from artifact where id=?',(n,)).fetchone()[0])
P={j:Poly(j,g('C%d'%j),False) for j in range(5)};t0=time.process_time();ps={tuple(x[0]) for x in g('tree0') if x[4]=='UNRESOLVED'};cnt={};dep=collections.Counter()
for key,B in parents(False):
    if key not in ps: continue
    st=[(0,B)];n=0
    while st:
        d,b=st.pop();n+=1;l,h=bound(P,b,key[2],False,False)
        if l>F(1,128): dep[d]+=1
        elif d>=24: dep['open']+=1
        else: st+=[(d+1,c) for c in split(b,d)]
    cnt[key]=n
print('leaf depths in the 12 parents',sorted(dep.items(),key=str));print('boxes per parent',cnt,'max',max(cnt.values()),'cpu s',time.process_time()-t0)
# smallest depth limit for every other parent
c=collections.Counter(); 
for x in g('tree0'):
    if tuple(x[0]) not in ps and x[4]=='COVERED': c[len(x[1])]+=1
print('other parents, leaf depths',sorted(c.items()))
