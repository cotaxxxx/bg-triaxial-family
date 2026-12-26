"""Frozen synthetic regression tests; no W3 values and no stage execution."""
import sys
sys.dont_write_bytecode=True
from geometry import *
import numpy as np
import maps,mesh,boxes,poly5 as P
from fractions import Fraction as F
from io import StringIO
import json
from rejection import run as stage2_rejections
def run():
    results=stage2_rejections()
    def reject(label,f):
        try:f()
        except (ValueError,ArithmeticError):results.append((label,'REJECT'));return
        raise RuntimeError('accepted '+label)
    def tick():pass
    g=boxes.parent_groups();need(sum(map(len,g.values()))==1770,'parents')
    for den in (128,32,16):
        gi,plan,tot,L=maps.fixed_plan(den)
        need(mesh.total_points(plan)==sum(tot.values()) and L<=400,'plan')
        for ax in ('A','K','G','L','T'):
            n=8
            for j,v in enumerate(maps.nodes(gi,den,ax,n)):
                x=maps.znodes(n)[j];w=maps.forward(gi,den,ax,x)
                need(v.overlaps(w),'common node map')
    # polynomial f(X,Y)=1+Y², exact node rounded integers and no actual W values.
    Z=np.empty((4,6),dtype=np.int64)
    for i in range(4):
        for j,x in enumerate(maps.znodes(6)):Z[i,j]=P.centre(1+x*x,A(1)/2**46)
    Y=P.transform(P.transform(Z,1,tick),0,tick)
    V=P.transform(P.transform(Z,1,tick,True),0,tick,True)
    need(np.all(np.abs(Y-V)<=6),'independent transforms')
    need(P.evaluate(Y,[A(1)/3,A(1)/7],3).contains(A(1)+A(1)/49),'synthetic evaluation')
    R,err=P.restriction(Y,[(A(-1)/2,A(1)/2)],3,tick)
    need((P.evaluate(R,[A(1)/3,A(1)/7],0)+radius(aa(err))).contains(1+A(1)/49),'synthetic restriction')
    C=np.array([[P.SCALE]],dtype=np.int64);p=P.Poly(C,0)
    key=('I',0,0,0,-1);B=[(F(0),F(1)),(F(-1),F(1))];rows=[]
    boxes.tree(key,B,[p],F(1,128),4,9,F(0),tick,rows.append)
    def replay(r):
        it=iter([json.dumps(v)+'\n' for v in r])
        return boxes.verify_tree(key,B,[p],F(1,128),4,9,F(0),tick,lambda:next(it,''))
    need(replay(rows)['status']=='PASS','tree replay')
    bad=[list(rows[0])];bad[0][1]='1';reject('wrong path',lambda:replay(bad))
    reject('short ledger',lambda:replay([]))
    bad=[list(rows[0])];bad[0][2]='-1';reject('nonpositive stored covered',lambda:replay(bad))
    reject('invalid interval',lambda:P.basis(4,F(-2),F(1)))
    results.append(('maps,ragged counts,synthetic polynomial,parents,tree','PASS'))
    return results
if __name__=='__main__':print(json.dumps(run(),indent=2))
