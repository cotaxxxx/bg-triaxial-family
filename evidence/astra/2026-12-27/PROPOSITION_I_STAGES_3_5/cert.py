"""K3/K4 certification and independent direct complex-box checks."""
from geometry import *
from points import ranges
from fractions import Fraction as F
GRID=2**24
def panel(P,kind,c,H,first):
    """Return safe weight bound, or raise on a failed sufficient condition."""
    r=P["r"];δ=P["delta"];K=P["Kbar"];width=3*H/4
    need(P["shape"][0]*P["shape"][1]<=P["Kbar_exact"],"K outside group")
    band=(A(3)/(5*K)).atanh()
    need(H>0 and width<=ARG,"width")
    if kind=="surface":
        need(2*width<=band,"surface width")
        if first:
            need(A(17)/8*K*(9*H/4).sinh()<=A(1)/2,"first surface patch")
        else:need(H<=A(53)/100*c,"surface argument")
        need(width.cosh()<=A(6)/5,"surface p")
        return (2*width).cosh()
    if kind=="inner":
        lo=(c-5*H/4).max(A(0));hi=c+5*H/4
        hhi=δ*hi.cosh();hlo=positive(width.cos()*δ*lo.cosh())
        J=1/positive(r-hhi*hhi/4).sqrt()
        pbar=(hlo/2+(1-r*r)/(2*hlo)).max(hhi/2+(1-r*r)/(2*hhi))
        need(pbar<=A(6)/5,"inner p")
        common=J+J**3*hhi*hhi/4
        hc=δ*c.cosh();pc=hc/2+(1-r*r)/(2*hc)
        sc=δ*c.sinh()/r.sqrt();jc=1/positive(r*(1-sc*sc/4)).sqrt()
        need(width*pc*jc+25*H*H/32*pbar*common<=band,"inner omega")
        need(width*hc*jc+25*H*H/32*hhi*common<=band,"inner chi")
        return hhi*hhi/(2*r)
    need(kind=="outer","kind")
    # Judge replacement: on the negative-cosine side do NOT multiply by cosh.
    x0=(abs(c)-5*H/4).max(A(0));cx=x0.cos()
    mx=(cx*width.cosh()).max(cx) # upper of both sign cases, safe even if sign uncertain
    hl2=positive(1+r*r-2*r*mx)
    hh=(1+r*r+2*r*width.cosh()).sqrt();hl=hl2.sqrt()
    pbar=(hl/2+(1-r*r)/(2*hl)).max(hh/2+(1-r*r)/(2*hh))
    need(pbar<=A(6)/5,"outer p")
    sinmax=abs(real_interval(c-5*H/4,c+5*H/4).sin()).upper()
    # slightly stricter rational downward-rounded argument than the old comparison
    need(2*r*sinmax*width.sinh()<= (2*ARG).tan().lower()*hl2,"outer argument")
    S=sinmax*width.cosh()+width.sinh()
    wc=(1-r*c.cos())/positive(1+r*r-2*r*c.cos())
    need(width<=band and width*wc+25*H*H/32*r*(1-r*r)*S/(hl2*hl2)<=band,"outer omega")
    return width.cosh()/2
def cH(lo,hi,l,h):
    return lo+(hi-lo)*aa((l+h)/2),(hi-lo)*aa((h-l)/2)
