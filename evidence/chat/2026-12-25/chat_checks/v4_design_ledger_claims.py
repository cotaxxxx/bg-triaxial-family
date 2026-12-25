import json,glob,os,sys
from fractions import Fraction as F
from statistics import median
from collections import Counter,defaultdict
R=sys.argv[1]
st=[];nodes={};par={}
for f in sorted(glob.glob(R+'/*.jsonl')):
    p=os.path.basename(f)[:-6].replace('_parent','')
    for l in open(f):
        r=json.loads(l)
        if r['type']=='begin': par[p]=r
        if r['type']=='stage': st.append((p,r))
        if r['type']=='node': nodes[p,r['path']]=r
by=defaultdict(dict)
for p,r in st: by[p,r['path']][r['n']]=r
sec=lambda r:r['seconds'][0]
print('files',len(par),'stages',len(st),'nodes',len(nodes),Counter(n['status'] for n in nodes.values()))
for n in(6,10,14,16):
    x=[sec(r) for p,r in st if r['n']==n]; print('q',n,len(x),'median %.3f max %.2f'%(median(x),max(x)))
sp=[r for p,r in st if r['n']>=14 and nodes[p,r['path']]['status']=='SPLIT']
print('SPLIT q14/16',len(sp),round(sum(map(sec,sp)),2))
for p in '1_0_0_0 1_1_0_4 1_2_0_2 1_2_0_15 1_0_1_15 2_1_2_15 2_2_4_15'.split():
    d=by.get((p,''),{}); print(p,{n:round(sec(r),3) for n,r in d.items()},{n:{k:(v.get('fallback_panels'),v.get('panels')) for k,v in r['raw']['_integrals'].items() if isinstance(v,dict)} for n,r in d.items() if n<=10 and p.endswith('15')})
U='1_0_4_0 2_0_4_0 2_1_7_0 2_3_6_0'.split()
a=[r for p,r in st if p in U and r['n']==6 and 'e2' in r['raw']]; print('U q6 with E',len(a),round(sum(map(sec,a)),2))
z=[k for k in by if k[0] in U and F(nodes[k]['box'][4])==0]; print('U origin nodes',len(z),round(sum(sec(r) for k in z for r in by[k].values()),2))
q=[k for k in by if k[0] in U and F(nodes[k]['box'][4])>0 and any('e2' in r['raw'] and F(r['raw']['e2'][0])>0 for r in by[k].values())]
print('U positive-radius E>0',len(q),round(sum(sec(r) for k in q for r in by[k].values()),2), 'after-based',len([k for k in by if k[0] in U and F(nodes[k]['box'][4])>0 and any('e2' in r['after'] and F(r['after']['e2'][0])>0 for r in by[k].values())]))
def near(x,key):
    l,h=map(F,x); w=h-l; d=min(-l,h) if key=='H' else h
    return w>0 and 4*d<=w
def shr(a,b): return 4*(F(b[1])-F(b[0]))<=3*(F(a[1])-F(a[0]))
def gate(prev,now): return any(k in prev and k in now and near(now[k],k) and shr(prev[k],now[k]) for k in('H','e2','Hu'))
# q10 gate on nodes whose q10 was C1 and which went to q14
c=Counter();t=Counter();cov=[]
for k,d in by.items():
    if 14 in d and d[10]['method']=='C1' and not gate(d[6]['after'],d[10]['after']):
        s=nodes[k]['status'];c[s]+=1;t[s]+=sum(sec(d[n]) for n in(14,16) if n in d)
print('blocked at q10 gate',dict(c),{k:round(v,2) for k,v in t.items()})
tot=Counter(nodes[k]['status'] for k,d in by.items() if 14 in d and d[10]['method']=='C1');print(' of all C1 to q14',dict(tot))
CAP={6:1,10:2,14:3,16:4}
print('--- caps: stages over cap; leaves decided at that stage')
for zone in('centre','middle','pole','polecontact'):
    for n in CAP:
        x=[]
        for (p,path),d in by.items():
            if n not in d: continue
            k=int(p.split('_')[3]);b=nodes[p,path]['box']
            zn='centre' if k<4 else 'middle' if k<12 else 'polecontact' if F(b[5])==1 else 'pole'
            if zn!=zone: continue
            nd=nodes[p,path];dec=nd['status']=='COVERED' and max(d)==n
            x.append((sec(d[n]),dec))
        cap=1 if zone=='polecontact' else CAP[n]
        print(zone,'q',n,'stages',len(x),'over',sum(s>cap for s,_ in x),'decided',sum(e for _,e in x),'decided&over',sum(e and s>cap for s,e in x))
# contact boxes: q6->q10 gate
c=Counter()
for (p,path),d in by.items():
    if F(nodes[p,path]['box'][5])!=1 or 10 not in d: continue
    I=d[6]['raw']['_integrals']; fr=max(v['fallback_panels']/v['panels'] for kk,v in I.items() if kk.startswith('box'))
    g=fr<.5 and any(near(d[6]['after'][k],k) for k in('H','e2','Hu') if k in d[6]['after'])
    nd=nodes[p,path]; c[(nd['status'],max(d) if nd['status']=='COVERED' else '-', 'go' if g else 'stop')]+=1
print('contact boxes past q6:',dict(c))
tot=sum(r['seconds'][0] for p,r in st);print('stage total',round(tot,1))
