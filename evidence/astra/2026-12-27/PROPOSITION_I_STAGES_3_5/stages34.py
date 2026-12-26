from geometry import *
from fractions import Fraction as F
from gate import write,need
from evaluate import BetaGroup,evaluate,verify,point_polar,point_cut
from primary import pack
import maps,mesh,poly5 as P
import json,time,os
import numpy as np
SHAPES=[(F(1),F(1)),(F(1),F(6)),(F(16,5),F(1)),(F(16,5),F(6)),(F(2),F(3))]
def stage3_point(i):
    si,j=divmod(i,10);s,t=SHAPES[si]
    # Five equatorial points (including origin): evaluate (4). Disk midpoint fixed on short axis.
    if j in (0,1,2,4,7):
        beta=PI/2 if j==2 else PI/4 if j==4 else A(0)
        r=A(0) if j==0 else A(1)/2 if j==7 else A(1)
        return point_polar(s,t,r,PI/2,beta,j in (1,2,4),zero=True,id=i)
    if j==3:lam=A(0);beta=A(0)
    elif j==5:lam=PI/4;beta=A(0)
    elif j==6:lam=PI/4;beta=PI/2
    else:lam=A(2).sqrt().atan();beta=PI/4
    r=A(1)/2 if j==8 else A(1)
    return point_polar(s,t,r,lam,beta,j!=8,id=i)
def run3(out,lib,budget):
    low=[];cost=[]
    for i in range(50):
        p=stage3_point(i);rec=evaluate(p,lib,HALF,budget.tick)
        write(out/f'p{i:02d}.json',rec)
        W=verify(p,rec,HALF,budget.tick,lib)
        if i==0:need(W.contains(A(4)/3),'sphere centre')
        if p['shape']==(F(1),F(1)) and p['surface']:need(W.contains(PI*PI/32),'sphere surface')
        low.append(rec['W'][0]);cost.append(rec['cpu_seconds'])
        print('stage3 point',i,'recorded',flush=True)
    m=F(min(low),2**90)
    den=next((d for d in (16,32,128) if 4*F(1,d)<=m),None)
    return dict(status='PASS' if den else 'RETURN_JUDGE',eps=den,m=str(m),points=50,numeric_cpu_seconds=sum(cost))

def append(f,row):
    f.write(json.dumps(row,separators=(',',':'),sort_keys=True)+'\n')
def timing():
    return dict(point_cpu_seconds=0.,point_verify_seconds=0.,sample_seconds=0.,
                points=0,verified_points=0,groups=0,verified_groups=0,samples=0)

