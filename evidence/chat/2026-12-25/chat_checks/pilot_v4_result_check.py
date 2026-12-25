"""Audit replay of the pilot v4 ledgers. Own code, exact rationals; no bundle code imported or run.
usage: python3 -I v4_result_check.py RESULT_DIR REFERENCE_DIR REPRODUCTION_DIR PILOT_JSON"""
import sys,json,glob,os
from fractions import Fraction as F
from collections import Counter,defaultdict
R,REF,REP,PIL=sys.argv[1:5]; bad=Counter(); ex=defaultdict(list)
def chk(c,w,i):
    if not c:
        bad[w]+=1
        if len(ex[w])<3: ex[w].append(i)
I=lambda p:(F(p[0]),F(p[1])); add=lambda a,b:(a[0]+b[0],a[1]+b[1])
def mul(a,b): v=[x*y for x in a for y in b]; return min(v),max(v)
def cap(a,b): return max(a[0],b[0]),min(a[1],b[1])
inside=lambda o,i:o[0]<=i[0] and i[1]<=o[1]
st=lambda x:{k:st(v) for k,v in x.items() if not k.endswith('cpu_s')} if isinstance(x,dict) else [st(v) for v in x] if isinstance(x,list) else x
print('reproduction equal',sum(st(json.load(open(f)))==st(json.load(open(REF+'/'+os.path.basename(f).replace('.stdout','_q10.stdout')))) for f in glob.glob(REP+'/*.stdout.jsonl')),'of 8')
def par(r): return [1+F(11*r[1],20),1+F(11*(r[1]+1),20),1+F(5*r[2],8),1+F(5*(r[2]+1),8),F(r[3],16),F(r[3]+1,16)]
def decide(a):
    if 'H' in a and (a['H'][0]>0 or a['H'][1]<0): return 'H'
    for k in('e2','Hu'):
        if k in a and a[k][1]<0: return k
def parts(z,q,b): 
    if q==6 or b[5]==1: return ['direct']
    if z==0 and q==10: return ['E','C1'] if b[4]>0 else ['E']
    return ['C1']
