# size of the bundle's work at off-node points close to the extreme shapes: certification only (no K).  Also the one-word variant (rsqrt) and tight.py
import sys; sys.path.insert(0,'pilot_run'); sys.dont_write_bytecode=True
import primary, reference, quadrature as Q, config, tight; from flint import ctx; from concurrent.futures import ProcessPoolExecutor
src=open('pilot_run/primary.py').read().replace("g=sp/(A.sqrt()*B.sqrt())","g=sp*A.rsqrt()*B.rsqrt()"); ns={"__name__":"v"}; exec(compile(src,"v","exec"),ns)
rsrc=open('pilot_run/reference.py').read(); o="g=sn/A.sqrt()/B.sqrt()"; assert o in rsrc; nr={"__name__":"w"}; exec(compile(rsrc.replace(o,"g=sn*A.rsqrt()*B.rsqrt()"),"w","exec"),nr)
def n(fn,rt,p):
    pt=config.coordinates(p); todo=Q.roots(8 if rt[0]=="p" else 9); L=ev=0
    while todo:
        i,r,d=todo.pop(); ok,_=Q.decide(fn,pt,rt,r)
        if ok is None: _,x,y=Q.split(r); todo+=[(i,x,d),(i,y,d)]
        else: L+=1; ev+=ok[0]**2
    return L,ev
def job(a):
    c,y,z=a; p=("dev",y,z,c); ctx.prec=128; r=[n(primary.evaluate,"primary8",p),n(reference.evaluate,"referenceA",p),n(ns["evaluate"],"primary8",p),n(nr["evaluate"],"referenceA",p)]; ctx.prec=64; return a,r,tight.count((c,y,z))[:2]
if __name__=="__main__":
    J=[(c,y,z) for y,z in (("314/1000","59/10"),("314/1000","101/100"),("56/100","59/10"),("56/100","101/100"),("995/1000","59/10"),("995/1000","101/100")) for c in ("998/1000","6/100","-6/100","-998/1000")]
    tot=[0]*5
    with ProcessPoolExecutor(4) as x:
        for a,r,t in x.map(job,J):
            print(*a,"frozen",r[0],r[1],"-> s","%.0f"%((r[0][1]+r[1][1])*5e-5),"| rsqrt",r[2],r[3],"| tight",t); 
            for k,v in enumerate((r[0][1],r[1][1],r[2][1],r[3][1],t[1])): tot[k]+=v
    print("mean evals: frozen %d + %d, rsqrt %d + %d, tight %d"%tuple(v//len(J) for v in tot))
