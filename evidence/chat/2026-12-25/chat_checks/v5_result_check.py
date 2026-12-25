"""Audit replay of the pilot v5 ledgers. Own code, exact rationals; no bundle code imported or run.
usage: python3 -I v5_result_check.py RESULT_DIR PILOT_JSON REFERENCE_DIR REPRODUCTION_DIR"""
import sys,json,glob,os,pickle
from fractions import Fraction as F
from collections import Counter,defaultdict
RD,PIL,REF,REP=sys.argv[1:5];bad=Counter();ex=defaultdict(list)
def chk(c,w,i):
    if not c:
        bad[w]+=1
        if len(ex[w])<3: ex[w].append(i)
I=lambda p:(F(p[0]),F(p[1]));add=lambda *a:(sum(x[0] for x in a),sum(x[1] for x in a))
def mul(a,b): v=[x*y for x in a for y in b];return min(v),max(v)
sc=lambda a,k:mul(a,(k,k));cap=lambda a,b:(max(a[0],b[0]),min(a[1],b[1]));sub=lambda a,b:(a[0]-b[1],a[1]-b[0])
inside=lambda o,i:o[0]<=i[0] and i[1]<=o[1]
st=lambda x:{k:st(v) for k,v in x.items() if not k.endswith('cpu_s')} if isinstance(x,dict) else [st(v) for v in x] if isinstance(x,list) else x
print('reproduction equal',sum(st(json.load(open(f)))==st(json.load(open(REF+'/'+os.path.basename(f).replace('.stdout','_q10.stdout')))) for f in glob.glob(REP+'/*.stdout.jsonl')),'of 8')
R=F(1,16)
def T(a):
    P=lambda v:R*R*v**3/3-R*a*v*v+a*a*v-R*R*v**5/5+R*a*v**4/2-a*a*v**3/3
    return (P(F(1))-P(a/R))/8
W={n:[T(R*i/n)-T(R*(i+1)/n) for i in range(n)] for n in(1,8)}
def lead(d,n,P):
    hs,ht=(P[1]-P[0])/2,(P[3]-P[2])/2;w=I(d['W'])[1]/2
    c=add(I(d['S0']),mul((-hs,hs),I(d['Ds'])),mul((-ht,ht),I(d['Dt'])),(-w,w))
    return cap(add(sc(c,F(1,6)),mul((F(0),R/16),I(d['R5'])),*[mul((F(0),h),I(x)) for h,x in zip(W[n],d['R6'])]),sc(I(d['old']),F(1,6)))
def par(r): return [1+F(11*r[1],20),1+F(11*(r[1]+1),20),1+F(5*r[2],8),1+F(5*(r[2]+1),8),F(r[3],16),F(r[3]+1,16)]
def decide(a):
    if 'H' in a and (a['H'][0]>0 or a['H'][1]<0): return 'H'
    for k in('e2','Hu'):
        if k in a and a[k][1]<0: return k
