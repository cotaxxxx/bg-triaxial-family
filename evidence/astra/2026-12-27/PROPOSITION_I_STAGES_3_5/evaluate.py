"""Wrap the unchanged audited point kernel. Persist and reread the small panels."""
from geometry import *
from primary import *
from points import kbar
from gate import write
from pathlib import Path
import json,time
import plane4

def point_polar(s,t,r,lam,beta,surface=False,delta=None,zero=False,id=None):
    if zero:
        cb,sb=beta.cos(),beta.sin()
        e,m,n=(cb,sb,A(0)),(A(0),A(0),A(1)),(-sb,cb,A(0))
        q3=A(0)
    else:
        e,m,n=orient(lam,beta);q3=r*lam.cos();need(q3>0,'q3')
    L,B,f=make_basis(aa(s),aa(t),e,m,n)
    if surface:r=A(1);delta=A(0)
    elif delta is None:delta=1-r
    if not surface:need(delta>0,'delta')
    return dict(id=id,shape=(s,t),r=r,delta=delta,q3=q3,L=L,basis=B,native=f,frame=(e,m,n),Kbar=aa(kbar(s*t)),Kbar_exact=kbar(s*t),surface=surface)
def point_cut(s,t,alpha,kappa,beta,surface=False,id=None):
    if alpha==A(0):return point_polar(s,t,kappa,PI/2,beta,surface,zero=True,id=id)
    q3=alpha.tanh();perp=kappa/alpha.cosh();r=A(1) if surface else (q3*q3+perp*perp).sqrt()
    delta=A(0) if surface else (1-kappa)*(1+kappa)/(alpha.cosh()**2*(1+r))
    return point_polar(s,t,r,(perp/q3).atan(),beta,surface,delta,id=id)
def evaluate(P,lib,tol,tick):
    tick();start=time.process_time()
    if P['q3']==A(0):
        W,paths,err=plane4.make(P,tol,tick)
        rec=dict(kind='4',W=pack(W+radius(A(1)/2**75)),paths=paths,err=pack(err))
    else:
        panels=make_panels(P);q=degree(P,panels)
        table,trigs,_,_,ph,_,_,_=prepare(P,panels,q)
        rnd,m=round_error(P,table);chi=qual(P,panels,q)
        bits,_=lib.point(table,trigs)
        E=from_native(P,bits)
        W=(E[2]+radius(rnd+chi+ph))/P['q3']
        # stage2 uses 1/128 tolerance even for looser eps, unchanged.
        rec=dict(kind='kernel',W=pack(W+radius(A(1)/2**75)),panels=enc_panels(panels),q=q,
                 raw=bits,round=pack(rnd),chi=pack(chi),phi=pack(ph),nodes=sum(x['n'] for x in table['rows']))
    need(unpack(rec['W']).rad()<=tol,'W halfwidth')
    rec['cpu_seconds']=time.process_time()-start
    return rec
def verify(P,rec,tol,tick,lib=None):
    tick();W=unpack(rec['W']);need(W.rad()<=tol,'saved halfwidth')
    if rec['kind']=='4':
        need(P['q3']==A(0),'expected formula4')
        ref,er=plane4.verify(P,rec['paths'],tol,tick);need(er<=unpack(rec['err']).upper(),'formula4 error')
        need(W.contains(ref),'formula4 replay')
    else:
        need(P['q3']>0,'kernel q3')
        panels=dec_panels(rec['panels']);need(set(panels)=={k for k,_,_ in ranges(P)},'kernel panel keys')
        q=degree(P,panels);need(q==rec['q'],'q')
        table,trigs,_,_,ph,_,_,_=prepare(P,panels,q);rnd,_=round_error(P,table);chi=qual(P,panels,q)
        for v,n in [(rnd,'round'),(ph,'phi'),(chi,'chi')]:need(v<=unpack(rec[n]).upper(),'recorded bound')
        if lib is not None:
            raw,_=lib.point(table,trigs);need(raw==rec['raw'],'native replay')
        R=from_native(P,rec['raw'])[2]+radius(rnd+chi+ph)
        need(W.contains(R/P['q3']),'W enclosure')
        need(rec['nodes']==sum(x['n'] for x in table['rows']),'node count')
    return W
