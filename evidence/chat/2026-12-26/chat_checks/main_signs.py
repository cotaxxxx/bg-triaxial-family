"""(1) tight leaves on a grid; (2) certified sign of H on the faces r=1/4 and r=1, as share of the shape square; (3) cost."""
import sys,os,pickle,csv
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, v4_points_quad as Q
from collections import Counter,defaultdict
LV=[];I={}
for p in(0,1):
    a,b=pickle.load(open('/home/claude/work/mainleaves%d.pkl'%p,'rb'));LV+=a;I.update(b)
mar=lambda x:max(x[4]['H'][0],-x[4]['H'][1]) if x[3]=='H' else -x[4][x[3]][1]
T=sorted(LV,key=mar)[:40];bad=0;ex=0
for id,path,b,rule,acc in T:
    for s in b[:2]:
        for t in b[2:4]:
            for r in(b[4],(b[4]+b[5])/2,b[5]):
                g,e=Q.val(int(id[0]),s,t,r);v={'H':g/r,'e2':e}[rule];lo,hi=acc[rule];ex=max(ex,lo-v,v-hi);bad+=not(v>0 if lo>0 else v<0)
print('40 tightest leaves, 12 grid points each: sign failures',bad,'largest excess %.1e'%ex)
for face in(.25,1.):
    for ax in(1,2):
        A=defaultdict(float);wh=set()
        for id,path,b,rule,acc in LV:
            if int(id[0])!=ax or b[4 if face<1 else 5]!=face: continue
            a=(b[1]-b[0])*(b[3]-b[2])/(2.2*5);lo,hi=acc.get('H',(-1,1));k='+' if lo>0 else '-' if hi<0 else 'undecided';A[k]+=a
            if k=='undecided' : wh.add(tuple(map(int,id.split('_')[1:3])))
        print('face r=',face,'axis',ax,{k:round(v,4) for k,v in A.items()},'undecided tiles',len(wh),sorted(wh)[:40])
Z=Counter();N=Counter();top=[]
for k,x in I.items(): z='pole' if x['zone']==2 else 'mid';Z[z]+=x['cpu'];N[z]+=1;top.append((round(x['cpu'],1),k,x['nodes'],x['maxd']))
top.sort(reverse=True);print('cpu h',{z:round(v/3600,3) for z,v in Z.items()},N,'over 120 s',sum(c>120 for c,*_ in top),[ (sum(c>120 for c,k,*_ in top if (int(k.split('_')[3])>=12)==q)) for q in(0,1)]);print(top[:12],'max depth',max(t[3] for t in top))
