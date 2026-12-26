"""Prepare certified tables, same-node Arb, compare native, and prove errors."""
from geometry import *
from cert import *
from points import point
from fractions import Fraction as F
def make_panels(P):
    return {k:pieces(P,k,a,b) for k,a,b in ranges(P)}
def enc_panels(p):return {k:[[str(a),str(b)] for a,b in v] for k,v in p.items()}
def dec_panels(p):return {k:[(F(a),F(b)) for a,b in v] for k,v in p.items()}
def degree(P,panels):
    for q in (14,16,18):
        if qual(P,panels,q)<=QCHI*P["q3"]:return q
    raise ValueError("chi degree 18 cannot certify")
def prepare(P,panels,q):
    allrows=[];tbl={"id":P["id"],"q":q,"basis":hexrow(P["native"]),"rows":[]}
    tdict={};weight_sum=A(0);phierr=A(0);mom=A(0);mom_err=A(0);we=A(0)
    for kind,lo,hi in ranges(P):
        cover1(panels[kind])
        for l,h in panels[kind]:
            c,H=cH(lo,hi,l,h);W=panel(P,kind,c,H,l==0)
            we+=8*H*W/4**q
            if kind!="surface":
                if kind=="inner":
                    # with angular weight, p*tanh(tau)/(2r): |tanh| <= 1
                    B=A(6)/5/(2*P["r"])
                else:
                    r=P["r"];x0=(abs(c)-5*H/4).max(A(0));cx=x0.cos();vv=3*H/4
                    lower=positive(1+r*r-2*r*(cx*vv.cosh()).max(cx))
                    B=A(6)/5*W/lower
                mom_err+=8*H*B/4**q
            for z,wt in gauss(q):
                v=c+H*z;d=coords(P["r"],P["delta"],v,kind)
                w=d[5]*H*wt;positive(w)
                n=phi_n(P,d)
                angle=[rounded(x,A(1)) for x in d[:4]]+[rounded(d[4],relative=True)]
                weight=rounded(w,relative=True)
                if str(n) not in tdict:tdict[str(n)]=hexrow(trig(n)[1])
                tbl["rows"].append(dict(kind=kind,angle=hexrow(angle),weight=weight.hex(),n=n))
                allrows.append((d,w,n))
                weight_sum+=w;phierr+=w*phi_error(P,d,n)
                if kind!="surface":
                    r=P["r"];δ=P["delta"]
                    h2=δ**2*v.cosh()**2 if kind=="inner" else 1+r*r-2*r*v.cos()
                    mom+=w*d[4]/positive(h2)
    need((weight_sum+radius(we)).contains(A(1)),"weight integral")
    need(weight_sum<=A("1.001"),"weight sum")
    if not P["surface"]:need((mom+radius(mom_err)).contains(A(1)),"k/h^3")
    need(phierr<=QPHI*P["q3"],"phi error")
    return tbl,tdict,allrows,weight_sum,phierr.upper(),mom,mom_err.upper(),we.upper()
def round_error(P,table):
    n=max(r["n"] for r in table["rows"]);m=n//8+3+len(table["rows"])
    need(m<=4000,"addition depth")
    K=P["L"][2]
    # K1 includes Horner and truncation constants (§3). Final L is Arb.
    eta=U*(18*K*K+4750*K+3500)
    err=A("1.001")*(eta+A("1.01")*(m+5)*U*(A("2.47")+2*K))+A(1)/2**900
    need(err<=HALF*P["q3"]/8,"rounding frame")
    return err.upper(),m
def same_nodes(P,rows,tick):
    total=[A(0)]*3
    for d,w,n in rows:
        tick();a=[A(0)]*3
        # Use trig balls before binary64 conversion.
        vals=trig(n)[0];x,y,b,c,p,_=d
        # avoid recomputing trig in every Arb node, but use exact original formulas
        for k in range(n):
            co=vals[k];si=vals[n+k];B=P["basis"]
            V=[b*B[j]+c*(co*B[3+j]+si*B[6+j]) for j in range(3)]
            N=[x*B[9+j]+y*(co*B[12+j]+si*B[15+j]) for j in range(3)]
            D=positive(squares(V));S=positive(squares(N));g=p/(D*S).sqrt()
            F0,P0=functions(g);G=g*P0;Phi=G-F0
            for j in range(3):a[j]+=N[j]*Phi-p*G*V[j]/D
        for j in range(3):total[j]+=w*a[j]/n
    return [total[j]*P["L"][j] for j in range(3)]
def pack(x):
    """Portable exact dyadic outward endpoints on a 2^-90 grid."""
    lo=int((x.lower()*2**90).floor().unique_fmpz());hi=int((x.upper()*2**90).ceil().unique_fmpz())
    return [lo,hi]
def unpack(x):
    return real_interval(aa(F(x[0],2**90)),aa(F(x[1],2**90)))
def from_native(P,raw):
    return [P["L"][j]*af(float.fromhex(raw[j])) for j in range(3)]
