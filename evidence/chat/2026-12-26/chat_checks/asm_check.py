"""Audit of the Proposition A assembly (8fae336). Own code; the producer's check.py is read, never run."""
import sys,json,gzip,hashlib,subprocess,zipfile
from fractions import Fraction as F
from collections import Counter,defaultdict
import numpy as np
G='/home/claude/tri-ev';B='197bd7d34b270e788cf435500c47fe96e0112f7d'
git=lambda *a:subprocess.run(['git','-C',G,*a],capture_output=True)
S=json.load(open('/home/claude/asm/evidence/astra/2026-12-26/PROPOSITION_A_ASSEMBLY/SOURCES.json'))
raw={}
for rev,fs in S.items():
    n=2 if rev.startswith('8622') else 3;p=f"evidence/dig/2026-11-{24+n}/CANDIDATE_B_V{n}_PC_RESULT/RESULT/"
    for f,h in fs.items():
        a=git('show',B+':'+p+f);o=git('show',rev+':'+p+f);raw[n,f]=a.stdout
        print(n,f,'hash ok',hashlib.sha256(a.stdout).hexdigest()==h,'original commit',('same' if o.stdout==a.stdout else 'DIFF') if o.returncode==0 else 'commit not here')
J=lambda k:[json.loads(l) for l in raw[k].splitlines()]
d=lambda v:F(int(v['n']))*F(2)**int(v['e']);dm=lambda s:F(int(s.split('@')[0]))*F(2)**int(s.split('@')[1])
want=[]
for r in J((2,'charts.jsonl')):
    if r['status']=='CHART': want.append((r['id'],r['quantity'],tuple(map(d,r['box'])),'curve',r['cross'],r['direction']))
bp=[r for r in J((3,'work/local/proof/intersections.jsonl')) if r.get('name')=='bp'];print('bp',len(bp),bp[0]['status'],bp[0]['pair'])
for q in('D1','D2'): want.append((bp[0]['id']+'.'+q,q,tuple(map(d,bp[0]['common_chart']['box'])),'curve',1,bp[0]['common_chart']['direction']))
for q in('Z1','Z2','D1','D2'):
    for r in J((3,f'work/main/{q}/charts.jsonl')): want.append((r['id'],q,tuple(map(d,r['box'])),'extended',r['parent'])) if r['status']=='CHART' else None
for r in J((2,'boxes.jsonl')):
    if r['status'].startswith('SIGN'): want.append((r['id'],r['quantity'],tuple(map(d,r['box'])),'sign',{'SIGN_POS':1,'SIGN_NEG':-1}[r['status']]))
M=[json.loads(l) for l in gzip.open('/home/claude/mb/evidence/astra/2026-12-25/PROPOSITION_A_MAIN_RUN/outer/inputs/map.jsonl.gz','rt')]
M=[(r[0],r[1],tuple(map(dm,r[2])),*r[3:]) for r in M];print('rows',len(M),len(want),'identical in order',M==want)
T={m[0]:m for m in M};D=(F(5,16),F(1),F(1),F(6))
for q in('Z1','D1','Z2','D2'):
    print(q,'strips meeting y=5/16:',[(m[0],float(m[2][2]),float(m[2][3])) for m in M if m[1]==q and m[3]=='curve' and m[2][0]<=D[0]<=m[2][1] and m[2][2]<=6],'z=6:',[m[0] for m in M if m[1]==q and m[3]=='curve' and m[2][2]<=6<=m[2][3] and m[2][1]>=D[0]])
# strict signs, incl. faces and the outer parts of extensions
SG=defaultdict(list);GR=defaultdict(list)
for m in M:
    b=m[2]
    if m[3]=='sign': SG[m[1]].append((*b,m[4]));continue
    p=T[m[4]] if m[3]=='extended' else m;ax,dr=p[4],p[5];o=p[2]
    assert m[3]=='curve' or (b[2*ax]<=o[2*ax]<o[2*ax+1]<=b[2*ax+1] and b[2-2*ax:4-2*ax]==o[2-2*ax:4-2*ax])
    lo=list(b);hi=list(b);lo[2*ax+1]=o[2*ax];hi[2*ax]=o[2*ax+1];SG[m[1]]+=[(*lo,-dr),(*hi,dr)]
SGf={q:np.array([[float(x) for x in r] for r in v]) for q,v in SG.items()}
# the fields check.py relies on, and the end sign at every pole node (split nodes too)
O='/home/claude/mres/out/';H=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
jr=[json.loads(l) for l in open(O+'journal.jsonl')];sm=json.load(open(O+'summary.json'));st=Counter()
print('zip roots with start+journal',[n for n in zipfile.ZipFile('/mnt/user-data/uploads/PROP_A_MAIN_RUN_result.zip').namelist() if n.endswith('start.json')])
tot=Counter();bad=[]
for a,b in zip(jr[::2],jr[1::2]):
    u=b['unit'];c=len(u)==3;f=O+'ledgers/'+('c_' if c else '')+'_'.join(map(str,u))+('' if c else '_parent')+'.jsonl'
    if b.get('sha256')!=H(f): bad.append(('journal sha',u))
    L=open(f).read().splitlines();
    if json.loads(L[-1])!=b.get('end'): bad.append(('journal end',u))
    if c:
        n=[json.loads(l) for l in L if '"type":"box"' in l];tot['3']+=4*len(n);continue
    ss=[]
    for l in L[1:-1]:
        r=json.loads(l)
        if r['type']=='stage': ss.append(r)
        elif r['type'] not in('cut','gate','node'): bad.append(('type',r['type'],u))
        elif r['type']=='node':
            if (ss[-1]['after'] if ss else {})!=r['accepted']: bad.append(('accepted',u,r['path']))
            if r['status']=='COVERED': tot[{'H':'1','e2':'2','Hu':'3'}[r['rule']]]+=1
            if u[3]>=12 and ss:
                bx=[F(x) for x in r['box']];iv=[]
                for s in ss:
                    w=s['raw']
                    if s['method']=='direct' and 'T' not in w: bad.append(('no T',u,r['path']))
                    if 'T' in w: iv.append(w['T'])
                    if bx[5]==1: iv+=[w[k] for k in('H','H_direct','g','g_direct','g_transfer') if k in w]+[s['after'][k] for k in('H',) if k in s['after']]
                if iv:
                    lo=max(F(v[0]) for v in iv);hi=min(F(v[1]) for v in iv);st['nodes']+=1
                    if lo>hi: bad.append(('disjoint',u,r['path']))
                    sg=1 if lo>0 else -1 if hi<0 else 0
                    if not sg: st['undecided']+=1
                    else:
                        y0,y1,z0,z1=float(1/bx[1]),float(1/bx[0]),float(bx[2]),float(bx[3]);m=SGf['D%d'%u[0]];e=1e-12
                        k=m[(m[:,0]<=y1-e)&(m[:,1]>=y0+e)&(m[:,2]<=z1-e)&(m[:,3]>=z0+e)] ;k2=m[(m[:,0]<=y1+e)&(m[:,1]>=y0-e)&(m[:,2]<=z1+e)&(m[:,3]>=z0-e)]
                        st['decided']+=1;st['contacts']+=len(k2);st['with contact']+=len(k2)>0;st['conflict']+=int((k2[:,4]!=sg).sum())
            ss=[]
print('rule totals mine',dict(tot),'summary',sm.get('rule_totals'));print('pole nodes',dict(st));print('problems',len(bad),bad[:5])
