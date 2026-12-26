# timing only: stage 4 point cost, table by table, sampled; no W3 printed
import sys,time,random;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s35')
from stages34 import *;from native import Native;import maps,mesh
lib=Native('/tmp/b1/kernel.so');den=int(sys.argv[1]);t=time.process_time();gi,plan,tot,L=maps.fixed_plan(den);print('plan',time.process_time()-t,tot,{k:v for k,v in plan.items() if k!='rows'})
random.seed(1);tol=A(1)/(den*3200);S={}
for name in ['A','G','T','L00','L05','L16','U00','U05','U16']:
    rows=mesh.sampled_rows(plan,name);a=b=0;n=6;nodes=0
    for _ in range(n):
        i=random.randrange(len(rows));j=random.randrange(rows[i][0]);k=random.randrange(rows[i][1])
        p=mesh.point(*maps.FIXED,gi,den,plan,name,i,j,k);t=time.process_time();rec=evaluate(p,lib,tol,lambda:None);u=time.process_time();W=verify(p,rec,tol,lambda:None,lib);v=time.process_time()
        P.centre(W,tol);a+=u-t;b+=v-u;nodes+=rec.get('nodes',0)
    print(name,'make %.3f verify %.3f s/pt nodes %d'%(a/n,b/n,nodes/n),flush=True)
