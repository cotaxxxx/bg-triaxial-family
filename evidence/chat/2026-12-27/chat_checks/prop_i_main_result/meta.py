import sys,json,hashlib;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/m1')
from pathlib import Path
import tickets as T,boxes
from fractions import Fraction as F
D=Path('/home/claude/r_main/out/out');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
seal=json.loads((D/'FINISHED').read_bytes());print('seal',all(sha(D/k)==v for k,v in seal.items()),len(seal))
plan=T.plan(T.noop);print('plan',T.enc(plan)==(D/'plan.json').read_bytes())
T.init(D/'tickets',plan,'ce852635fb59a682ed1743e46c9300e8e4318124','/tmp/b2/kernel.so')
inv=json.loads((D/'inventory.json').read_bytes());exp={T.path(k).name for ph in T.PHASES for k in T.jobs(ph)};print('inventory names',set(inv)==exp,len(inv))
n=b=0
for name,h in inv.items():
    p=D/'tickets'/name
    if p.exists():n+=1;b+=sha(p)!=h or p.with_suffix('.sha').read_text()!=h
    elif name.startswith('restrict_'):n+=1;b+=p.with_suffix('.sha').read_text()!=h
    else:assert name.startswith('point_')
print('hash checked',n,'bad',b);print('summary',T.enc(T.summary())==(D/'summary.json').read_bytes())
pts=sum(v[1] for v in T.INDEX.values());print('points',pts)
# own tree check: every parent once, splits are exact halves, leaves covered with stored lower bound > 1/16, volumes add to 1
tot=lv=0;mn=[];deep={}
base={tuple(k):B for r in boxes.parent_groups().values() for k,B in r}
for i,j in T.PARENTS:
    d=json.loads(T.read(('box',i,j)));assert len(d['summary'])==1770 and {tuple(s[0]) for s in d['summary']}==set(base)
    tr={}
    for key,path,lo,hi,tag in d['tree']:tr.setdefault(tuple(key),{})[path]=(F(lo),F(hi),tag)
    for key,t in tr.items():
        vol=F(0)
        for p,(lo,hi,tag) in t.items():
            tot+=1;assert lo<=hi and (p=='' or p[:-1] in t and t[p[:-1]][2]=='SPLIT')
            if tag=='SPLIT':assert p+'0' in t and p+'1' in t
            else:
                assert tag=='COVERED' and lo>F(1,16);vol+=F(1,2**len(p));lv+=1;mn.append(lo);deep[len(p)]=deep.get(len(p),0)+1
        assert vol==1
    assert set(tr)==set(base)
print('boxes',tot,'leaves',lv,'all leaves > 1/16 and volumes 1; leaf depths',dict(sorted(deep.items())))
