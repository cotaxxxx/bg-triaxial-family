import json,sys
from fractions import Fraction as F
from collections import Counter,defaultdict
for n in('2_2_7_0_arc','2_1_7_0_retry','2_3_6_0_retry'):
    c=Counter();nodes=[];cost=0
    for l in open('/home/claude/v4res/out/result/'+n+'.jsonl'):
        r=json.loads(l)
        if r['type']=='node':
            b=[F(x) for x in r['box']];nodes.append((r['path'],r['status'],r.get('rule'),b));c[len(r['path']),r['status'],r.get('rule')]+=1
        if r['type']=='end': end=r
    print(n,end['opened'],end['seconds'],end['statuses']);print({k:v for k,v in sorted(c.items(),key=str)})
    V=sum((b[1]-b[0])*(b[3]-b[2])*(b[5]-b[4]) for p,s,q,b in nodes if s!='SPLIT')
    fr=defaultdict(float)
    for p,s,q,b in nodes:
        if s!='SPLIT': fr[s,q,'d<=11' if len(p)<=11 else 'deeper']+=float((b[1]-b[0])*(b[3]-b[2])*(b[5]-b[4])/V)
    print({k:round(v,4) for k,v in fr.items()})