def limit(q,b): return 1 if b[5]==1 else {6:1,10:2,14:3,16:4}[q]
jobs=json.load(open(PIL)); tot=Counter(); info={}
for J in jobs:
    fn=f"{R}/{J['id']}.jsonl"; root=J['root']; P=par(root); z=0 if root[3]<4 else 1 if root[3]<12 else 2
    L=[json.loads(l) for l in open(fn)]; chk([F(x) for x in L[0]['box']]==P,'parent box',J['id'])
    stack=[('',P)]; w0=[P[1]-P[0],P[3]-P[2],P[5]-P[4]]; vol=F(0); acc={}; qs=[6,10,14,16]; qi=0; pi=0; prior={}; state='run'; stop=False; pend=None
    S=dict(nodes=0,cuts=[],leaf=Counter(),open=0,openvol=F(0),depth=[],cost=defaultdict(float),dl=[],split=[])
    for x in L[1:-1]:
        path,b=stack[-1]; key=(J['id'],path); chk(x['path']==path,'dfs order',key)
        if x['type'] in('stage','cut','failure'):
            q=qs[qi]; ps=parts(z,q,b); chk(state=='run' and x['n']==q and x['method']==ps[pi] and x['limit']==limit(q,b),'schedule',key)
            if pi==0: prior=dict(acc)
            S['cost'][x['method']+str(q)]+=0
            if x['type']=='cut':
                chk(min(x['remaining'])>0 and (x['stage_cpu']>=x['limit'] or x['stage_remaining']<x['parent_remaining'][0]),'cut reason',key); S['cuts'].append((q,x['method'],round(x['stage_cpu'],2))); state='split'; tot['cut']+=1; continue
            if x['type']=='failure': chk(x['status']=='BUDGET','failure kind',key); state='fail'; continue
            chk(x['stage_cpu']<x['limit'],'over limit accepted',key)
            r={k:I(v) for k,v in x['raw'].items() if k!='_integrals'}; m=x['method']; S['cost'][m+str(q)]+=x['seconds'][0]; tot['stage']+=1
            new=dict(acc)
            for k in('H','e2','Hu'):
                if k in r: new[k]=cap(new[k],r[k]) if k in new else r[k]
            lo,hi=b[4],b[5]
            if m=='E':
                dom=[b[0],b[1],b[2],b[3],F(0),b[5]]; s=r['e2_center']
                for j,k in enumerate(('e2_s','e2_t','e2_r')):
                    h=(dom[2*j+1]-dom[2*j])/2; s=add(s,mul((-h,h),r[k])); chk(inside(I(x['raw']['_integrals']['expanded']['physical_box'][j]),(dom[2*j],dom[2*j+1])),'E domain',key)
                chk(inside(I(x['raw']['_integrals']['center_e2']['radius']),(hi/2,hi/2)),'E centre radius',key); chk(inside(r['E_star'],s),'E sum',key)
                for k in('H','e2'): new[k]=cap(new[k],r['E_star']) if k in new else r['E_star']
            if m=='C1':
                for t in('H','e2'):
                    s=r[t+'_center']
                    for j,k in enumerate('str'): h=(b[2*j+1]-b[2*j])/2; s=add(s,mul((-h,h),r[f'{t}_{k}']))
                    chk(inside(r[t+'_C1'],s) and inside(r[t+'_C1'],r[t]),'C1 sum',key)
            if m=='direct' and z==0:
                u=(lo*lo,hi*hi); A=r['A'];i4=r['I4']; e=add(A,mul((0,hi*hi),(i4[0]/2,i4[1]/2))); chk(inside(r['E_ext_formula'],e),'E ext formula',key); chk(inside(r['H_center'],add(A,mul(u,(i4[0]/6,i4[1]/6)))),'H centre formula',key)
                chk(inside(I(x['raw']['_integrals']['zero_e2' if hi==0 else 'center_e2']['radius']),(F(0),hi)),'centre extension',key)
            if hi==1 and 'e2' in r:
                d=mul((F(0),1-lo),new['e2']); new['H']=cap(new['H'],mul((r['T'][0]-d[1],r['T'][1]-d[0]),(F(1),1/lo)))
            if lo>0 and 'e2' in new and (m=='E' or hi==1):
                v=mul((new['e2'][0]-new['H'][1],new['e2'][1]-new['H'][0]),(1/(2*hi*hi),1/(2*lo*lo))); new['Hu']=cap(new['Hu'],v) if 'Hu' in new else v
            chk(all(v[0]<=v[1] for v in new.values()),'empty',key); chk({k:I(v) for k,v in x['after'].items()}==new,'intersection',key)
            acc=new; pi+=1
            if decide(acc): state='leaf'
            elif pi==len(ps): state='gate'
            last=x; continue
        if x['type']=='gate':
            q=qs[qi]; go=False
            for k in acc:
                l,h=acc[k]; w=h-l; d=min(-l,h) if k=='H' else h; near=w>0 and 4*d<=w; gain=k in prior and 4*w<=3*(prior[k][1]-prior[k][0]); go|=near and (q==6 or gain)
            if b[5]==1:
                if q==6: g=last['raw']['_integrals']; go=go and all(2*g[k]['fallback_panels']<g[k]['panels'] for k in('box_g','box_e2'))
                else: go=False
            elif q==6: go=True
            elif b[4]==0 or q==16: go=False
            chk(state=='gate' and go==x['advance'],'gate',key); tot['gate']+=1
            if go: qi+=1; pi=0; state='run'
            else: state='split'
            continue
        chk(x['type']=='node' and [F(v) for v in x['box']]==list(b) and x['depth']==len(path),'node',key); stack.pop(); S['nodes']+=1
        v=F(1)
        for a in range(3): v*=(b[2*a+1]-b[2*a])/w0[a]
        s=x['status']
        if s=='COVERED': k=decide(acc); chk(state=='leaf' and x['rule']==k,'leaf',key); vol+=v; S['leaf'][k]+=1; S['depth'].append(len(path))
        elif s=='INHERITED': chk(False,'inherited present',key)
        elif s=='SPLIT':
            chk(state=='split' and len(path)<24,'split',key); a=max(range(3),key=lambda a:((b[2*a+1]-b[2*a])/w0[a],-a)); m=(b[2*a]+b[2*a+1])/2; chk(x['direction']==a and F(x['mid'])==m,'split place',key)
            l=list(b);h=list(b);l[2*a+1]=m;h[2*a]=m; stack+=[(path+'1',h),(path+'0',l)]
        else:
            S['open']+=1; S['openvol']+=v
            if s=='DEPTH_LIMIT': chk(state=='split' and len(path)==24,'depth',key); S['dl'].append((path,b,dict(acc)))
        acc={};qi=pi=0;state='run'
    chk(not stack,'stack left',J['id']); chk(vol+S['openvol']==1,'volume',J['id']); done=set(L[-1]['statuses'])<={'COVERED'}; chk(done==(vol==1),'complete flag',J['id'])
    S.update(done=done,vol=float(vol),cpu=L[-1]['seconds'][0],kind=J['kind'],zone=z,maxd=max(x['depth'] for x in L if x['type']=='node'))
    info[J['id']]=S; tot['node']+=S['nodes']; tot['leaf']+=sum(S['leaf'].values())
print('replayed',dict(tot),'violations',dict(bad),dict(ex))
for kind in('retry','parent','arc'):
    X=[(k,s) for k,s in info.items() if s['kind']==kind]; print(kind,len(X),'done',sum(s['done'] for _,s in X),'by zone',{z:(sum(s['done'] for _,s in X if s['zone']==z),sum(s['zone']==z for _,s in X)) for z in(0,1,2)})
for k,s in info.items():
    if not s['done']: print(k,'covered %.3f'%s['vol'],'nodes',s['nodes'],'open',s['open'],'maxdepth',s['maxd'],'DL',len(s['dl']),'cuts',Counter(c[:2] for c in s['cuts']),dict(s['leaf']),{a:round(c,1) for a,c in s['cost'].items() if c>1})
# cost extrapolation
g=defaultdict(list)
for J in jobs:
    if J['kind']=='parent': r=J['root'];z=info[J['id']]['zone'];g[r[0],r[1],z].append((info[J['id']]['cpu'],info[J['id']]['done']))
T=sum((64 if k[2]==1 else 32)*sum(c for c,_ in v)/2 for k,v in g.items());U=sum((64 if k[2]==1 else 32)*sum((c if d else 300) for c,d in v)/2 for k,v in g.items())
print('strata',len(g),'lower bound h',round(T/3600,2),'if unfinished cost 300 s',round(U/3600,2),'weighted unfinished share',round(sum((64 if k[2]==1 else 32)*sum(not d for _,d in v)/2 for k,v in g.items())/1024,3))