def pieces(P,kind,lo,hi):
    left=0;out=[]
    while left<GRID:
        # find a passing endpoint by bisection; then reserve 5% in width.
        low=left;high=GRID+1
        while high-low>1:
            m=(low+high)//2
            c,H=cH(lo,hi,F(left,GRID),F(m,GRID))
            try:panel(P,kind,c,H,left==0)
            except ValueError:high=m
            else:low=m
        need(low>left,"panel grid exhausted")
        end=low if low==GRID else left+max(1,(low-left)*95//100)
        l,h=F(left,GRID),F(end,GRID);c,H=cH(lo,hi,l,h)
        panel(P,kind,c,H,left==0)
        out.append((l,h));left=end
        need(len(out)<5000,"panel count limit")
    return out
def cover1(pieces_):
    curr=F(0)
    for l,h in pieces_:
        need(l==curr and l<h<=1,"gap, overlap or reversed panel");curr=h
    need(curr==1,"endpoint")
def qual(P,panels,q):
    major=A(0)
    for kind,lo,hi in ranges(P):
        ls=panels[kind];cover1(ls)
        for l,h in ls:
            c,H=cH(lo,hi,l,h);M=panel(P,kind,c,H,l==0)
            major+=8*H*M*(24+18*P["L"][2])/4**q
    return major.upper()
def phi_eta(P,d):
    M=abs(d[3]).upper().max(abs(d[1]).upper())
    need(M>0,"degenerate phi row")
    return (A(4)/(5*M*positive(P["Kbar"]**2-A(16)/25).sqrt())).asinh()
def phi_error(P,d,n):
    need(n>0 and n%8==0,"phi rule")
    return 2*(67+66*P["L"][2])/positive((phi_eta(P,d)*n).exp()-1)
def phi_n(P,d):
    tol=QPHI*P["q3"]/A("1.001")
    arg=1+2*(67+66*P["L"][2])/tol
    n=8*max(1,int((arg.log()/phi_eta(P,d)/8).upper().ceil().unique_fmpz()))
    need(phi_error(P,d,n)<=tol,"phi bound")
    return n
def box_g(P,kind,z,phi,limit,neg):
    try:
        d=coords(P["r"],P["delta"],z,kind);V,N=vector(d,P["basis"],phi)
        if not good(V,limit) or not good(N,limit):return None
        D=squares(V);S=squares(N)
        if not(D.real>0 and S.real>0):return None
        g=d[4]/(D.sqrt()*S.sqrt())
        if not finite(g) or not(g.real>=(-A(1)/2 if neg else A(0))):return None
        # P0 <= 4.84 if Re g >= -1/2, otherwise <= pi.
        P0=A("4.84") if neg else PI
        G=P0*abs(g).upper()
        Phi=PI*PI/4+2*G
        term=[]
        for j in range(3):
            term.append(P["L"][j]*(abs(N[j]).upper()*Phi+abs(d[4]*V[j]).upper()*G/positive(mag_lo(D.real))))
        return (abs(d[5]).upper()*max(x.upper() for x in term)/(2*PI)).upper()
    except (ValueError,ZeroDivisionError):return None
def edge_box(P,kind,c,H,a,b,d,e,neg):
    t=Z(real_interval(2*PI*aa(a),2*PI*aa(b)),0)
    # Parameterize EXACT boundary (not entire bounding rectangle).
    z=Z(c+5*H/4*t.real.cos(),3*H/4*t.real.sin())
    ph=Z(real_interval(2*PI*aa(d),2*PI*aa(e)),0)
    return box_g(P,kind,z,ph,A(3)/5,neg)
def split(rect,axis):
    a,b,c,d=rect
    if axis==0:
        m=(a+b)/2;return (a,m,c,d),(m,b,c,d)
    m=(c+d)/2;return (a,b,c,m),(a,b,m,d)
def adaptive(predicate,start,maxdepth=48):
    """Record a binary partition by a path of tagged axis and side."""
    work=[("",start)];out=[]
    while work:
        path,rect=work.pop()
        v=predicate(*rect)
        if v is not None:out.append((path,v));continue
        need(len(path)//2<maxdepth,"unresolved complex box")
        axis=(len(path)//2)%2
        a,b=split(rect,axis)
        work.extend([(path+str(axis)+"1",b),(path+str(axis)+"0",a)])
        need(len(out)+len(work)<500000,"complex box count")
    return out
def replay_partition(paths,start,check):
    """Validate exact recursive partition; reconstruct all boxes from paths."""
    remaining=set(paths);need(len(remaining)==len(paths),"duplicate path")
    prefixes={p[:i] for p in remaining for i in range(0,len(p)+1,2)}
    def visit(path,rect):
        if path in remaining:
            remaining.remove(path);return [check(*rect)]
        opts=[a for a in ("0","1") if path+a+"0" in prefixes or path+a+"1" in prefixes]
        need(len(opts)==1,"partition branch")
        ax=int(opts[0]);r0,r1=split(rect,ax)
        return visit(path+opts[0]+"0",r0)+visit(path+opts[0]+"1",r1)
    vals=visit("",start);need(not remaining,"extra descendant")
    need(all(v is not None for v in vals),"failed independent check")
    return vals
UNIT=(F(0),F(1),F(0),F(1))
def edge_point(P):
    s=P["shape"][0];K=P["Kbar_exact"]
    L,B,bf=make_basis(aa(s),aa(K/s),*P["frame"])
    return dict(P,L=L,basis=B,native=bf,shape=(s,K/s))
def direct_edges(P,panels):
    P=edge_point(P)
    ret={}
    for kind,lo,hi in ranges(P):
        cols=[]
        for l,h in panels[kind]:
            c,H=cH(lo,hi,l,h);neg=kind=="surface" and l==0
            pr=lambda a,b,d,e:edge_box(P,kind,c,H,a,b,d,e,neg)
            cols.append([path for path,_ in adaptive(pr,UNIT)])
        ret[kind]=cols
    return ret
def verify_edges(P,panels,edges):
    P=edge_point(P)
    need(set(edges)==set(panels),"edge keys")
    for kind,lo,hi in ranges(P):
        need(len(edges[kind])==len(panels[kind]),"edge count")
        for (l,h),paths in zip(panels[kind],edges[kind]):
            c,H=cH(lo,hi,l,h);neg=kind=="surface" and l==0
            replay_partition(paths,UNIT,lambda a,b,d,e:edge_box(P,kind,c,H,a,b,d,e,neg))