CAP={6:1,10:2,14:3,16:4};jobs=json.load(open(PIL));tot=Counter();info={}
curve=lambda r:tuple(r) in CUR
def sameP(a,P): return [F(x) for x in a]==list(P)
for J in jobs:
    fn=f"{RD}/{J['id']}.jsonl";root=J['root'];P=par(root);L=[json.loads(l) for l in open(fn)]
    chk([F(x) for x in L[0]['box']]==P,'parent box',J['id'])
    w0=[P[1]-P[0],P[3]-P[2],P[5]-P[4]];stack=[('',P)];vol=F(0);ov=F(0);cache={};hard=root[0]==2 and root[1]>=1 and root[2]==7
    isc=any(x.get('task',{}).get('method')=='lead' for x in L)
    S=dict(nodes=0,leaf=Counter(),leafm=Counter(),cuts=Counter(),open=Counter(),lead=Counter(),cost=Counter(),leadt=defaultdict(list),dl=[],leaves=[])
    acc={};g={};lastq=None;ended=None;lastm=None
    def put(a,k,v): a[k]=cap(a[k],v) if k in a else v
    for x in L[1:-1]:
        path,b=stack[-1];key=(J['id'],path);chk(x.get('path')==path,'dfs',key);ty=x['type']
        if ty=='node':
            chk([F(v) for v in x['box']]==list(b) and x['depth']==len(path),'node box',key);stack.pop();S['nodes']+=1
            v=F(1)
            for a in range(3): v*=(b[2*a+1]-b[2*a])/w0[a]
            s=x['status'];k=decide(acc)
            if 'accepted' in x: chk({q:I(v2) for q,v2 in x['accepted'].items()}==acc,'accepted',key)
            if s=='COVERED':
                chk(k is not None and x['rule']==k,'leaf',key);vol+=v;S['leaf'][k]+=1;S['leafm'][lastm]+=1;S['leaves'].append((path,b,k,x['inequality']))
            elif s=='SPLIT':
                chk(k is None and len(path)<24,'split of decided box',key)
                a=max(range(3),key=lambda a:((b[2*a+1]-b[2*a])/w0[a],-a));m=(b[2*a]+b[2*a+1])/2;chk(x['direction']==a and F(x['mid'])==m,'split place',key)
                l=list(b);h=list(b);l[2*a+1]=m;h[2*a]=m;stack+=[(path+'1',h),(path+'0',l)]
                if isc: chk(True,'',key)
            else:
                chk(s!='INHERITED','inherited',key);S['open'][s]+=1;ov+=v
                if s=='DEPTH_LIMIT': S['dl'].append((path,b,{q:tuple(map(float,v2)) for q,v2 in acc.items()}))
            acc={};g={};lastq=None;ended=None;lastm=None;continue
        t=x['task'];m=t['method'];chk(ended is None,'event after cut',key)
        if m=='reuse':
            K=(tuple(b[:4]),t['pieces']);chk(K in cache and t['source']==cache[K][0] and t['source']<path and b[5]<=R and sameP(t['P'],b[:4]),'reuse source',key)
            tk=cache[K][1] if K in cache else {}
            if tk: chk({q:I(v) for q,v in t['tickets'][-1]['after'].items()}==tk,'reuse ticket',key);acc=dict(tk)
            else: chk(not t['tickets'],'reuse empty',key)
            lastm='lead-reuse';S['lead']['reuse']+=1;continue
        if m=='gate': continue
        q=t['n'];chk(x['limit']==CAP[q] and (lastq is None or q>=lastq),'cap',key);lastq=q
        if m=='lead':
            n=t['pieces'];K=(tuple(b[:4]),n);chk(n==(8 if hard else 1) and len(path) in((8,11,14) if hard else (8,11)) and root[3]==0,'lead place',key)
            cache.setdefault(K,(path,{}));S['lead'][q]+=1
        if ty=='cut':
            S['cuts'][m,q]+=1;chk(min(x['remaining'])>0,'cut reason',key);S['cost'][m,q]+=sum(c[0] for c in x['seconds']);ended=1;continue
        if ty=='failure': chk(x['status']=='BUDGET','failure '+x['status'],key);S['cuts']['fail',x['status']]+=1;ended=1;continue
        chk(x['stage_cpu']<CAP[q],'over cap accepted',key);tot['stage']+=1;S['cost'][m,q]+=sum(c[0] for c in x['seconds']);lastm=m
        raw=x['raw'];new=dict(acc);lo,hi=b[4],b[5];u=(lo*lo,hi*hi)
        rr=[{k:I(v) for k,v in d.items() if isinstance(v,list) and len(v)==2 and k not in('P',)} if m!='lead' else None for d in raw]
        def geo(d,tag,rad): chk(inside(I(d['_integrals'][tag]['radius']),rad),'radius '+tag,key)
        def slope():
            if lo and 'e2' in new and 'H' in new: put(new,'Hu',mul(sub(new['e2'],new['H']),(1/(2*hi*hi),1/(2*lo*lo))))
        def grad(d,r,dom,ks):
            for k in ks:
                g[k[0],'t']=[mul((-(dom[2*j+1]-dom[2*j])/2,(dom[2*j+1]-dom[2*j])/2),r[k[1]+'_'+a]) for j,a in enumerate('str')]
                for j,a in enumerate('str'): chk(inside(r[k[1]+'_'+a+'_term'],g[k[0],'t'][j]),'term',key);g[k[0],'t'][j]=r[k[1]+'_'+a+'_term']
        def mid(name,d,tag,f=F(1)):
            v=sc(I(d['_integrals'][tag]['value']),f);g[name,'m']=cap(g[name,'m'],v) if (name,'m') in g else v
        val=lambda n:add(g[n,'m'],*g[n,'t'])
        ext=[*b[:4],F(0),hi];A2=[*b[:4],F(0),hi/2];B2=[*b[:4],lo/2,hi]
        if m=='lead':
            d=raw[0];chk(d['complete'] is True and d['fallback']==0 and d['nodes']==d['panels']*q*q and sameP(d['P'],b[:4]) and d['q']==q and d['axis']==root[0] and d['R']=='1/16' and len(d['R6'])==t['pieces'],'lead ticket',key)
            v=lead(d,t['pieces'],b);put(new,'Hu',v);chk(new['Hu'][0]<=new['Hu'][1],'empty',key);cache[K]=(cache[K][0],dict(new));S['leadt'][q].append(x['seconds'][0][0])
        else:
            for d,bx in zip(raw,t['boxes']):
                want=[b] if m in('direct','C1','point-C1','Q') else [ext] if m in('E','point-E') else [A2,B2]
                chk([F(v) for v in bx] in [list(w) for w in want],'unit box '+m,key)
            d=raw[0];r=rr[0]
            if m in('direct','C1'):
                for k in('H','e2','Hu'):
                    if k in r: put(new,k,r[k])
            if m in('direct','Q'):
                geo(d,'center_e4',(F(0),hi));geo(d,'zero_e2',(F(0),F(0)))
                g['A']=cap(g['A'],r['A']) if 'A' in g else r['A'];g['I']=cap(g['I'],r['I4']) if 'I' in g else r['I4'];A,i4=g['A'],g['I']
                put(new,'Hu',sc(i4,F(1,6)));put(new,'H',add(A,mul(u,sc(i4,F(1,6)))));put(new,'e2',add(A,mul(u,sc(i4,F(1,2)))));put(new,'H',add(A,mul((F(0),hi*hi),sc(i4,F(1,2)))))
            mm=(lo+hi)/2
            if m in('C1','point-C1'):
                geo(d,'center_g',(mm,mm));geo(d,'center_e2',(mm,mm));mid('CH',d,'center_g',1/mm);mid('CE',d,'center_e2')
                if m=='C1':
                    for j in d['_integrals']:
                        if j.startswith('joint'): chk(all(b[2*a]-F(1,2**100)<=F(p[0]) and F(p[1])<=b[2*a+1]+F(1,2**100) for a,p in enumerate(d['_integrals'][j]['physical_box'])),'joint box',key)
                    grad(d,r,b,(('CH','H'),('CE','e2')))
                put(new,'H',val('CH'));put(new,'e2',val('CE'))
            if m in('E','point-E'):
                geo(d,'center_e2',(hi/2,hi/2));mid('E',d,'center_e2')
                if m=='E': grad(d,r,ext,(('E','e2'),));chk(all(inside(I(p),(ext[2*a],ext[2*a+1])) for a,p in enumerate(d['_integrals']['expanded']['physical_box'])),'E domain',key)
                put(new,'H',val('E'));put(new,'e2',val('E'));exd=(d,r)
            if m in('two','point-two'):
                got={tuple(F(v) for v in bx):(d,r) for d,r,bx in zip(raw,rr,t['boxes'])}
                if len(got)==1: chk(lo==0,'half missing',key);got[tuple(B2)]=exd
                for nme,bx in(('L',A2),('M',B2)):
                    dd,r2=got[tuple(bx)];c=(bx[4]+bx[5])/2;geo(dd,'center_e2',(c,c));mid(nme,dd,'center_e2')
                    if m=='two': grad(dd,r2,bx,((nme,'e2'),));chk(all(inside(I(p),(bx[2*a],bx[2*a+1])) for a,p in enumerate(dd['_integrals']['expanded']['physical_box'])),'half domain',key)
                l,mh=cap(val('L'),val('E')),cap(val('M'),val('E'));put(new,'H',sc(add(l,mh),F(1,2)));put(new,'e2',mh)
            if m!='direct': slope()
        chk(all(v[0]<=v[1] for v in new.values()),'empty',key)
        chk({k:I(v) for k,v in x['result']['after'].items()}==new,'assembly '+m,key);acc=new
    chk(not stack and vol+ov==1,'volume',J['id']);done=set(L[-1]['statuses'])<={'COVERED'};chk(done==(vol==1),'complete flag',J['id'])
    S.update(done=done,vol=float(vol),cpu=L[-1]['seconds'][0],kind=J['kind'],curve=isc,maxd=max(x['depth'] for x in L if x['type']=='node'),root=root);info[J['id']]=S;tot['node']+=S['nodes'];tot['leaf']+=sum(S['leaf'].values())
