# old Python kernel + ONLY the clipped lower bound  vs  Astra's native kernel (unchanged)
import inspect,sys
from replay import *
import angular as a, other, kernel, poly
zero=A(0)
def patch(mod,name,n):
    src=inspect.getsource(getattr(mod,name))
    old="abs(x.real).lower()*abs(x.real).lower()"; assert src.count(old)==n
    src=src.replace(old,"abs(x.real).lower().max(A(0))*abs(x.real).lower().max(A(0))")
    exec(src,mod.__dict__)
patch(a,'good',1); patch(other,'calc',1)
nat=compare.native_lib(__import__('pathlib').Path('/home/claude/k1/run/libpfast.so'))
sel=json.load(open('/home/claude/k1/run/selection.json')); 
for g in sel['groups']:
    j=g['j'];same=0;ov=0;ks=[tuple(k) for k in g['keys'][5::25]]
    for k in ks:
        t=tabs[j];p=grid.node(t,k);c=2*k[4]+1==t["rows"][k[1]][3]
        nodes=a.nodes if j in(2,4) else [A.legendre_p_root(Q[j],i,weight=True) for i in range(Q[j])]
        I,n=compare.native(nat,j,c,p,nodes); L,l=compare.legacy(kernel,a,poly,k,p,c)
        same+=n['trace']==l['trace'] and n['panels']==l['panels']; ov+=max(I[0],L[0])<=min(I[1],L[1])
    print('ABGFf'[j],len(ks),'identical decisions',same,'overlap',ov,flush=True)
