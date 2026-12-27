"""Deterministic certified tensor integration. Geometry and kernels are external."""
from fractions import Fraction as F
from collections import Counter
from flint import arb, acb, ctx
import time,resource
from config import ORDER, MAX_LEAVES, coordinates
from numeric import a, rb, dy, bounds, need, gl, undy, from_bounds
import primary,reference

def roots(n):
    return [(str(i)+":"+str(j), (F(i,n),F(i+1,n),F(j,n),F(j+1,n)),0) for i in range(n) for j in range(n)]
def area(rect):
    l,r,b,t=rect; return (r-l)*(t-b)
def split(rect):
    l,r,b,t=rect
    if r-l>=t-b:
        m=(l+r)/2; return "psi",(l,m,b,t),(m,r,b,t)
    m=(b+t)/2; return "phi",(l,r,b,m),(l,r,m,t)
def angles(rect,complexdir):
    l,r,b,t=rect; m=(l+r)/2; w=(r-l)/2; n=(b+t)/2; h=(t-b)/2
    # exact normalized ellipse rectangle +/-5/4, imag +/-3/4 of half-width
    p=rb(m,w*F(5,4) if complexdir==0 else w)*arb.pi()/2
    f=rb(n,h*F(5,4) if complexdir==1 else h)*arb.pi()
    if complexdir==0: p=acb(p,rb(F(0),w*F(3,4))*arb.pi()/2)
    if complexdir==1: f=acb(f,rb(F(0),h*F(3,4))*arb.pi())
    return p,f
def decide(fn,point,route,rect,keep_m=None):
    certs=[]; reasons=[]
    for d in (0,1):
        try:
            M,C=fn(point,*angles(rect,d),route,True)
            need(M.is_finite() and M>=0,"bound nonfinite")
            certs.append((M.upper(),C))
        except ArithmeticError as e:
            certs.append(None); reasons.append(("psi" if d==0 else "phi")+":"+str(e))
    if reasons: return None,reasons
    S=a(area(rect))*arb.pi()**2/2
    target=a(area(rect))/65536
    for m in ORDER if keep_m is None else (keep_m,):
        err=(8*S*(certs[0][0]+certs[1][0])/arb(4)**m).upper()
        if err<=target:
            return (m,err,certs),[]
    return None,["degree"]
def quadrature(fn,point,route,rect,m):
    l,r,b,t=rect
    # Gauss weights integrate on [-1,1]; physical Jacobian occurs once.
    scale=a(area(rect))*arb.pi()**2/8
    gp=gl(m,ctx.prec)
    ps=[((a((l+r)/2)+a((r-l)/2)*x)*arb.pi()/2,w) for x,w in gp]
    fs=[((a((b+t)/2)+a((t-b)/2)*x)*arb.pi(),w) for x,w in gp]
    val=arb(0)
    for psi,wp in ps:
        row=arb(0)
        for phi,wf in fs:
            v=fn(point,psi,phi,route)
            need(v.is_finite(),"nonfinite real kernel")
            row+=wf*v
        val+=wp*row
    return scale*val
def partition_check(n,trace):
    todo=list(reversed(roots(n))); count=n*n; areas=F(0); accepted=0
    for item in trace:
        need(bool(todo),"extra leaf")
        ident,rect,depth=todo.pop()
        need((ident,[str(x) for x in rect],depth)==(item["id"],item["rect"],item["depth"]),"partition order/geometry")
        if item["kind"]=="split":
            axis,lo,hi=split(rect); need(axis==item["axis"],"split axis")
            todo.extend([(ident+".1",hi,depth+1),(ident+".0",lo,depth+1)])
            count+=1; need(count<=MAX_LEAVES,"leaf limit")
        else:
            need(item["kind"]=="leaf" and item["m"] in ORDER,"bad leaf")
            areas+=area(rect); accepted+=1
    need(not todo and areas==1 and count==accepted,"incomplete partition")
    return accepted

