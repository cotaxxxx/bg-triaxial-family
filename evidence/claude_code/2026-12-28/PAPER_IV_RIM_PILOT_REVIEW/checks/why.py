# where the ball evaluation of Re g loses; minimal one-line variants inside the bundle's own rule (certification only)
import sys; sys.path.insert(0,'pilot_run'); sys.dont_write_bytecode=True
import primary, quadrature as Q, config, numeric
from flint import arb,acb,ctx; from collections import Counter
from concurrent.futures import ProcessPoolExecutor
src=open('pilot_run/primary.py').read(); old="g=sp/(A.sqrt()*B.sqrt())"; assert src.count(old)==1
VAR={"as frozen":old,"s/sqrtA/sqrtB (order of the comparator)":"g=sp/A.sqrt()/B.sqrt()","s*rsqrtA*rsqrtB":"g=sp*A.rsqrt()*B.rsqrt()","s*(rsqrtA*rsqrtB)":"g=sp*(A.rsqrt()*B.rsqrt())"}
P=[("dev","3/4",2,"1/3"),("dev","1/3",5,"1/5"),("dev","1/3",5,"99/100")]
def one(a):
    v,p=a; ctx.prec=128; ns={"__name__":"v"}; exec(compile(src.replace(old,VAR[v]),"v","exec"),ns); fn=ns["evaluate"]; pt=config.coordinates(p); todo=Q.roots(8); L=0
    while todo:
        i,r,d=todo.pop(); ok,_=Q.decide(fn,pt,"primary8",r)
        if ok is None: _,x,y=Q.split(r); todo+=[(i,x,d),(i,y,d)]
        else: L+=1
    return L
if __name__=="__main__":
    J=[(v,p) for v in VAR for p in P]
    with ProcessPoolExecutor(4) as x: R=list(x.map(one,J))
    for k,v in enumerate(VAR): print("%-42s"%v,R[3*k:3*k+3])
    ctx.prec=128; pt=config.coordinates(P[0]); c=Counter()
    todo=Q.roots(8)
    while todo:
        i,r,d=todo.pop(); ok,why=Q.decide(primary.evaluate,pt,"primary8",r)
        if ok is None:
            c[(d,"psi in [%s,%s)"%(int(r[0]*4),int(r[0]*4)+1)+"/4")]+=1; _,x,y=Q.split(r); todo+=[(i,x,d+1),(i,y,d+1)]
    print("splits by depth",sorted(Counter(k[0] for k in c.elements()).items()),"by psi quarter",sorted(Counter(k[1] for k in c.elements()).items()))
    # one typical initial cell, psi in [5/8,6/8]*pi/2, phi in [3/8,4/8]*pi: the ball g against sampled values
    from random import Random; R=Random(1); r=Q.roots(8)[5*8+3][1]
    for dd in (0,1):
        ps,ph=Q.angles(r,dd); s=ps.sin(); A,B,M,g,*_=primary.geometry(pt,ps,ph); print("cell",[str(v) for v in r],"dir",dd); print("  A",A.str(4)," B",B.str(4)," sin",s.str(4)); print("  sqrtA*sqrtB",(A.sqrt()*B.sqrt()).str(4),"  g ball",g.str(4))
        rnd=lambda v:acb(v.mid())+acb(arb(v.real.rad())*R.uniform(-1,1),arb(v.imag.rad())*R.uniform(-1,1)) if isinstance(v,acb) else v.mid()+arb(v.rad())*R.uniform(-1,1)
        gs=[complex(primary.geometry(pt,rnd(ps),rnd(ph))[3]) for _ in range(4000)]; print("  sampled Re g in [%.3f, %.3f], |Im g| <= %.3f"%(min(x.real for x in gs),max(x.real for x in gs),max(abs(x.imag) for x in gs)))
