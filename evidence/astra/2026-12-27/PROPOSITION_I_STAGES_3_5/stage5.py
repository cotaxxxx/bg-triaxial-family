"""Diagnostic only: all ragged production dimensions, synthetic coefficients,
one representative shape small box per group, extrapolation, then fixed-shape box test.
"""
import os,json,time,resource,math
import numpy as np
from fractions import Fraction as F
from gate import write,need
import maps,mesh,poly5 as P,boxes
from geometry import A,aa
from stages34 import loadpoly,append,check_timing

def rss():return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024
def tick_time():return time.process_time()
# Actual mock samples at production root counts, a shifted polynomial with
# positive but small margin and deterministic dyadic high-mode noise.
def rootq(n,j):
    # Only SYNTHETIC data: exact dyadic integer obtained from outward root ball midpoint.
    return int((maps.znodes(n)[j].mid()*2**24).floor().unique_fmpz())
from functools import lru_cache
rootq=lru_cache(None)(rootq)
def mock_source(plan,name,den,ns,nt,si,ti):
    dims=mesh.sampled_rows(plan,name);outer=plan['alpha'] if name[0] in ('A','G','L') else plan['lam']
    def term(q,even): # exact integer, synthetic shifted square / quartic
        if even:return ((q*q-2**46)**2)//2**48
        return (q-2**22)**2
    s,t=rootq(ns,si),rootq(nt,ti)
    base=5*P.SCALE//(4*den)+(term(s,False)+term(t,False))//(2*den)
    def source(i,j,k):
        nj,nz=dims[i];u=rootq(outer,i);z=rootq(nz,k)
        v=0 if name[0] in ('L','U') else term(rootq(nj*2 if name=='A' else nj,j),name=='A')
        # Small reproducible dyadic noise; fill all actual nodes; no W-dependent pruning.
        noise=((i*9797+j*31337+k*65521+si*31+ti*71+sum(map(ord,name))*113)%257-128)*64
        return base+(term(u,True)+term(z,False)+v)//(2*den)+noise
    return source
def dims(group,name):
    arr=[mesh.table_dims(p,name) for row in group['rows'] for p in row]
    return (group['ns'],group['nt'],*[max(v) for v in zip(*arr)])
def mock_coeff(group,name,den,budget,check=False):
    ns,nt=group['ns'],group['nt'];X=np.zeros(dims(group,name),dtype=np.int64);count=0
    for si,row in enumerate(group['rows']):
        for ti,plan in enumerate(row):
            src=mock_source(plan,name,den,ns,nt,si,ti)
            Y=mesh.position_coeff(plan,name,src,budget.tick,check)
            X[(si,ti,*[slice(0,n) for n in Y.shape])]=Y
            count+=sum(a*b for a,b in mesh.sampled_rows(plan,name))
    # t outer, so s before t; all filled rows are coefficients in common X.
    X=P.transform(X,0,budget.tick,check);X=P.transform(X,1,budget.tick,check)
    return X,count
def same_tensor(X,Y,units):
    need(X.shape==Y.shape,'mock shape')
    a=X.ravel();b=Y.ravel()
    for i in range(0,len(a),1000000):need(np.all(np.abs(a[i:i+1000000]-b[i:i+1000000])<=units),'mock transform replay')
def load_restricted(base,names,extra,check):
    return [P.Poly(np.load(base/(n+'.npy'),mmap_mode='r',allow_pickle=False),0,check) for n in names]
class MeasuredPoly:
    """Time each face separately, including both faces of a layer box."""
    def __init__(self,stats,name,poly,phase):
        self.poly=poly
        self.phase=phase
        self.row=stats.setdefault(name,dict(kept_terms=len(poly.terms),boxes=0,audit_boxes=0,
                                            bound_cpu=0.,audit_bound_cpu=0.))
        need(self.row['kept_terms']==len(poly.terms),'kept term count')

    def bound(self,B):
        start=tick_time()
        result=self.poly.bound(B)
        self.row[self.phase+'bound_cpu']+=tick_time()-start
        self.row[self.phase+'boxes']+=1
        return result

def rate(seconds,work):
    return seconds/work if work else None

