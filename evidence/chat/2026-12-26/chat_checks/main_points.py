"""Two float points per accepted outer leaf (own quadrature): the values must lie in the leaf's certified intervals, and the leaf sign must hold.  args: PART"""
import sys,os,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, v4_points_quad as Q
from collections import Counter,defaultdict
p=int(sys.argv[1]);LV,I=pickle.load(open('/home/claude/work/mainleaves%d.pkl'%p,'rb'));rng=np.random.default_rng(100+p)
N=bad=out=0;wc=9;rules=Counter();W=defaultdict(lambda:(9.,None));over=0.;hs=Counter()
for id,path,b,rule,acc in LV:
    ax=int(id[0]);z='pole' if int(id.split('_')[3])>=12 else 'mid';rules[z,rule]+=1
    if rule=='H': m=max(acc['H'][0],-acc['H'][1]);hs[z,ax,'+' if acc['H'][0]>0 else '-']+=1
    else: m=-acc[rule][1]
    if m<W[z,rule][0]: W[z,rule]=(m,id+':'+path)
    for _ in range(2):
        s,t,r=[b[2*j]+(b[2*j+1]-b[2*j])*rng.random() for j in range(3)]
        g,e=Q.val(ax,s,t,r);v={'H':g/r,'e2':e,'Hu':(e-g/r)/(2*r*r)};N+=1
        for k,(lo,hi) in acc.items():
            d=max(lo-v[k],v[k]-hi)
            if d>over: over=d;wo=(id,path,k,s,t,r,v[k],lo,hi)
            out+=d>1e-6
        q=v[rule];bad+=not(q*np.sign(acc['H'][0])>0 if rule=='H' and acc['H'][0]>0 else q<0)
print('part',p,'points',N,'sign contradictions',bad,'outside interval >1e-6',out,'largest excess %.1e'%over,wo if over else '')
print(' rules',dict(rules),'\n sign of H on H leaves',dict(hs),'\n smallest margin',{k:('%.2e'%v[0],v[1]) for k,v in W.items()})
