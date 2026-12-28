"""Own certification prototype (not copied from the bundle): endpoint intervals with outward Arb rounding, formula (A)/h or (8).
Switches: trig = 'end' | 'ball' ; reg = 'polar' | 'ball' ; fb = 'pi' | '2pi' (bounds of f', G' when Re g >= 0)."""
from flint import arb,acb,ctx
from fractions import Fraction as F
from collections import Counter
ctx.prec=64
lo=lambda x:x.lower(); up=lambda x:x.upper(); ZERO=arb(0)
def mn(*v):
    m=v[0]
    for x in v[1:]: m=x if x<m else m
    return m
def mx(*v):
    m=v[0]
    for x in v[1:]: m=x if x>m else m
    return m
class I:                                        # real interval, exact endpoints
    __slots__="a","b"
    def __init__(s,a,b): s.a,s.b=a,b
    def __add__(s,o): return I(lo(s.a+o.a),up(s.b+o.b))
    def __sub__(s,o): return I(lo(s.a-o.b),up(s.b-o.a))
    def __mul__(s,o):
        p=[x*y for x in (s.a,s.b) for y in (o.a,o.b)]; return I(mn(*map(lo,p)),mx(*map(up,p)))
    def sq(s):
        p=(s.a*s.a,s.b*s.b); return I(ZERO if s.a<=0 and s.b>=0 else mn(*map(lo,p)),mx(*map(up,p)))
    def mag(s): return mx(abs(s.a),abs(s.b))
