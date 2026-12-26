import sys,time;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s2')
from primary import *;import reference;from native import Native
reference.integrate_leaf=lambda *a:[A(0)]*3     # partition and error bound only
lib=Native('/tmp/b1/kernel.so')
for i in range(int(sys.argv[1]),40,2):
    t=time.process_time()
    try:
        P=point(i);pan=make_panels(P);q=degree(P,pan);tb=prepare(P,pan,q);bits,_=lib.point(tb[0],tb[1]);rnd,m=round_error(P,tb[0])
        same=same_nodes(P,tb[2],lambda:None);d=max(float(abs(x-y).upper()/rnd) for x,y in zip(from_native(P,bits),same));t1=time.process_time()
        re=reference.make(P,lambda:None);rad=radius(rnd+qual(P,pan,q)+tb[4])/P['q3']
        print(i,'q',q,'panels',sum(map(len,pan.values())),'nodes',sum(r['n'] for r in tb[0]['rows']),'depth',m,'err/bound %.1e'%d,'half/HALF %.2f'%float(rad.rad()/HALF),'ref leaves',sum(map(len,re[1].values())),'ref err/HALF %.3f'%float(re[2]/P['q3']/HALF),'cpu',round(t1-t,1),round(time.process_time()-t1,1),flush=True)
    except Exception as x: print(i,'STOP',repr(x),flush=True)
