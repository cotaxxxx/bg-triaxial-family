"""Position cover and exact interval-tree ledger. All splits use common X.
Layer pieces use the hull of two certified face polynomials (positive weights).
"""
from fractions import Fraction as F
from geometry import *
from gate import need
import maps,poly5 as P
import itertools,json
def segments(lo,hi,n):
    return [(lo+(hi-lo)*F(i,n),lo+(hi-lo)*F(i+1,n)) for i in range(n)]
def zpieces():
    w=list(map(F,['0','1/16','1/4','1/2','3/4','1']))
    def z(w):return (1-w*w)/(1+w*w)
    return [(z(b),z(a)) for a,b in zip(w,w[1:])]+[(-z(a),-z(b)) for a,b in zip(w,w[1:])]
def parts():
    # 360 and 120 logical parents. Each layer parent subdivides on the actual
    # fixed 17 faces: I groups 4,5 contain eight intervals, II group3 contains 16.
    for chart in ('A','G','T'):
        aN,kN=(6,2) if chart!='T' else (3,3)
        sec=segments(F(0) if chart=='A' else F(-1),F(1),kN)
        for i,a in enumerate(segments(F(0),F(1),aN)):
            for k,b in enumerate(sec):
                for z,Zb in enumerate(zpieces()):
                    j=k+(2 if chart=='G' else 0)
                    yield ('II' if chart=='T' else 'I',i,j,z,-1),[a,b,Zb],(chart,)
    for chart in ('L','U'):
        for i,a in enumerate(segments(F(0),F(1),6 if chart=='L' else 3)):
            for j in range(16):
                for z,Zb in enumerate(zpieces()):
                    k=4+j//8 if chart=='L' else 3
                    yield ('I' if chart=='L' else 'II',i,k,z,j),[a,Zb],(f'{chart}{j:02d}',f'{chart}{j+1:02d}')
def parent_groups():
    d={}
    for key,B,names in parts():d.setdefault(names,[]).append((key,B))
    ids=set();whole=set()
    for ns,rr in d.items():
        for key,B in rr:
            need(key not in ids,'parent ID');ids.add(key);whole.add(key[:4])
    need(len(whole)==480 and len(ids)==1770,'logical parents / layer split')
    return d
def physical(gi,den,key,B,names):
    # Outward representative endpoints of every split coordinate. z already physical.
    name=names[0]
    if name[0] in ('A','G','T'):
        a,b,z=B[-3:]
        ax='L' if name=='T' else 'A';bx={'A':'K','G':'G','T':'T'}[name]
        x=[maps.forward(gi,den,ax,aa(q)) for q in a]
        y=[maps.forward(gi,den,bx,aa(q)).tanh() for q in b]
        return [x,y,[aa(q) for q in z]]
    a,z=B[-2:];x=[maps.forward(gi,den,'A' if name[0]=='L' else 'L',aa(q)) for q in a]
    widths=maps.bounds_i(gi,den);w=widths['w' if name[0]=='L' else 'v'];j=int(name[1:])
    return [x,[aa(1-(j+1)*w),aa(1-j*w)],[aa(q) for q in z]]
def split(B,depth):
    k=depth%len(B);a,b=B[k];m=(a+b)/2
    return B[:k]+[(a,m)]+B[k+1:],B[:k]+[(m,b)]+B[k+1:]
def bound(polys,B,extra):
    vals=[p.bound(B) for p in polys]
    return min(a-extra for a,b in vals),max(b+extra for a,b in vals)
def tree(key,B,polys,eps,depthcap,boxcap,extra,tick,write_row):
    todo=[('',B)];allocated=1;num=dep=0;status='PASS'
    while todo:
        tick();path,b=todo.pop();num+=1;dep=max(dep,len(path))
        l,h=bound(polys,b,extra)
        if l>eps:tag='COVERED'
        elif h<-eps:tag='RETURN_JUDGE';status='RETURN_JUDGE'
        elif len(path)>=depthcap or allocated+2>boxcap:tag='UNRESOLVED';status='UNRESOLVED'
        else:
            tag='SPLIT';allocated+=2;x,y=split(b,len(path));todo.extend([(path+'1',y),(path+'0',x)])
        write_row([list(key),path,str(l),str(h),tag])
    need(num==allocated and num%2==1,'tree count')
    return dict(status=status,boxes=num,depth=dep)
def verify_tree(key,B,polys,eps,depthcap,boxcap,extra,tick,read):
    todo=[('',B)];allocated=1;num=dep=0;status='PASS'
    while todo:
        tick();path,b=todo.pop();line=read();need(bool(line),'box ledger short')
        K,path0,lo,hi,tag=json.loads(line);need(K==list(key) and path==path0,'box ID/tree order')
        l,h=bound(polys,b,extra);num+=1;dep=max(dep,len(path))
        need(F(lo)<=F(hi) and l<=F(hi) and F(lo)<=h,'stored interval/replay overlap')
        if tag=='SPLIT':
            need(len(path)<depthcap and allocated+2<=boxcap,'split cap')
            allocated+=2
            # independent midpoint reconstruction
            k=len(path)%len(b);x,y=b[k];m=x/2+y/2
            todo.append((path+'1',b[:k]+[(m,y)]+b[k+1:]));todo.append((path+'0',b[:k]+[(x,m)]+b[k+1:]))
        elif tag=='COVERED':need(l>eps and F(lo)>eps,'rejected positive box')
        elif tag=='RETURN_JUDGE':need(h<-eps and F(hi)<-eps,'rejected negative box');status='RETURN_JUDGE'
        elif tag=='UNRESOLVED':
            need(len(path)>=depthcap or allocated+2>boxcap,'unjustified unresolved');status='UNRESOLVED'
        else:raise ValueError('box status')
    need(num==allocated and num%2==1,'replay count')
    return dict(status=status,boxes=num,depth=dep)