def ir(x): return I(lo(x),up(x))
def hull(*v): return I(mn(*[x.a for x in v]),mx(*[x.b for x in v]))
class Z:                                        # complex rectangle
    __slots__="r","i"
    def __init__(s,r,i): s.r,s.i=r,i
    def __add__(s,o): return Z(s.r+o.r,s.i+o.i)
    def __sub__(s,o): return Z(s.r-o.r,s.i-o.i)
    def __mul__(s,o):
        if isinstance(o,I): return Z(s.r*o,s.i*o)
        return Z(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
    def sq(s): t=s.r*s.i; return Z(s.r.sq()-s.i.sq(),t+t)
    def mag(s): x,y=s.r.mag(),s.i.mag(); return up((x*x+y*y).sqrt())
def sinr(a,b):                                  # range of sin on [a,b], a,b exact
    r=hull(ir(a.sin()),ir(b.sin())); h=arb.pi()/2
    for k in range(-3,6):
        e=h*(2*k+1)
        if not (b<e or a>e): r=hull(r,I(arb((-1)**k),arb((-1)**k)))
    return r
def csin(P,k=1,quarter=False,mode="end"):       # sin(k P + quarter*pi/2) on the rectangle P=(a,b,e)
    a,b,e=P
    if mode=="ball":
        x=(a+(b-a)*(arb(1)/2+arb(0,arb(1)/2)))*k; z=acb(x,arb(0,up(e*k))); w=z.cos() if quarter else z.sin(); return Z(ir(w.real),ir(w.imag))
    q=arb.pi()/2 if quarter else ZERO; A,B=lo(a*k+q),up(b*k+q); s=sinr(A,B); q2=arb.pi()/2; c=sinr(lo(A+q2),up(B+q2)); E=up(e*k); ch=I(arb(1),up(E.cosh())); m=up(E.sinh()); return Z(s*ch,c*I(-m,m))
def node(c,y,z):                                # c, y, z arb
    qx,qy=((1+c)/2).sqrt(),((1-c)/2).sqrt(); return dict(c=ir(c),h=2*qx*qy,qx=ir(qx),qy=ir(qy),Y=ir(y*y),Yi=ir(1/(y*y)),Z=ir(z*z),Zi=ir(1/(z*z)),ch=c/(2*qx*qy))
def bound(N,P,Fi,form="A",trig="end",reg="polar",fb="pi"):
    s=csin(P,1,False,trig); cp=csin(P,1,True,trig); s2=csin(P,2,False,trig); c2=csin(P,2,True,trig); sf=csin(Fi,1,False,trig); cf=csin(Fi,1,True,trig); qx,qy=N["qx"],N["qy"]
    v1,v2,u1,u2=cp*cf,cp*sf,s2*cf,s2*sf; m=lambda t,k:t*k
    nx=Z(I(ZERO,ZERO),I(ZERO,ZERO))-s*qx-v1*qy; ny=v1*qx-s*qy; xx=c2*qx-u1*qy; xy=c2*qy+u1*qx
    A=nx.sq()+ny.sq()*N["Y"]+v2.sq()*N["Z"]; B=xx.sq()+xy.sq()*N["Yi"]+u2.sq()*N["Zi"]; a0,b0=A.r.a,B.r.a
    if not a0>0: return None,"A"
    if not b0>0: return None,"B"
    ia,ib=up(1/a0),up(1/b0); sm=s.mag(); gg=up(sm*(ia*ib).sqrt())
    if reg=="polar":
        t=up((up((A.i.mag()*ia)).atan()+up((B.i.mag()*ib)).atan())/2); x,w=s.r.a,s.i.mag()
        low=lo(x*t.cos()-w*t.sin()) if x>=0 else -sm
        rg=ZERO if low>=0 else lo(low*(ia*ib).sqrt())
    else:
        f=lambda V:acb(arb(V.r.a).union(V.r.b),arb(V.i.a).union(V.i.b)); g=f(s)/(f(A).sqrt()*f(B).sqrt())
        if not g.is_finite(): return None,"g"
        rg=lo(g.real); gg=up(abs(g))
    if not rg>-arb(1)/2: return None,"g"
    k=1 if (fb=="pi" and rg>=0) else 2; pi=arb.pi(); G=k*pi*gg; Gp=k*pi if k==1 else 4*pi; f=pi*pi/4+k*pi*gg; pm=up(sm*sm*ia); M=(xx*qx+xy*qy*N["Yi"]).mag()
    if form=="A":
        wa=up((nx*ny*N["Y"]).mag()*ia); X=(xx*xy).mag(); wb=up(X*ib); D=(xx*qy+xy*qx).mag(); dot=Gp*gg
        r=(dot+G)*M*(wa+wb)+pm*(2*G+dot)*wa+gg*gg*dot*X+(G+f)*D; r=r/N["h"]
    else:
        al=N["ch"]; T=lambda a,b:up(abs(a)+abs(b)); H=arb(1)/2; Y=N["Y"].b
        ch=ir(al); hf=I(H,H); da=((s.sq()-v1.sq())*hf+s*v1*ch)*N["Y"]; db=(u1.sq()-c2.sq())*hf+c2*u1*ch; dm=u1*ch*hf-c2*hf     # direction 2(-Dc+(c/h)Dw) = -2 * ...
        da,db,dm=[2*V.mag() for V in ((v1.sq()-s.sq())*hf*N["Y"]+s*v1*N["Y"]*ch,(c2.sq()-u1.sq())*hf+c2*u1*ch,c2*hf+u1*ch*hf)]
        dg=gg*(da*ia+db*ib)/2; r=dm*(G+f)+M*(Gp+k*pi)*dg+pm*da*ia*G+pm*Gp*dg
    return up(r*s2.mag()/pi),k
ORDER=(12,16,20,24,28,32)
def rect(l,r,b,t):                              # the two complex boxes of a normalized cell
    pi=arb.pi(); q=lambda x:arb(x.numerator)/x.denominator; m,w,n,h=(l+r)/2,(r-l)/2,(b+t)/2,(t-b)/2; e=F(5,4)
    P=lambda k:(lo(q(m-k*w)*pi/2),up(q(m+k*w)*pi/2)); T=lambda k:(lo(q(n-k*h)*pi),up(q(n+k*h)*pi)); o=F(1)
    return ((*P(e),up(q(w)*pi*3/8)),(*T(o),ZERO)),((*P(o),ZERO),(*T(e),up(q(h)*pi*3/4)))
def count(p,n=8,target=16,orders=ORDER,choose="long",**kw):
    c,y,z=[arb(F(v).numerator)/F(v).denominator for v in p]; N=node(c,y,z); todo=[(F(i,n),F(i+1,n),F(j,n),F(j+1,n),0) for i in range(n) for j in range(n)]; L=ev=0; why=Counter(); ms=Counter(); half=Counter(); leaves=[]
    while todo:
        l,r,b,t,d=todo.pop(); R=[bound(N,*x,**kw) for x in rect(l,r,b,t)]; m=None
        if R[0][0] is not None and R[1][0] is not None:
            s=R[0][0]+R[1][0]; m=next((m for m in orders if 4*arb.pi()**2*s/arb(4)**m<=arb(2)**-target),None)
            if m: L+=1; ev+=m*m; ms[m]+=1; half[(R[0][1],R[1][1])]+=1; leaves.append((l,r,b,t,m,R[0][0],R[1][0])); continue
            why["degree"]+=1
        else: why["+".join(str(x[1]) for x in R if x[0] is None)]+=1
        if r-l>=t-b: q=(l+r)/2; todo+=[(l,q,b,t,d+1),(q,r,b,t,d+1)]
        else: q=(b+t)/2; todo+=[(l,r,b,q,d+1),(l,r,q,t,d+1)]
        if L+len(todo)>70000: return "over"
    return L,ev,dict(ms),dict(why),leaves
