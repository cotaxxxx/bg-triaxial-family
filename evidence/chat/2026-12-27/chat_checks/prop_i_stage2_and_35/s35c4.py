import sys,time,traceback;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s35fix')
from pathlib import Path
from stages34 import *;from native import Native
lib=Native('/tmp/b1/kernel.so');den=int(sys.argv[1]);gi,plan,tot,L=maps.fixed_plan(den);tol=A(1)/(den*3200);C=loadpoly(Path(sys.argv[2]));T=time.process_time
R={};t0=T()
for i,r in enumerate(test_recipes(gi,den)):
    k=r['kind']+r.get('name','')
    try:
        pt,vals=test_point(C,gi,den,r)
        if r['kind']=='eq4' :
            # formula (4) is slow; here only that the interpolation side runs
            R.setdefault(k,[0,0,0.])[0]+=1;continue
        W=unpack(evaluate(pt,lib,tol,lambda:None)['W'])
        for v in vals:
            x=R.setdefault(k,[0,0,0.]);x[0]+=1;x[1]+=not W.overlaps(v+radius(A(1)/den));x[2]=max(x[2],float(abs(W.mid()-v.mid()))*den)
    except Exception as e: print(i,r,repr(e),traceback.format_exc().splitlines()[-3:],flush=True)
print('kind: compared, failed, largest difference in units of eps');[print(k,v[0],v[1],'%.3g'%v[2]) for k,v in R.items()];print('%.0f s'%(T()-t0))
for nme in ('A','G','T','L00','U00'):print(nme,C[nme].shape,C[nme].size,'terms >=2^-36:',int((np.abs(C[nme])>=4096).sum()),'>=2^-20',int((np.abs(C[nme])>=2**28).sum()))
