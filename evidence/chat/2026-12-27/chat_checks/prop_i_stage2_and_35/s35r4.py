# rehearsal of stage 4 with the preparation shared over beta (it depends on r,delta,K,q3 only). Prints pass/fail and costs, no W3.
import sys,time;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s35')
from pathlib import Path
import stages34 as S,evaluate as E,mesh,maps,poly5 as P
from stages34 import *;from native import Native;from primary import *
from geometry import *
lib=Native('/tmp/b1/kernel.so');den=int(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir();gi,plan,tot,L=maps.fixed_plan(den);tol=A(1)/(den*3200);no=lambda:None;T=time.process_time
memo={};chk=[0,0]
def shared(p,ID):
    if ID[:3] not in memo:
        memo.clear();pn=make_panels(p);q=degree(p,pn);tb,tr,_,_,ph,_,_,_=prepare(p,pn,q);rnd,_=round_error(p,tb);memo[ID[:3]]=(tb,tr,rnd+qual(p,pn,q)+ph)
    tb,tr,e=memo[ID[:3]];tb=dict(tb,basis=hexrow(p['native']),id=ID)
    if chk[0]%997==0: # the shared table must equal the table made from scratch
        pn=make_panels(p);q=degree(p,pn);t2,r2,_,_,ph,_,_,_=prepare(p,pn,q);need(t2['rows']==tb['rows'] and t2['basis']==tb['basis'] and r2==tr,'shared');chk[1]+=1
    chk[0]+=1;bits,_=lib.point(tb,tr);W=from_native(p,bits)[2]/p['q3']+radius(e/p['q3']);need(W.rad()<=tol,'halfwidth');return W
C={};t=T();ts=0
for name in mesh.face_names():
    def src(i,j,k):
        return P.centre(shared(mesh.point(*maps.FIXED,gi,den,plan,name,i,j,k),(name,i,j,k)),tol)
    C[name]=mesh.position_coeff(plan,name,src,no);np.save(out/(name+'.npy'),C[name])
print('points',chk[0],'shared table checks',chk[1],'cpu %.0f s = %.2f ms per point'%(T()-t,(T()-t)/chk[0]*1e3),flush=True)
bad=0;mx=0.;n=0
for r in test_recipes(gi,den):
    if r['kind']=='eq4':continue
    pt,vals=test_point(C,gi,den,r);W=unpack(evaluate(pt,lib,tol,no)['W'])
    for v in vals:
        n+=1;d=float(abs(W.mid()-v.mid()))*den;mx=max(mx,d);bad+=not W.overlaps(v+radius(A(1)/den))
print('comparisons',n,'failed',bad,'largest difference %.3g of eps'%mx)
for nme in ('A','G','T','L00','U00'):print(nme,C[nme].shape,'terms >=2^-36:',int((np.abs(C[nme])>=4096).sum()))
