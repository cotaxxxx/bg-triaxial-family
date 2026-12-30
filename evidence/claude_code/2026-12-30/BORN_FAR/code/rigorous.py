"""Rigorous (Arb) certificates.
 JP p1 p2 n dir : with p-1 geometric (n slices): G2(p)=-J'(p)-3 log2/p^2 lower bound on [p1,p2]  (G2<=Phi')
 PHI p nU nT    : encloses Phi(p)=3V f(1;p)/A for 1<p<2 by corner sums
 CUBE n         : d/dz (z^2 3V f) > 0 for the cube on [1,4]"""
import sys
from fractions import Fraction
from flint import arb, acb, ctx, fmpq
ctx.prec=80
Q=lambda s: arb(fmpq(Fraction(s).numerator,Fraction(s).denominator))
hull=lambda a,b:a.union(b)
E1=(-arb(1)).exp()
def xlogx(lo,hi):
    g=lambda y: arb(0) if y.is_zero() else -y*y.log()
    r=hull(g(lo),g(hi))
    return r if (hi<E1 or lo>E1) else hull(r,E1)
def Sf(u,p):
    if u.is_zero(): return arb(0)
    if (u-1).is_zero(): return arb(1)
    return (p/2*u.log()).exp()
powc=lambda x,a: arb(0) if x.is_zero() else (a*x.log()).exp()
def cells(n,lo=1e-6):
    r=lo**(1.0/n); L=[0.5]
    while len(L)<n: L.append(L[-1]*r)
    L=L[::-1]; return [0.0]+L+[1-x for x in L[:-1]][::-1]+[1.0]
qf=lambda S,a: a if S.is_zero() else (1-powc(1-S,a))/S
def JPupper(p1,p2,us):
    """upper bound of J'(p)=E T, T=2/(1+v)*(1/q)*( a l v/(1-S) - (-v log v/a)/(S p^2) ), l=-log R, p in [p1,p2]"""
    a1,a2=1-1/p1,1-1/p2; P=hull(p1,p2); AA=hull(a1,a2); tot=arb(0)
    def mf(u,p):
        if (u-1).is_zero(): return 1/p
        l=-u.log()/2; return l/(1-(-p*l).exp())
    for i in range(len(us)-1):
        u1,u2=arb(us[i]),arb(us[i+1]); d=u2-u1; Slo,Shi=Sf(u1,p2),Sf(u2,p1)
        if i==0:   # T<=2 l/(1-S) because q>=a, v<=1
            tot+=u2*(1-u2.log())/(1-Shi); continue
        vlo,vhi=powc(1-Shi,a2),powc(1-Slo,a1); v=hull(vlo,vhi)
        q=hull(qf(Slo,a1),qf(Shi,a2)); m=hull(mf(u2,p2),mf(u1,p1))
        tot+=d*(2/(1+v)/q*(AA*m*v-xlogx(vlo,vhi)/AA/(hull(Slo,Shi)*P*P))).upper()
    return tot
def runJP(p1,p2,n):
    p1,p2=Fraction(p1),Fraction(p2); r=(float(p2-1)/float(p1-1))**(1/n); us=cells(200)
    pts=[p1]+[1+Fraction((float(p1)-1)*r**k) for k in range(1,n)]+[p2]; worst=1e9
    for x,y in zip(pts,pts[1:]):
        X,Y=Q(x),Q(y); g=-JPupper(X,Y,us)-3*arb(2).log()/X**2; worst=min(worst,float(g.lower()))
    print(f"JP: G2 >= {worst:.4f} on [{float(p1)},{float(p2)}], slices {n}")
