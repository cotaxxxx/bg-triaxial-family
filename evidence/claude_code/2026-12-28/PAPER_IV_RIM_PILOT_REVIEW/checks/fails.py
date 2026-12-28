import sys; sys.path.insert(0,'pilot_run'); sys.dont_write_bytecode=True
import primary, reference, quadrature as Q, config
from flint import ctx; from collections import Counter
ctx.prec=128
for p in (("dev","3/4",2,"1/3"),("dev","1/3",5,"1/5")):
    for fn,rt,n in ((primary.evaluate,"primary8",8),(reference.evaluate,"referenceA",9)):
        pt=config.coordinates(p); todo=Q.roots(n); c=Counter()
        while todo:
            i,r,d=todo.pop(); ok,_=Q.decide(fn,pt,rt,r)
            if ok: continue
            for dd in (0,1):
                try:
                    if rt=="primary8": A,B,_,g,*_=primary.geometry(pt,*Q.angles(r,dd)); g=g.real; c["not finite" if not g.is_finite() else "finite, lower end <= -1/2" if not g>-0.5 else "passes"]+=1
                except ArithmeticError: c["A or B"]+=1
            _,x,y=Q.split(r); todo+=[(i,x,d),(i,y,d)]
        print(p,rt,dict(c))
