"""After the replay: (1) float points against accepted leaves, (2) where the ordinary centre route spends its time, (3) true signs on the unfinished parents."""
import sys,os,json,pickle,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, v4_points_quad as Q
from fractions import Fraction as F
from collections import Counter,defaultdict
rng=np.random.default_rng(11);D=pickle.load(open('/home/claude/work/v5leaves.pkl','rb'))
N=bad=0
for k,(lv,dl,done) in D.items():
    ax=int(k[0])
    for path,b,rule,ineq in lv:
        b=[float(x) for x in b]
        s,t,r=[b[2*j]+(b[2*j+1]-b[2*j])*rng.random() for j in range(3)]
        r=max(r,min(b[5],.01));g,e=Q.val(ax,s,t,r);h=g/r;u=(e-h)/(2*r*r);N+=1
        ok={'H>0':h>-1e-7,'H<0':h<1e-7,'e2<0':e<1e-7,'Hu<0':u<1e-3}[ineq]
        if not ok: bad+=1;print('CONTRA',k,path,rule,ineq,s,t,r,h,e,u)
print('leaf points',N,'contradictions',bad)
print('--- time by method, ordinary parents; and outcome')
for f in sorted(glob.glob('/home/claude/v5res/out/result/*.jsonl')):
    k=os.path.basename(f)[:-6];T=Counter();win=Counter();last=None;nb=0;dead=0.;c=0.;dep=Counter()
    lead=False
    for l in open(f):
        x=json.loads(l)
        if x['type'] in('stage','cut'):
            m=x['task']['method'];lead|=m=='lead';d=sum(a[0] for a in x['seconds']);T[f"{m}.{x['task']['n']}"]+=d;c+=d;last=f"{m}.{x['task']['n']}"
        elif x['type']=='node':
            if x['status']=='COVERED': win[last]+=1
            elif x['status']=='SPLIT': dead+=c
            nb+=1;c=0.
    if lead: continue
    print(k,'DONE' if D[k][2] else 'open',{a:round(b,1) for a,b in T.most_common(7)},'on split boxes %.0f'%dead,'closed by',dict(win.most_common(5)))
print('--- true signs on unfinished parents (grid)')
for k,(lv,dl,done) in D.items():
    if done: continue
    ax,j,l,kk=map(int,k.split('_')[:4]);S=[]
    for s in np.linspace(1+.55*j,1+.55*(j+1),5):
        for t in np.linspace(1+.625*l,1+.625*(l+1),5):
            for r in np.linspace(max(kk/16,.01),(kk+1)/16,3):
                g,e=Q.val(ax,s,t,r);h=g/r;S.append((h,e,(e-h)/(2*r*r)))
    S=np.array(S);print(k,'H [%.3f %.3f]'%(S[:,0].min(),S[:,0].max()),'e2 max %.3f'%S[:,1].max(),'U max %.3f'%S[:,2].max(),'none of H!=0,e2<0,U<0:',int(((S[:,1]>=0)&(S[:,2]>=0)&(abs(S[:,0])<1e-3)).sum()))
