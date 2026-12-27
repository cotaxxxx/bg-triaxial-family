"""Wrap the unchanged audited point kernel. Persist and reread the small panels."""
from geometry import *
from primary import *
from points import kbar
import hashlib,json,time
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
def ball_id(x):
    # arb == tests provable equality, not identity of two nonzero-width balls.
    return x.mid().man_exp(),x.rad().man_exp()

def group_inputs(P):
    return (P['shape'],P['surface'],P['Kbar_exact'],
            tuple(ball_id(x) for x in (P['r'],P['delta'],P['q3'],P['Kbar'],*P['L'])))

def kernel_data(P):
    panels=make_panels(P);q=degree(P,panels)
    table,trigs,_,_,ph,_,_,_=prepare(P,panels,q)
    rnd,_=round_error(P,table);chi=qual(P,panels,q)
    info=dict(panels=enc_panels(panels),q=q,round=pack(rnd),chi=pack(chi),phi=pack(ph),
              nodes=sum(x['n'] for x in table['rows']))
    return table,trigs,(rnd,chi,ph),info

def kernel_value(P,bits,errors):
    rnd,chi,ph=errors
    return (from_native(P,bits)[2]+radius(rnd+chi+ph))/P['q3']

class BetaGroup:
    """One contiguous (face,i,j) row. Never keep a cache across rows or passes."""
    def __init__(self,P):
        need(P['id'][3]==0 and P['q3']>0,'group start')
        self.key=P['id'][:3]
        self.inputs=group_inputs(P)
        table,self.trigs,self.errors,info=kernel_data(P)
        self.rows=table['rows']
        # Regenerate the large shared arrays from panels, bind their exact hex data.
        data=json.dumps([self.rows,self.trigs],sort_keys=True,separators=(',',':')).encode()
        self.record=dict(group=self.key,tables_sha256=hashlib.sha256(data).hexdigest(),**info)

    def table(self,P):
        need(P['id'][:3]==self.key and group_inputs(P)==self.inputs,'beta group mismatch')
        return dict(id=P['id'],q=self.record['q'],basis=hexrow(P['native']),rows=self.rows)

    def compare_unshared(self,P,table):
        fresh,trigs,errors,info=kernel_data(P)
        need(fresh==table and trigs==self.trigs,'unshared table mismatch')
        need(all(self.record[k]==v for k,v in info.items()) and
             tuple(map(ball_id,errors))==tuple(map(ball_id,self.errors)),'unshared certificate mismatch')

    def point(self,P,table,lib,tol):
        bits,_=lib.point(table,self.trigs)
        W=kernel_value(P,bits,self.errors)
        rec=dict(group=self.key,raw=bits,W=pack(W+radius(A(1)/2**75)))
        recorded=unpack(rec['W'])
        need(recorded.rad()<=tol and recorded.contains(W),'group W enclosure')
        return rec,recorded

def evaluate(P,lib,tol,tick):
    tick();start=time.process_time()
    if P['q3']==A(0):
        W,paths,err=plane4.make(P,tol,tick)
        rec=dict(kind='4',W=pack(W+radius(A(1)/2**75)),paths=paths,err=pack(err))
    else:
        table,trigs,errors,info=kernel_data(P)
        bits,_=lib.point(table,trigs)
        W=kernel_value(P,bits,errors)
        rec=dict(kind='kernel',W=pack(W+radius(A(1)/2**75)),raw=bits,**info)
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
