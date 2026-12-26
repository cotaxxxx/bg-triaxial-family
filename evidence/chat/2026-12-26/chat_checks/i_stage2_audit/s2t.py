import sys,time;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s2')
from primary import *;from cert import direct_edges,verify_edges;import reference;from native import Native
lib=Native('/tmp/b1/kernel.so')
for i in map(int,sys.argv[1:]):
    T=[time.process_time()];lap=lambda:(T.append(time.process_time()),round(T[-1]-T[-2],2))[1]
    try:
        P=point(i);pan=make_panels(P);q=degree(P,pan);tb=prepare(P,pan,q);a=lap()
        nodes=sum(r['n'] for r in tb[0]['rows']);bits,_=lib.point(tb[0],tb[1]);b=lap()
        rnd,m=round_error(P,tb[0]);same=same_nodes(P,tb[2],lambda:None);E=from_native(P,bits);d=max(float(abs(x-y).upper()/rnd) for x,y in zip(E,same));c=lap()
        print(i,'K',P['shape'],'surface',P['surface'],'panels',{k:len(v) for k,v in pan.items()},'q',q,'nodes',nodes,'| prep',a,'native',b,'same',c,'err/bound',round(d,4),flush=True)
        re=reference.make(P,lambda:None);e=lap();rad=rnd+qual(P,pan,q)+tb[4]
        ok=all((x+radius(rad)).overlaps(y) for x,y in zip(E,re[0]))
        print('   reference',e,'leaves',{k:len(v) for k,v in re[1].items()},'overlap',ok,'half/HALF',[round(float((radius(rad)/P['q3']).rad()/HALF),3),round(float(re[0][2].rad()/P['q3']/HALF),3)],flush=True)
        ed=direct_edges(P,pan);f=lap();print('   edges',f,'boxes',{k:(sum(map(len,v)),max(map(len,v))) for k,v in ed.items()},flush=True)
    except Exception as x: print(i,'STOP',repr(x),flush=True)