def runPhi(p,nU,nT):
    p=Q(p); us=cells(nU); a=1-1/p; n=len(us)
    Jf=lambda u:((1+powc(1-Sf(u,p),a))/qf(Sf(u,p),a)).log()          # decreasing in U
    vals=[Jf(arb(u)) for u in us]; dU=[arb(us[i+1])-us[i] for i in range(n-1)]
    Jhi=p/2+sum((dU[i]*vals[i] for i in range(n-1)),arb(0)); Jlo=p/2+sum((dU[i]*vals[i+1] for i in range(n-1)),arb(0))
    N2=[]                                                             # N^-2 decreasing in theta for p<2
    for j in range(nT+1):
        t=arb.pi()*j/(4*nT)
        N=arb(1) if j==0 else (arb(2)**(1/p-arb(1)/2) if j==nT else t.cos()*(1+(p*t.tan().log()).exp())**(1/p)); N2.append(N**-2)
    w=[powc(1-Sf(arb(u),p),1/p) for u in us]
    def H(u,m,w): r=u*m; return ((r+(1+w)**2)/(r+(1-w)**2)).log()     # decreasing in U, increasing in theta
    hi=[];lo=[]
    for j in range(nT+1):
        h=[None]+[H(arb(us[i]),N2[j],w[i]) for i in range(1,n)]; u1=arb(us[1])
        lo.append(sum((dU[i]*h[i+1] for i in range(n-1)),arb(0)))
        hi.append(u1*(arb(8).log()+1-u1.log())+sum((dU[i]*h[i] for i in range(1,n-1)),arb(0)))
    def ext(x,up):   # weights W_j in [N2_{j+1},N2_j], x increasing: threshold rule
        best=None
        for k in range(nT+1):
            W=[N2[j] if (j>=k)==up else N2[j+1] for j in range(nT)]
            r=sum((W[j]*x[j] for j in range(nT)),arb(0))/sum(W,arb(0)); best=r if best is None else (best.max(r) if up else best.min(r))
        return best
    L=arb(3)/2*ext(lo[:-1],False)-Jhi; R=arb(3)/2*ext(hi[1:],True)-Jlo
    print("PHI(%s) in [%.5f, %.5f]"%(sys.argv[2],float(L.lower()),float(R.upper())))
def runCube(n):
    nan=acb(float('nan'))
    def integ(fn):
        r=acb.integral(fn,0,1); assert r.imag.contains(0); return r.real
    def b2(y,c,an): 
        s=y*y+c*c; return s if (not an or s.real>0) else None
    def I(c):  # int_{[-1,1]^2} log(x^2+y^2+c^2)
        def g(y,an):
            s=b2(y,c,an)
            if s is None: return nan
            b=s.sqrt(); return (1+s).log()-2+2*b*(1/b).atan()
        return 4*integ(g)
    def H(c):  # int 1/(x^2+y^2+c^2)
        def g(y,an):
            s=b2(y,c,an)
            if s is None: return nan
            b=s.sqrt(); return (1/b).atan()/b
        return 4*integ(g)
    r=Fraction(1,n); pts=[Fraction(1)+Fraction(j,n)*Fraction(1,1) for j in range(3*n+1)]
    worst=1e9; I_={};H_={}
    def Ic(c): 
        if c not in I_: I_[c]=I(Q(c))
        return I_[c]
    def Hc(c):
        if c not in H_: H_[c]=H(Q(c))
        return H_[c]
    for x,y in zip(pts,pts[1:]):
        X,Y=Q(x),Q(y); c1,c2=x-1,y-1; C2=Q(c2)
        Jhi=arb(2)*arb.pi()*C2*(1+2/C2**2).log() if c2<=Fraction(1,4) else None
        if c1>0:
            t=2*C2*Hc(c1); Jhi=t if Jhi is None else Jhi.min(t)
        Jlo=2*(X+1)*Hc(y+1)
        X1=8*Y**2/(Y**2-1)-16*Y*(1/Y).atanh()
        g=X1+3*X*(Ic(x+1)-Ic(y-1))+arb(3)/2*(X**2*Jlo-Y**2*Jhi)
        worst=min(worst,float(g.lower()))
    print(f"CUBE: d/dz(z^2*3V f) >= {worst:.4f} on [1,4], step 1/{n}")
if __name__=="__main__":
    c=sys.argv[1]
    if c=="JP": runJP(sys.argv[2],sys.argv[3],int(sys.argv[4]))
    if c=="PHI": runPhi(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
    if c=="CUBE": runCube(int(sys.argv[2]))