print('replayed',dict(tot),'violations',dict(bad),dict(ex))
for kind in('retry','parent','arc'):
    X=[s for s in info.values() if s['kind']==kind];print(kind,len(X),'done',sum(s['done'] for s in X),'axis',{a:(sum(s['done'] for s in X if s['root'][0]==a),sum(s['root'][0]==a for s in X)) for a in(1,2)})
for k,s in info.items(): print(k,s['kind'],'curve' if s['curve'] else '','DONE' if s['done'] else 'OPEN %.4f'%s['vol'],'cpu %.0f'%s['cpu'],'nodes',s['nodes'],'maxd',s['maxd'],dict(s['leaf']),'cuts',dict(s['cuts']),'open',dict(s['open']),'lead',dict(s['lead']),{q:(round(max(v),2)) for q,v in s['leadt'].items()})
g=defaultdict(list)
for s in info.values():
    if s['kind']=='parent': g[tuple(s['root'][:2])].append((s['cpu'],s['done']))
print({k:[(round(a),b) for a,b in v] for k,v in g.items()},'centre 256 lower h %.2f'%(sum(16*sum(c for c,_ in v) for v in g.values())/3600),'unfinished at 300 s: %.2f'%(sum(16*sum(c if d else 300 for c,d in v) for v in g.values())/3600))
pickle.dump({k:(s['leaves'],s['dl'],s['done']) for k,s in info.items()},open('/home/claude/work/v5leaves.pkl','wb'))