def term_metrics(stats,btime,atime):
    need(set(stats)==set(mesh.face_names()),'table inventory')
    work=0
    for row in stats.values():
        need(row['boxes']==row['audit_boxes']>0,'table box count')
        n=row['boxes']*row['kept_terms']
        work+=n
        row['cpu_seconds_per_box_term']=rate(row['bound_cpu'],n)
        row['audit_cpu_seconds_per_box_term']=rate(row['audit_bound_cpu'],n)
    return dict(tables=stats,box_terms=work,cpu_seconds_per_box_term=rate(btime,work),
                audit_cpu_seconds_per_box_term=rate(atime,work))

def run_trees(base,ledger,den,gi,shape_axes,extras,depthcap,boxcap,budget):
    groups=boxes.parent_groups();stats={};counts=[];verify=[];btime=atime=0.0;eps=F(1,den)
    with ledger.open('x') as f:
        for names,parents in groups.items():
            polys=load_restricted(base,names,extras,False);extra=max(F(extras[n]) for n in names)
            polys=[MeasuredPoly(stats,name,p,'') for name,p in zip(names,polys)]
            start=tick_time()
            for key,B in parents:
                budget.tick()
                # physical endpoints reconstructed outward; layer pairs evaluated by hull.
                boxes.physical(gi,den,key,B,names)
                c=boxes.tree(key,shape_axes+B,polys,eps,depthcap,boxcap,extra,budget.tick,lambda r:append(f,r))
                counts.append(c)
            btime+=tick_time()-start;del polys
        f.flush();os.fsync(f.fileno())
    with ledger.open('r') as f:
        for names,parents in groups.items():
            polys=load_restricted(base,names,extras,True);extra=max(F(extras[n]) for n in names)
            polys=[MeasuredPoly(stats,name,p,'audit_') for name,p in zip(names,polys)]
            start=tick_time()
            for key,B in parents:
                c=boxes.verify_tree(key,shape_axes+B,polys,eps,depthcap,boxcap,extra,budget.tick,f.readline);verify.append(c)
            atime+=tick_time()-start;del polys
        need(not f.readline(),'surplus box ledger')
    need(counts==verify,'tree replay summary')
    return dict(status='PASS' if all(c['status']=='PASS' for c in counts) else 'STOP',
                depth=max(c['depth'] for c in counts),maxboxes=max(c['boxes'] for c in counts),
                boxes=sum(c['boxes'] for c in counts),subparents=len(counts),box_cpu=btime,audit_cpu=atime,
                unresolved=sum(c['status']!='PASS' for c in counts),ledger_bytes=ledger.stat().st_size,
                **term_metrics(stats,btime,atime))
