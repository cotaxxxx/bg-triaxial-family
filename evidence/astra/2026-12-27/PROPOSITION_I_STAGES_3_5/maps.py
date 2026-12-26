"""Certified common coordinates, actual ragged counts, no evaluation of W."""
import counts as C
from geometry import A, PI, aa, positive, need, real_interval
from fractions import Fraction as F
from functools import lru_cache
from multiprocessing import Pool
FIXED=(F(7,4),F(5,2))
EXPECTED={128:41780669,32:25830192,16:20732885}
def ai(x):
    return real_interval(aa(F(x.a)),aa(F(x.b)))
def atanh_i(x):return C.ln((1+x)/(1-x))/2
# Fixed rational bounds depend only on the map group and epsilon.
@lru_cache(None)
def bounds_i(gi,den):
    g=C.GROUPS[gi];eps=F(1,den);a=C.ln(C.I(g['a1']))
    k=C.ln(C.I(7))/2;w=C.width(eps,g['M2']);v=C.width(eps,g['M2t'])
    return dict(A=(C.I(0)-a,a),G=(k,atanh_i(C.I(1-16*w))),
        K=(C.I(0)-k,k),T=(a,atanh_i(C.I(1-16*v))),
        L=(C.I(0)-C.atan(g['T'],C.I),C.atan(g['T'],C.I)),w=w,v=v)
@lru_cache(None)
def spec(gi,den,axis):
    B=bounds_i(gi,den);lo,hi=B[axis];c=(lo+hi)/2;H=(hi-lo)/2
    Y=C.YFIX[gi][{'A':0,'K':1,'G':1,'L':2,'T':3}[axis]]
    return c,H,Y,C.k6(H,C.I(Y),C.I)
@lru_cache(None)
def nodes(gi,den,axis,n):
    """Decreasing Chebyshev roots; signed axis coordinate before tanh."""
    c,H,Y,L=spec(gi,den,axis)
    ps=C.k6_nodes(n,H,C.I(Y),L)
    xs=ps+([C.I(0)] if n%2 else [])+[0-v for v in reversed(ps)]
    need(len(xs)==n,'node count')
    return tuple(ai(c+v) for v in xs)
@lru_cache(None)
def znodes(n):
    return tuple(ai(C.cospi(F(2*j+1,2*n))) for j in range(n))
@lru_cache(None)
def arb_spec(gi,den,axis):
    c,H,Y,L=spec(gi,den,axis);lr,k0,kp=L
    return ai(c),ai(H),aa(Y),ai(lr),ai(k0),ai(C.PI/(2*C.agm(C.I(1),kp)))
def forward(gi,den,axis,X):
    """Arb ball; endpoints use exact endpoint formula, interior Fourier series with geometric tail."""
    c,H,Y,lr,k0,Kh=arb_spec(gi,den,axis)
    if X==A(1):return c+H
    if X==A(-1):return c-H
    if X==A(0):return c
    need(X.lower()>-1 and X.upper()<1,'mapped point strictly interior')
    theta=X.asin();q=(-4*lr).exp();p=(-2*lr).exp();q2=q;v=A(0)
    for m in range(400):
        a=p/positive(1-q2);v+=a*((2*m+1)*theta).sin()
        p*=q;q2*=q*q
        if a.upper()<A(1)/2**105:break
    # a of last included term bounds all subsequent terms by powers of q.
    tail=a.upper()/positive(1-q)
    z=(2*PI/(k0*Kh))*(v+A(0,tail.upper()))
    need(z.lower()>-1 and z.upper()<1,'inverse tanh branch')
    return c+4*Y/PI*z.atanh()
def inverse(gi,den,axis,target):
    """Bisection of monotone real map; no unsupported inverse approximation."""
    c,H,*_=arb_spec(gi,den,axis)
    need(target>c-H and target<c+H,'target outside chart')
    l,h=F(-1),F(1)
    for i in range(70):
        if h-l<=F(1,2**48):return real_interval(aa(l),aa(h))
        m=(l+h)/2;z=forward(gi,den,axis,aa(m))
        if z<target:l=m
        elif z>target:h=m
        else:
            # Ambiguous midpoint: certify neighboring endpoints, never narrow on a midpoint alone.
            dl=(h-l)/4
            a,b=m-dl,m+dl
            u,v=forward(gi,den,axis,aa(a)),forward(gi,den,axis,aa(b))
            need(u<target<v,'inverse inconclusive')
            l,h=a,b
    raise ValueError('inverse iterations')
def group(t):return int(t>F(9,4))
def fixed_plan(den):
    need(FIXED not in [(F(1),F(1)),(F(1),F(6)),(F(16,5),F(1)),(F(16,5),F(9,4)),(F(16,5),F(6)),(F(2),F(3))],'registered shape')
    gi=group(FIXED[1]);g=C.GROUPS[gi];eps=F(1,den)
    nt,ns,ss,ts=C.shape_nodes(g,eps,[])
    # Independently exclude equality to any shape node for both shape axes.
    need(all(not (x.a<=C.I(FIXED[0]).b and x.b>=C.I(FIXED[0]).a) for x in ss),'fixed s in mesh')
    need(all(not (x.a<=C.I(FIXED[1]).b and x.b>=C.I(FIXED[1]).a) for x in ts),'fixed t in mesh')
    r=C.point_job((gi,eps,C.I(FIXED[0]),C.I(FIXED[1]),C.leb(nt[0])*C.leb(ns[0]),False))
    return gi,r[-1],r[1],r[4]
def production_plan(den,tick):
    """All actual counts; no numerical physics points, only metadata for mock."""
    C.global_check();eps=F(1,den);out=[];total=0
    for gi,g in enumerate(C.GROUPS):
        nt,ns,ss,ts=C.shape_nodes(g,eps,[]);L0=C.leb(nt[0])*C.leb(ns[0]);rows=[]
        for s in ss:
            col=[]
            for t in ts:
                tick();r=C.point_job((gi,eps,s,t,L0,False));col.append(r[-1]);total+=sum(r[1].values())
            rows.append(col)
        out.append(dict(gi=gi,ns=ns[0],nt=nt[0],rows=rows))
    need(total==EXPECTED[den],'production count');return out
def shape_box_images(gi):
    """P's 32 physical parents; outward Arb images of their endpoints in common X."""
    g=C.GROUPS[gi]
    def image(q,lo,hi):
        if q==lo:return A(-1)
        if q==hi:return A(1)
        return 2*(aa(q).log()-aa(lo).log())/(aa(hi).log()-aa(lo).log())-1
    ss=[F(1)+F(11*j,20) for j in range(5)];ts=[F(1)+F(5*j,8) for j in range(9)]
    for i in range(4):
        for j in range(8):
            if ts[j]<g['t'][0] or ts[j+1]>g['t'][1]:continue
            yield i,j,[(image(ss[i],ss[0],ss[-1]),image(ss[i+1],ss[0],ss[-1])),
                (image(ts[j],*g['t']),image(ts[j+1],*g['t']))]