def check_timing(metrics,plan):
    n=mesh.total_points(plan)
    groups=sum(nj for name in mesh.face_names() for nj,_ in mesh.sampled_rows(plan,name))
    need(metrics['points']==metrics['verified_points']==n and
         metrics['groups']==metrics['verified_groups']==groups and
         metrics['samples']==(n+999)//1000,'point timing counts')

def coefficient(out,gi,den,plan,name,lib,budget,check,metrics):
    tol=A(1)/(den*3200);s,t=maps.FIXED;path=out/(name+'.jsonl')
    group=None
    with path.open('r' if check else 'x') as f:
        def receipt(row):
            if check:
                line=f.readline()
                need(line and json.loads(line)==row,'group/point replay')
            else:append(f,row)
        def source(i,j,k):
            nonlocal group
            budget.tick();start=time.process_time()
            p=mesh.point(s,t,gi,den,plan,name,i,j,k)
            need(p['id']==[name,i,j,k],'point ID')
            if k==0:
                group=BetaGroup(p)
                receipt(group.record)
                metrics['verified_groups' if check else 'groups']+=1
            table=group.table(p)
            rec,W=group.point(p,table,lib,tol)
            n=P.centre(W,tol)
            receipt(dict(id=p['id'],point=rec,centre=n))
            elapsed=time.process_time()-start
            if check:
                # Global zero-based index across all faces, independent of W.
                if metrics['verified_points']%1000==0:
                    start=time.process_time()
                    group.compare_unshared(p,table)
                    metrics['sample_seconds']+=time.process_time()-start
                    metrics['samples']+=1
                metrics['point_verify_seconds']+=elapsed
                metrics['verified_points']+=1
            else:
                metrics['point_cpu_seconds']+=elapsed
                metrics['points']+=1
            return n
        X=mesh.position_coeff(plan,name,source,budget.tick,check)
        if check:
            need(not f.readline(),'surplus points')
            old=np.load(out/(name+'.npy'),allow_pickle=False)
            need(old.shape==X.shape and old.dtype==np.int64,'coefficient shape')
            # Both independently rounded transforms enclose the same exact coefficient.
            delta=2*P.roll_error(X.ndim)
            need(np.all(old>=X-delta) and np.all(old<=X+delta),'coefficient comparison')
        else:
            f.flush();os.fsync(f.fileno());np.save(out/(name+'.npy'),X,allow_pickle=False)
        return X
def loadpoly(out):
    return {n:np.load(out/(n+'.npy'),allow_pickle=False) for n in mesh.face_names()}
def poli(C,name,X):
    return P.evaluate(C[name],X,P.roll_error(C[name].ndim))
def pos(gi,den,axis,X):
    return maps.forward(gi,den,axis,aa(X))
def test_recipes(gi,den):
    """50 off-root points, three equation(4), three I/II boundary, 32 layer midfaces."""
    for j in range(10):
        a=F(j+1,13);b=F(2*j+1,23);z=F(2*j-9,23)
        for name in ('A','G','T','L','U'):
            yield dict(kind='off',name=name,a=str(a),b=str(b if name=='A' else 2*b-1),z=str(z),layer=j%16)
    for k in [F(1,4),F(7,8),F(1)]:
        yield dict(kind='eq4',k=str(k),z='1/5')
    for k in [F(1,4),F(7,8),F(1)]:
        yield dict(kind='join',k=str(k),z='-1/7')
    for j in range(16):
        for name in ('L','U'):
            yield dict(kind='mid',name=name,a='3/13',b='0',z='-3/11',layer=j)

def layer_eval(C,kind,a,z,j,theta):
    need(0<=j<16 and 0<=theta<=1,'layer cell')
    return aa(1-theta)*poli(C,kind+f'{j:02d}',[a,z])+aa(theta)*poli(C,kind+f'{j+1:02d}',[a,z])
def chart1_value(C,gi,den,a,k,z):
    B=maps.bounds_i(gi,den);top=1-16*aa(B['w'])
    if k==A(1):return poli(C,'L00',[a,z])
    if k<=A(3)/4:
        X=maps.inverse(gi,den,'K',k.atanh()) if k>0 else A(0)
        return poli(C,'A',[a,X,z])
    if k<top:
        X=maps.inverse(gi,den,'G',k.atanh());return poli(C,'G',[a,X,z])
    d=(1-k)/aa(B['w']);j=int(d.mid().floor().unique_fmpz())
    need(0<=j<16 and d>=j and d<=j+1,'layer face')
    # d interval, weights enclose actual d
    return (j+1-d)*poli(C,f'L{j:02d}',[a,z])+(d-j)*poli(C,f'L{j+1:02d}',[a,z])
def chart2_value(C,gi,den,lam,r,z,surface):
    X=maps.inverse(gi,den,'L',lam) if lam>0 else A(0)
    if surface:return poli(C,'U00',[X,z])
    B=maps.bounds_i(gi,den);top=1-16*aa(B['v'])
    if r<top:
        Y=maps.inverse(gi,den,'T',r.atanh());return poli(C,'T',[X,Y,z])
    d=(1-r)/aa(B['v']);j=int(d.mid().floor().unique_fmpz())
    need(0<=j<16 and d>=j and d<=j+1,'tip layer')
    return (j+1-d)*poli(C,f'U{j:02d}',[X,z])+(d-j)*poli(C,f'U{j+1:02d}',[X,z])
def test_point(C,gi,den,r):
    kind=r['kind'];s,t=maps.FIXED;z=aa(F(r['z']));beta=z.acos()/2;B=maps.bounds_i(gi,den)
    if kind in ('eq4','join'):
        k=aa(F(r['k']));surf=k==1
        a=A(0) if kind=='eq4' else A(1)
        al=A(0) if kind=='eq4' else maps.ai(B['A'][1])
        pt=point_cut(s,t,al,k,beta,surf)
        ans=[chart1_value(C,gi,den,a,k,z)]
        if kind=='join':
            lam=(k/(al.cosh()*al.tanh())).atan()
            # r=1,alpha=alpha1 => lam exactly lambda_max, caller knows closed endpoint.
            if surf:ans.append(poli(C,'U00',[A(1),z]))
            else:ans.append(chart2_value(C,gi,den,lam,pt['r'],z,False))
        return pt,ans
    name=r['name'];x=F(r['a']);y=F(r['b']);a=aa(x);b=aa(y)
    if name=='A':
        al=pos(gi,den,'A',x);k=pos(gi,den,'K',y).tanh()
        return point_cut(s,t,al,k,beta),[poli(C,name,[a,b,z])]
    if name=='G':
        al=pos(gi,den,'A',x);k=pos(gi,den,'G',y).tanh()
        return point_cut(s,t,al,k,beta),[poli(C,name,[a,b,z])]
    if name=='T':
        lam=pos(gi,den,'L',x);rad=pos(gi,den,'T',y).tanh()
        return point_polar(s,t,rad,lam,beta),[poli(C,name,[a,b,z])]
    j=r['layer'];theta=F(1,2)
    v=1-aa((j+theta)*(B['w'] if name=='L' else B['v']))
    if name=='L':pt=point_cut(s,t,pos(gi,den,'A',x),v,beta)
    else:pt=point_polar(s,t,v,pos(gi,den,'L',x),beta)
    return pt,[layer_eval(C,name,a,z,j,theta)]
def run4(out,den,lib,budget):
    gi,plan,counts,L=maps.fixed_plan(den)
    need(mesh.total_points(plan)==sum(counts.values()),'fixed count')
    write(out/'PLAN.json',dict(group=gi,shape=[str(v) for v in maps.FIXED],plan=plan,counts=counts,leb=L))
    metrics=timing()
    for name in mesh.face_names():
        coefficient(out,gi,den,plan,name,lib,budget,False,metrics)
        print('stage4 table',name,flush=True)
    # independently rebuild all point panels, native results and coefficient transform
    for name in mesh.face_names():coefficient(out,gi,den,plan,name,lib,budget,True,metrics)
    check_timing(metrics,plan);write(out/'VERIFY_TIMING.json',metrics)
    C=loadpoly(out);n=0
    for i,r in enumerate(test_recipes(gi,den)):
        pt,vals=test_point(C,gi,den,r);rec=evaluate(pt,lib,A(1)/(den*3200),budget.tick)
        W=verify(pt,rec,A(1)/(den*3200),budget.tick,lib)
        vals=[v+radius(A(1)/den) for v in vals]
        write(out/f'test{i:02d}.json',dict(recipe=r,point=rec,interpolation=[pack(v) for v in vals]))
        need(all(W.overlaps(v) for v in vals),'off-node mismatch')
        if len(vals)==2:need(vals[0].overlaps(vals[1]),'chart boundary mismatch')
        n+=1
    need(n==88,'test count')
    return dict(status='PASS',eps=den,points=mesh.total_points(plan),comparisons=n)
