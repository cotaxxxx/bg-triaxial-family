# rough count of angular pieces under the design's section 3.3 rules (non-rigorous interval arithmetic, no outward rounding, no integration)
from math import *
from concurrent.futures import ProcessPoolExecutor
class C:                                             # complex rectangle
    __slots__="a","b","c","d"
    def __init__(s,a,b,c=0.,d=0.): s.a,s.b,s.c,s.d=a,b,c,d
    def __add__(s,o): o=o if isinstance(o,C) else C(o,o); return C(s.a+o.a,s.b+o.b,s.c+o.c,s.d+o.d)
    __radd__=__add__
    def __mul__(s,o):
        if not isinstance(o,C): return C(*(sorted((s.a*o,s.b*o))+sorted((s.c*o,s.d*o))))
        r=[m(p*q for p in (s.a,s.b) for q in (o.a,o.b)) for m in (min,max)]; i=[m(p*q for p in (s.c,s.d) for q in (o.c,o.d)) for m in (min,max)]
        x=[m(p*q for p in (s.a,s.b) for q in (o.c,o.d)) for m in (min,max)]; y=[m(p*q for p in (s.c,s.d) for q in (o.a,o.b)) for m in (min,max)]
        return C(r[0]-i[1],r[1]-i[0],x[0]+y[0],x[1]+y[1])
    __rmul__=__mul__
    def sq(s):
        f=lambda a,b:(0. if a<=0<=b else min(a*a,b*b),max(a*a,b*b)); r=f(s.a,s.b); i=f(s.c,s.d); x=[2*p*q for p in (s.a,s.b) for q in (s.c,s.d)]
        return C(r[0]-i[1],r[1]-i[0],min(x),max(x))
    def up(s): return hypot(max(-s.a,s.b),max(-s.c,s.d))
def rsin(a,b):
    lo,hi=min(sin(a),sin(b)),max(sin(a),sin(b))
    if ceil((a-pi/2)/(2*pi))*2*pi+pi/2<=b: hi=1.
    if ceil((a+pi/2)/(2*pi))*2*pi-pi/2<=b: lo=-1.
    return lo,hi
def csin(a,b,e):                                     # sin on [a,b]+i[-e,e]
    lo,hi=rsin(a,b); l2,h2=rsin(a+pi/2,b+pi/2); ch,sh=cosh(e),sinh(e); m=max(abs(l2),abs(h2))*sh
    return C(min(lo,lo*ch),max(hi,hi*ch),-m,m)
def test(c,y,z,p0,p1,f0,f1,dirn):
    if dirn: m,r=(p0+p1)/2,(p1-p0)/2; P=(m-1.25*r,m+1.25*r,.75*r); F=(f0,f1,0.)
    else: m,r=(f0+f1)/2,(f1-f0)/2; F=(m-1.25*r,m+1.25*r,.75*r); P=(p0,p1,0.)
    sn=lambda t,k=1,s=0.: csin(k*t[0]+s,k*t[1]+s,k*t[2]); h=sqrt(1-c*c); d=1/y**2-1
    s=sn(P); cp=sn(P,1,pi/2); s2=sn(P,2); c2=sn(P,2,pi/2); sf=sn(F); cf=sn(F,1,pi/2); v0,v1,v2=s*-1,cp*cf,cp*sf; u0,u1,u2=c2,s2*cf,s2*sf
    # quadratic forms by completed squares in the body axes (tightest simple form)
    q=.5*atan2(h,c); cb,sb=cos(q),sin(q); nx,ny=v0*cb+v1*-sb,v0*sb+v1*cb; xx,xy=u0*cb+u1*-sb,u0*sb+u1*cb
    K2=lambda p,r:(p.sq()*(1-c)+r.sq()*(1+c))*d+(p*r)*(2*d*h)
    A=v0.sq()+v1.sq()+v2.sq()*(z*z)+K2(v0,v1)*(-y*y/2); B=u0.sq()+u1.sq()+u2.sq()*(1/z**2)+K2(u0,u1)*.5
    if A.a<=0 or B.a<=0: return None
    iA,iB=A.a,B.a; t=.5*(atan(max(-A.c,A.d)/iA)+atan(max(-B.c,B.d)/iB)); lo=min(x*cos(t)-abs(w)*sin(t) for x in (s.a,s.b) for w in (s.c,s.d))
    if lo<0 and lo/sqrt(iA*iB)<=-.5: return None
    g=s.up()/sqrt(iA*iB); Pm=s.up()**2/iA; M=(xx*cb+xy*(sb/y**2)).up(); G=2*pi*g; f=pi*pi/4+2*pi*g; Gp=4*pi; Ph=G+f; Pp=Gp+2*pi
    def dF(a,b,m): dg=g/2*(a/iA+b/iB); return m*Ph+M*Pp*dg+Pm*a/iA*G+Pm*Gp*dg
    U=dF(y*y/2*(v0.sq()+v1.sq()*-1).up(),.5*(u1.sq()+u0.sq()*-1).up(),u0.up()/2); V=dF(y*y*(v0*v1).up(),(u0*u1).up(),u1.up()/2)
    return (2*U+2*abs(c)/h*V)*s2.up()/pi
def count(a,bits=22):
    c,y,z=a; st=[(i*pi/16,(i+1)*pi/16,j*pi/8,(j+1)*pi/8) for i in range(8) for j in range(8)]; n=ev=0; hist={}
    while st:
        p0,p1,f0,f1=st.pop(); m1=test(c,y,z,p0,p1,f0,f1,1); m2=test(c,y,z,p0,p1,f0,f1,0)
        if m1 is not None and m2 is not None:
            m=next((m for m in (20,24,28,32) if 8*(m1+m2)*4.**-m<=2.**-bits/(pi*pi/2)),None)
            if m: n+=1; ev+=m*m; hist[m]=hist.get(m,0)+1; continue
        if (p1-p0)*2>=(f1-f0): q=(p0+p1)/2; st+=[(p0,q,f0,f1),(q,p1,f0,f1)]
        else: q=(f0+f1)/2; st+=[(p0,p1,f0,q),(p0,p1,q,f1)]
        if len(st)+n>40000: return a,"over",n,hist
    return a,n,ev,hist
if __name__=="__main__":
    e=cos(pi/112); J=[(c,y,z) for y,z in ((.3125,6.),(.3125,1.),(.56,2.45)) for c in (e,.3,-e)]
    with ProcessPoolExecutor(4) as x:
        for r in x.map(count,J): print("c %.4f y %.4f z %.2f"%r[0],"pieces",r[1],"evals",r[2],r[3])
