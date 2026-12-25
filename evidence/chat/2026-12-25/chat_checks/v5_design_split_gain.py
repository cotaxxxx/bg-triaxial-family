"""From the v4 ledger: on centre boxes with E>0 known and H open, how often does the v5 two-piece condition fire, and would the average decide H if the radial term fell to 3/8 (E_r proportional to r)?"""
import sys,json,glob,os
from fractions import Fraction as F
from collections import Counter
f=lambda x:float(F(x));c=Counter()
for p in glob.glob(sys.argv[1]+'/*.jsonl'):
    n=os.path.basename(p)
    if int(n.split('_')[3])>3: continue
    cur=[]
    for l in open(p):
        x=json.loads(l)
        if x['type']!='node':
            if x['type']=='stage': cur.append(x)
            continue
        if x['status'] in('SPLIT','DEPTH_LIMIT') and x.get('accepted',{}).get('e2') and f(x['accepted']['e2'][0])>0:
            e=[s for s in cur if s['method']=='E']; c['boxes']+=1
            if e:
                r=e[0]['raw'];I=r['_integrals'];w=lambda k:f(r[k+'_term'][1])-f(r[k+'_term'][0]);R=w('e2_r');S=w('e2_s')+w('e2_t');Fw=f(I['center_e2']['widths']['angular'][1])
                fire=R>S and R>Fw;c['fires']+=fire; lo=f(r['e2_center'][0])-S/2; c['decides',fire]+=lo-.375*R/2>0; c['four pieces decide',fire]+=lo-.33*R/4/2*1.0>0
        cur=[]
print({str(k):v for k,v in c.items()})