def run5(out,prev,den,budget):
    plan=maps.production_plan(den,budget.tick);write(out/'MOCK_PLAN.json',plan)
    mock=[];nall=0;time0=tick_time()
    for group in plan:
        gi=group['gi'];base=out/f'mock{gi}';base.mkdir();extras={};npts=0;transform_cpu=check_cpu=restriction_cpu=restriction_check_cpu=0.
        ii,jj,intervals=next(maps.shape_box_images(gi)) # one fixed representative parent (not chosen by values)
        number_parents=sum(1 for _ in maps.shape_box_images(gi))
        for name in mesh.face_names():
            budget.tick();start=tick_time();X,n=mock_coeff(group,name,den,budget,False);transform_cpu+=tick_time()-start;npts+=n
            err=P.roll_error(X.ndim);start=tick_time();Y,n2=mock_coeff(group,name,den,budget,True)
            same_tensor(X,Y,2*err);need(n==n2,'mock sample count');check_cpu+=tick_time()-start;del Y
            start=tick_time();R,extra=P.restriction(X,intervals,err,budget.tick,False);restriction_cpu+=tick_time()-start
            start=tick_time();S,extra2=P.restriction(X,intervals,err,budget.tick,True)
            # two rounded restriction polynomials may differ: uniform L1 compare in exact scaled units.
            diff=sum(int(abs(a-b)) for a,b in zip(R.flat,S.flat))
            need(F(diff,P.SCALE)<=extra+extra2,'mock restriction replay')
            restriction_check_cpu+=tick_time()-start;del S,X
            extras[name]=str(extra);np.save(base/(name+'.npy'),R,allow_pickle=False);del R
            print('stage5 mock',gi,name,flush=True)
        nall+=npts
        write(base/'EXTRAS.json',extras)
        # Emergency limits for mock test only (not production proposals). No values seen when frozen.
        m=run_trees(base,base/'boxes.jsonl',den,gi,[(F(-1),F(1))]*2,extras,60,50001,budget)
        m.update(group=gi,shape_parent=[ii,jj],shape_parents=number_parents,points=npts,transform_cpu=transform_cpu,
                 transform_check_cpu=check_cpu,restriction_cpu=restriction_cpu,restriction_check_cpu=restriction_check_cpu,rss_bytes=rss())
        write(base/'MEASURE.json',m);mock.append(m)
        need(m['status']=='PASS','mock box emergency cap/unresolved')
    need(nall==maps.EXPECTED[den],'mock full size')
    # Caps derive exclusively from observed mock depth/box count. Two extra full cycles (10 splits);
    # four times the observed allocated nodes, plus one for odd full-tree count.
    depth=max(m['depth'] for m in mock)+10
    cap=4*max(m['maxboxes'] for m in mock)+1
    write(out/'CAPS.json',dict(depth=depth,boxes=cap,rule='mock max depth+10 (two 5D cycles); 4*mock max nodes+1; no W input'))
    # Perform real-position stage4 box test with precisely the just-fixed caps.
    C=loadpoly(prev);actual=out/'actual';actual.mkdir();extras={}
    for n,x in C.items():
        # Include all coefficient arithmetic error as uniform bound.
        extras[n]=str(F(x.size*P.roll_error(x.ndim),P.SCALE))
        # avoid copying stage4 arrays into result: hard link immutable verified file
        # copy exact bytes instead; output inventory independent of previous directory.
        np.save(actual/(n+'.npy'),x,allow_pickle=False)
    del C
    write(actual/'EXTRAS.json',extras)
    gi,fixed,_,_=maps.fixed_plan(den);actual_m=run_trees(actual,actual/'boxes.jsonl',den,gi,[],extras,depth,cap,budget)
    write(actual/'MEASURE.json',actual_m)
    # Extrapolation, not a certified time bound. Fixed-shape point timing includes
    # preparation and native but excludes reference tests and coefficient work.
    point_bytes=sum((prev/(name+'.jsonl')).stat().st_size for name in mesh.face_names())
    timing=json.loads((prev/'VERIFY_TIMING.json').read_text())
    check_timing(timing,fixed)
    n=timing['points']
    primary_est=timing['point_cpu_seconds']/n*nall
    verify_est=timing['point_verify_seconds']/n*nall
    point_est=primary_est+verify_est
    trans=sum(m['transform_cpu']+m['transform_check_cpu'] for m in mock)
    restr=sum(m['shape_parents']*(m['restriction_cpu']+m['restriction_check_cpu']) for m in mock)
    box=sum(m['shape_parents']*(m['box_cpu']+m['audit_cpu']) for m in mock)
    allcpu=point_est+trans+restr+box
    estimate=dict(point_cpu_hours=point_est/3600,primary_point_cpu_hours=primary_est/3600,point_verify_cpu_hours=verify_est/3600,transform_cpu_hours=trans/3600,restriction_cpu_hours=restr/3600,
        boxes_cpu_hours=box/3600,cpu_hours=allcpu/3600,ideal_wall_hours_12=allcpu/3600/12,
        wall_hours_12_sequential_transforms=(trans+(point_est+restr+box)/12)/3600,
        peak_rss_single_bytes=rss(),twelve_worker_rss_upper_estimate_bytes=12*rss(),
        point_ledger_bytes_estimate=math.ceil(point_bytes/n*nall),
        box_ledger_bytes_estimate=sum(m['shape_parents']*m['ledger_bytes'] for m in mock),
        coefficient_bytes=sum(int(np.prod(dims(g,n),dtype=np.int64))*8 for g in plan for n in mesh.face_names()),
        box_fraction=(box+restr)/allcpu,limit200='WITHIN' if allcpu<=200*3600 else 'RETURN_JUDGE',
        caveat='one fixed shape timing and synthetic density; no guarantee for actual W3, parallel overhead or other shape boxes')
    write(out/'ESTIMATE.json',estimate)
    return dict(status='PASS' if actual_m['status']=='PASS' and estimate['box_fraction']<=0.2 and allcpu<=200*3600 else 'RETURN_JUDGE',
                eps=den,actual=actual_m,mock=mock,caps=dict(depth=depth,boxes=cap),estimate=estimate)
