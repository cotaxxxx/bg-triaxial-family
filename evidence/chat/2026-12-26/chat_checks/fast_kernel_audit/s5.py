from replay import *
n=s=0
for l in open('/home/claude/k1/out/comparisons.jsonl'):
    d=json.loads(l); v,tr=one(d['id']); n+=1
    pan=v[:2] if d['id'][0] in(2,4) else v[0]
    s+=(pan==d['python']['panels']==d['saved']['panels']) and tr==d['python']['trace']
print(n,s)