def integrate(p,route,journal=lambda x:None,guard=lambda:None):
    ctx.prec=128
    fn=primary.evaluate if route.startswith("primary") else reference.evaluate
    n=8 if route.startswith("primary") else 9
    point=coordinates(p)
    todo=list(reversed(roots(n)))
    trace=[]; leaves=[]; reason_counts=Counter(); count=n*n
    timings=Counter(); maxdepth=0
    wall=time.monotonic(); start=time.process_time_ns()
    def record(item):
        t=time.process_time_ns(); journal(dict(item, timings_ns=dict(timings))); timings["record_ns"]+=time.process_time_ns()-t
    def certify_cell(rect,m=None):
        t=time.process_time_ns()
        try: return decide(fn,point,route,rect,m)
        finally: timings["cert_ns"]+=time.process_time_ns()-t
    def leaf_value(rect,m):
        t=time.process_time_ns()
        try: return quadrature(fn,point,route,rect,m)
        finally: timings["quad_ns"]+=time.process_time_ns()-t
    errtotal=arb(0); total=arb(0)
    while todo:
        guard()
        ident,rect,depth=todo.pop()
        maxdepth=max(depth,maxdepth)
        item=dict(id=ident,rect=[str(x) for x in rect],depth=depth,prec=128)
        d,reasons=certify_cell(rect)
        if d is None:
            reason_counts.update(reasons)
            if count>=MAX_LEAVES:
                record(dict(item,kind="failure",reasons=reasons,unprocessed=len(todo)))
                raise ValueError("leaf budget")
            axis,lo,hi=split(rect)
            item.update(kind="split",axis=axis,reasons=reasons,children=[ident+".0",ident+".1"])
            trace.append(item); record(item); count+=1
            todo.extend([(ident+".1",hi,depth+1),(ident+".0",lo,depth+1)])
        else:
            m,err,cert=d
            val=leaf_value(rect,m)
            item.update(kind="leaf",m=m,err=dy(err),bounds=bounds(val),cert=[dict(M=dy(M),**C) for M,C in cert])
            trace.append(item); record(item); leaves.append((ident,rect,depth,m))
            total+=from_bounds(bounds(val)); errtotal+=err
    partition_check(n,trace)
    need(errtotal<=arb(1)/65536,"quadrature global error")
    def enclosed():
        return total+arb(0,errtotal.upper())
    result=enclosed()
    if not result.rad()<=arb(1)/16384:
        # The only permitted precision escalation: identical accepted leaves and degrees.
        ctx.prec=256; point=coordinates(p); total=arb(0); errtotal=arb(0)
        record(dict(kind="precision",prec=256,leaves=len(leaves)))
        for ident,rect,depth,m in leaves:
            guard()
            d,reasons=certify_cell(rect,m)
            need(d is not None,"256-bit recertification failed")
            _,err,cert=d; val=leaf_value(rect,m)
            record(dict(kind="leaf256",id=ident,rect=[str(x) for x in rect],depth=depth,m=m,err=dy(err),bounds=bounds(val),cert=[dict(M=dy(M),**C) for M,C in cert]))
            total+=from_bounds(bounds(val)); errtotal+=err
        result=enclosed()
    need(errtotal<=arb(1)/65536,"quadrature total")
    need(result.is_finite() and result.rad()<=arb(1)/16384,"node radius")
    report=dict(route=route,point=list(p),prec=ctx.prec,leaves=len(leaves),depth=maxdepth,
                degree_counts=dict(Counter(m for _,_,_,m in leaves)),failures=dict(reason_counts),
                remainder=dy(errtotal.upper()),interval=bounds(result),center=dy(result.mid()),
                halfwidth=dy(max((result.mid()-result.lower()).upper(),(result.upper()-result.mid()).upper())),
                upper=dy(result.upper()),timings_ns=dict(timings),
                cpu_ns=time.process_time_ns()-start,wall_seconds=time.monotonic()-wall,
                rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    need(undy(report["halfwidth"])<=arb(1)/16384,"endpoint enclosure radius")
    return result,report
