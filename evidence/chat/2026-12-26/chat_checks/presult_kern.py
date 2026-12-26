import sys,os,random,subprocess,struct
sys.path.insert(0,os.getcwd())
from poly import *
from kernel import calc
import sqlite3
db=sqlite3.connect('file:/home/claude/m3/res/out/run.db?mode=ro',uri=True);ds=tables(False);random.seed(20261226)
L={tuple(json.loads(k)):json.loads(v) for k,v in db.execute('select id,data from ledger')}
same=0;n=0;ov=0
for d in ds:
    ks=[k for k in L if k[0]==d['j']]
    for k in random.sample(sorted(ks),1):
        nz=d['rows'][k[1]][3];r=calc(k[0],*node(d,k),0,False,2*k[4]+1==nz);n+=1;same+=[r['lo'],r['hi']]==L[k]['raw'] and r['panels']==L[k]['panels'];ov+=r['lo']<=L[k]['raw'][1] and L[k]['raw'][0]<=r['hi']
print('true kernel rerun',n,'identical to the last bit',same,'overlap',ov)
W='/home/claude/m1/work/';O='/home/claude/m3/w/';rows=[];lab=[]
for f in(True,False):
    for m,(js,s,t,r,i,w) in enumerate(probes(f,False)):
        ww=float(w) or 1e-3;b=math.atan(ww);b=b if i==1 else math.pi/2-b;q=L[(-1,int(f),m)];rows.append((3 if r==1 else 2 if r>=F(3,4) else 0,float(s),float(t),float(r),b));lab.append((js,float(s),float(t),float(r),i,float(w),q['lo']/D,q['hi']/D,not f and m>=8))
open(O+'p.bin','wb').write(b''.join(struct.pack('5d',*r) for r in rows));subprocess.run([W+'c',O+'p.bin',O+'pv.bin','0','1']);v=[x[1] for x in struct.iter_unpack('2d',open(O+'pv.bin','rb').read())]
for l,x in zip(lab,v): print('registered' if l[8] else 'dev       ',l[0],[round(q,5) for q in l[1:6]],'ledger %.9f +- %.0e'%((l[6]+l[7])/2,(l[7]-l[6])/2),'own %.9f'%x,'(own at w=0.001)' if l[5]==0 else '')
