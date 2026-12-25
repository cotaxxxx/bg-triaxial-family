import json,sys,glob,os
from fractions import Fraction as F
from collections import Counter,defaultdict
R=sys.argv[1]; rep='/home/claude/pil/reference/'
st=lambda x:{k:st(v) for k,v in x.items() if not k.endswith('cpu_s')} if isinstance(x,dict) else [st(v) for v in x] if isinstance(x,list) else x
print('repro',sum(st(json.load(open(f)))==st(json.load(open(rep+os.path.basename(f).replace('.stdout','_q10.stdout')))) for f in glob.glob(R+'/reproduction/*.stdout.jsonl')))
fl=lambda p:[round(float(F(x)),4) for x in p]
for f in sorted(glob.glob(R+'/result/*.jsonl')):
    n=os.path.basename(f)[:-6]; D=[json.loads(l) for l in open(f)]; par=[F(x) for x in D[0]['box']]
    vol=0;res=[];how=Counter();dep=Counter();t=defaultdict(float);sp=0;fronts=[]
    dims=[i for i in (0,1,2) if par[2*i+1]>par[2*i]]
    def V(b):
        v=F(1)
        for i in dims: v*=(b[2*i+1]-b[2*i])/(par[2*i+1]-par[2*i])
        return v
    last={}
    for r in D:
        if r['type']=='stage': t[r['method']+str(r['n'])]+=r['seconds'][0]; last=r['after']
        if r['type'] in('failure','interrupted'): how['FAIL '+str(r.get('status'))]+=1
        if r['type']!='node': continue
        b=[F(x) for x in r['box']]
        if r['status'] in('COVERED','INHERITED'): vol+=V(b); how[r.get('inequality',r['status'])]+=1; dep[r['depth']]+=1
        elif r['status']!='SPLIT': res.append(r)
    if set(D[-1]['statuses'])<={'COVERED','INHERITED'} : assert vol==1,n; 
    print(n,'boxes',D[-1]['opened'],'covered %.4f'%float(vol),dict(how),'maxdepth',max(dep) if dep else None,{k:round(v,1) for k,v in t.items()})
    if res:
        mx=max(r['depth'] for r in D if r['type']=='node'); 
        sps=[r for r in D if r['type']=='node' and r['status']=='SPLIT']
        if not sps: continue
        d=sps[-1]
        print('    parent',fl(par),'open',Counter(r['status'] for r in res),'deepest',mx); print('    last split',d['depth'],fl([F(x) for x in d['box']]),{k:fl(v) for k,v in d['accepted'].items()})
