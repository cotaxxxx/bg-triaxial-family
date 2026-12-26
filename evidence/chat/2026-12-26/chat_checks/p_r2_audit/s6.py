import sys,itertools,random
from sreplay import *
me=int(sys.argv[1]); mx={};n=0;tot=0;t0=time.process_time()
N1=[8000,10000,9000,2408,2408]
for j,t in enumerate(tabs):
    ks=[(j,i,k,h,l) for i,(_,ne,_,nz,_) in enumerate(t["rows"]) for k,h,l in itertools.product(range(t["nt"]),range(ne if j else ne//2),range(nz))]
    # all extreme-radius / extreme-angle nodes first, then random fill
    ext=[k for k in ks if k[2] in(0,t["nt"]-1) and k[1] in (0,len(t["rows"])-1)]
    random.seed(7);rest=random.sample(ks,min(len(ks),N1[j])); S=sorted(set(random.sample(ext,min(len(ext),N1[j]//2)))|set(rest))[me::2]
    for k in S:
        v,tr=one(k); n+=1; mx[j]=max(mx.get(j,(0,)),(v[0]+v[1],k))
    print('ABGFf'[j],len(S),'max panels',mx[j],flush=True)
print('all passed',n,time.process_time()-t0)
