"""Rigorous (Arb ball arithmetic) certificates for K_p, x0=(0,0,1).  Phi(p)=3V f(0)/A.
usage: rigorous.py G p1 p2 dp ncell   -> certifies G(p)<0 on [p1,p2] (G >= Phi')
       rigorous.py PHI p nU nT        -> encloses Phi(p) by corner sums
All corner monotonicities used are listed in ANSWER.md."""
import sys
from fractions import Fraction
from flint import arb, ctx, fmpq
ctx.prec=80
Q=lambda s: arb(fmpq(Fraction(s).numerator,Fraction(s).denominator))
def hull(a,b): return a.union(b)
E1=(-arb(1)).exp()
def xlogx(lo,hi):
    """enclosure of -y log y on [lo,hi] subset [0,1]"""
    g=lambda y: arb(0) if y.is_zero() else -y*y.log()
    r=hull(g(lo),g(hi))
    if not (hi<E1 or lo>E1): r=hull(r,E1)
    return r
def Sf(u,p):  # u^{p/2}
    if u.is_zero(): return arb(0)
    if (u-1).is_zero(): return arb(1)
    return (p/2*u.log()).exp()
def powc(x,a):
    return arb(0) if x.is_zero() else (a*x.log()).exp()
def cells(n):
    """U-cells: geometric toward 0 and toward 1 (exact doubles)"""
    r=0.93 if n<=160 else (1e-6)**(1.0/n); L=[0.5]
    while len(L)<n: L.append(L[-1]*r)
    L=L[::-1]; Rr=[1-x for x in L[:-1]][::-1]
    return [0.0]+L+Rr+[1.0]
def Gupper(p1,p2,us):
    a1=1-1/p1; a2=1-1/p2; P=hull(p1,p2); AA=hull(a1,a2); tot=arb(0)
    n=len(us)-1
    for i in range(n):
        u1,u2=arb(us[i]),arb(us[i+1]); d=u2-u1; first=(i==0); last=(i==n-1)
        Slo,Shi=Sf(u1,p2),Sf(u2,p1)
        clo,chi=1-Shi,1-Slo
        wlo,whi=powc(clo,1/p1),powc(chi,1/p2)
        # w_p = -w log w/p + w k/p , k = l/(exp(p l)-1), l=-log R
        def kf(u,p):
            if u.is_zero(): return arb(0)
            if (u-1).is_zero(): return 1/p
            l=-u.log()/2; return l/((p*l).exp()-1)
        k=hull(kf(u1,p2),kf(u2,p1))
        wp=xlogx(wlo,whi)/P+hull(wlo,whi)*k/P
        if first:
            # H_w<=2+U^(-1/2); second term T>=0 because -log R >= 1/(p(p-1))
            assert -u2.log()/2 > 1/(p1*(p1-1))
            tot+=arb(3)/2*wp.abs_upper()*(2*u2+2*u2.sqrt()); continue
        olo,ohi=1-whi,1-wlo
        # 2o/(u+o^2)
        o=hull(olo,ohi); U=hull(u1,u2)
        z=(2*ohi/(u1+olo**2)).min(1/u1.sqrt())
        Hw=(2/(1+wlo)).max(arb(0))+z
        # T = 2/(1+v)*(1/q)*( a*m*v - (-v log v/a)/(S p^2) ), m=l/(1-S)
        vlo,vhi=powc(clo,a2),powc(chi,a1); v=hull(vlo,vhi)
        def qf(S,a): return (1-powc(1-S,a))/S
        q=hull(qf(Slo,a1),qf(Shi,a2))
        def mf(u,p):
            if (u-1).is_zero(): return 1/p
            l=-u.log()/2; return l/(1-(-p*l).exp())
        m=hull(mf(u2,p2),mf(u1,p1))
        lam=hull(vlo*0,vlo*0)
        T=2/(1+v)/q*(AA*m*v-xlogx(vlo,vhi)/AA/(hull(Slo,Shi)*P*P))
        tot+=d*(arb(3)/2*Hw*wp-T).upper()
    return tot
