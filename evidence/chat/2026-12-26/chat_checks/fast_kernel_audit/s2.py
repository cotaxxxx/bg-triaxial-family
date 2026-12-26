from replay import *
sel=json.load(open('/home/claude/k1/run/selection.json')); out=[]
for g in sel['groups']:
    T=[0]*7; t0=time.process_time()
    for k in g['keys']:
        v,tr=one(tuple(k)); out.append((k,v))
        for i,x in enumerate([v[2],v[3],v[4],v[5],v[8],v[3]>0,v[5]>0]): T[i]+=x
    print('ABGFf'[g['j']],dict(zip(['accepted','bad','fixed','open','condition truly false at a point','pts bad','pts open'],T)),round(time.process_time()-t0,1),flush=True)
json.dump(out,open('sample_replay.json','w'))
