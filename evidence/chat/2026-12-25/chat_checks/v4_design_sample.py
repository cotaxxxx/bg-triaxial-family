import hashlib,itertools,glob,os,sys
from collections import Counter
v3={tuple(map(int,os.path.basename(f)[:-13].split('_'))) for f in glob.glob(sys.argv[1]+'/*_parent.jsonl')}
h=lambda x:hashlib.sha256(('A20261208|%d|%d|%d|%d'%x).encode()).digest(); z=lambda k:0 if k<4 else 1 if k<12 else 2
ALL=list(itertools.product((1,2),range(4),range(8),range(16)));new=[];ok=0
for i,j,q in itertools.product((1,2),range(4),range(3)):
    g=sorted([x for x in ALL if x[:2]==(i,j) and z(x[3])==q],key=lambda x:(h(x),x)); ok+=set(g[:2])<=v3
    new+=[x for x in g[2:] if x not in v3][:2]
print('v3 parents',len(v3),'strata whose first two are in v3',ok,'new',len(new),'overlap',len(set(new)&v3))
print('axis1 l=0:',[x for x in new if x[0]==1 and x[2]==0],'contact k=15',[x for x in new if x[3]==15],'k=0',[x for x in new if x[3]==0])
print('new l counts by axis',Counter((x[0],x[2]) for x in new)); print(new)