def runG(p1,p2,dp,n):
    us=cells(n); a=Fraction(p1); D=Fraction(dp); b=Fraction(p2); worst=None
    while a<b:
        c=min(a+D,b); g=Gupper(Q(a),Q(c),us); ok=bool(g<0)
        if worst is None or float(g.upper())>worst[0]: worst=(float(g.upper()),float(a))
        if not ok: print("FAIL",float(a),g); return
        a=c
    print(f"G<0 certified on [{p1},{p2}], dp={dp}, cells={len(us)-1}, largest upper bound {worst[0]:.4f} at p={worst[1]}")
def runPhi(p,nU,nT):
    p=Q(p); us=cells(nU); a=1-1/p
    # J = E log((1+v)/(1-v)) = p/2 + E log((1+v)/q), integrand decreasing in U
    Jf=lambda u:(((1+powc(1-Sf(u,p),a)))/( a if u.is_zero() else (1-powc(1-Sf(u,p),a))/Sf(u,p))).log()
    vals=[Jf(arb(u)) for u in us]
    Jhi=p/2+sum(((arb(us[i+1])-us[i])*vals[i] for i in range(len(us)-1)),arb(0))
    Jlo=p/2+sum(((arb(us[i+1])-us[i])*vals[i+1] for i in range(len(us)-1)),arb(0))
    # theta grid; exact weights bounded by corner values of N^-2 (increasing in theta on [0,pi/4])
    th=[arb.pi()*j/(4*nT) for j in range(nT+1)]
    def Nf(t,j):
        if j==0: return arb(1)
        return t.cos()*(1+(p*t.tan().log()).exp())**(1/p) if j<nT else arb(2)**(1/p-arb(1)/2)
    N2=[Nf(t,j)**-2 for j,t in enumerate(th)]
    def H(u,m,w): # rho^2=u*N^-2
        r=u*m; return ((r+(1+w)**2)/(r+(1-w)**2)).log()
    w=[powc(1-Sf(arb(u),p),1/p) for u in us]
    # K(u,theta)=H is decreasing in u and theta.
    numhi=[];numlo=[]
    for j in range(nT+1):
        hv=[None]+[H(arb(us[i]),N2[j],w[i]) for i in range(1,len(us))]
        lo=sum(((arb(us[i+1])-us[i])*hv[i+1] for i in range(len(us)-1)),arb(0))
        u1=arb(us[1]); hi=u1*(arb(6).log()+1-u1.log())+sum(((arb(us[i+1])-us[i])*hv[i] for i in range(1,len(us)-1)),arb(0))
        numlo.append(lo);numhi.append(hi)
    # E_theta of a decreasing function with increasing weight N^-2: Abel bound by cell weights in [N2_j,N2_{j+1}]*dt
    def ext(vals_,hi):
        # maximise/minimise sum W_j x_j/sum W_j, W_j in [N2_j,N2_{j+1}]: bound by threshold rule over all thresholds
        best=None
        for k in range(nT+1):
            W=[ (N2[j+1] if (j<k)==hi else N2[j]) for j in range(nT)]
            r=sum((W[j]*vals_[j] for j in range(nT)),arb(0))/sum(W,arb(0))
            best=r if best is None else (best.max(r) if hi else best.min(r))
        return best
    Hhi=ext([numhi[j] for j in range(nT)],True); Hlo=ext([numlo[j+1] for j in range(nT)],False)
    lo=arb(3)/2*Hlo-Jhi; hi=arb(3)/2*Hhi-Jlo
    print("Phi(%s) in [%.5f, %.5f]"%(sys.argv[2],float(lo.lower()),float(hi.upper())))
if __name__=="__main__":
    if sys.argv[1]=="G": runG(*sys.argv[2:5],int(sys.argv[5]))
    else: runPhi(sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
