"""Primary (8), and boundary-only (7), by directional differentiation (9)."""
from flint import arb, acb, arb_poly, fmpq, ctx
from functools import lru_cache
from numeric import square, mag, widen, clipg, tail, certify, check_den
@lru_cache(None)
def polys(prec):
    N=80 if prec==128 else 128
    coeff=[fmpq(0),fmpq(2)]
    for n in range(1,N): coeff.append(coeff[-1]*fmpq(n*n,(n+1)*(2*n+1)))
    p=arb_poly(coeff)
    out=[]
    for j in range(4):
        out.append((p,tail(N,j))); p=p.derivative()
    return tuple(out)
def jet(g,order):
    u=1-clipg(g)
    return [widen((-1)**j*p(u),r) for j,(p,r) in enumerate(polys(ctx.prec)[:order+1])]
def geometry(point,psi,phi):
    c,h,y,z,(qx,qy),axis,sym=point
    sp,cp=psi.sin_cos()
    sf,cf=phi.sin_cos()
    u0=(2*psi).cos(); u1=(2*psi).sin()*cf; u2=(2*psi).sin()*sf
    v0=-sp; v1=cp*cf; v2=cp*sf
    vx=qx*v0-qy*v1; vy=qy*v0+qx*v1
    ux=qx*u0-qy*u1; uy=qy*u0+qx*u1
    Y=y*y; Z=z*z
    A=square(vx)+Y*square(vy)+Z*square(v2)
    B=square(ux)+square(uy)/Y+square(u2)/Z
    M=qx*ux+qy*uy/Y
    check_den(A,B)
    g=sp/(A.sqrt()*B.sqrt()); P=square(sp)/A
    Dc=(Y*(square(v0)-square(v1))/2,(square(u1)-square(u0))/2,-u0/2)
    Dw=(-Y*v0*v1,u0*u1,u1/2)
    return A,B,M,g,P,Dc,Dw,(2*psi).sin()/arb.pi()
def evaluate(point,psi,phi,route,bound=False):
    c,h,y,z,Q,axis,sym=point
    A,B,M,g,P,Dc,Dw,wt=geometry(point,psi,phi)
    if route=="primary8":
        if axis: raise ValueError("8 at axis")
        D=tuple(-2*x+2*c/h*w for x,w in zip(Dc,Dw))
        Jcoef=0
    elif route=="primary7" and (axis or sym):
        D=tuple(-2*x for x in Dc)
        Jcoef=0 if sym else 2*c*(1/(y*y)-1)
    else: raise ValueError("bad primary route")
    if bound:
        cert=certify(A,B,g); pi=arb.pi(); gg=mag(g)
        G=2*pi*gg; Phi=pi*pi/4+2*G; G1=4*pi; Phi1=6*pi
        G2=8*pi+16*pi*gg; Phi2=G2+4*pi
    else:
        vals=jet(g,3 if Jcoef!=0 else 2)
        f,fp,fpp=vals[:3]; g=clipg(g)
        G=-g*fp; Phi=G-f; G1=-fp-g*fpp; Phi1=G1-fp
        if Jcoef!=0: G2=-2*fpp-g*vals[3]; Phi2=G2-fpp
    def first(D):
        x,b,m=D; aa=x/A; bb=b/B
        dg=-g*(aa+bb)/2; dp=-P*aa
        if bound:
            return mag(m)*Phi+mag(M)*Phi1*mag(dg)+mag(dp)*G+mag(P)*G1*mag(dg)
        return m*Phi+M*Phi1*dg+dp*G+P*G1*dg
    result=first(D)
    if Jcoef!=0:
        x,b,m=Dw; aa=x/A; bb=b/B
        dg=-g*(aa+bb)/2
        dgg=g*((aa+bb)*(aa+bb)/4+(aa*aa+bb*bb)/2)
        dp=-P*aa; dpp=2*P*aa*aa
        if bound:
            dg,dgg,dp,dpp=map(mag,(dg,dgg,dp,dpp))
            second=2*mag(m)*Phi1*dg+mag(M)*(Phi2*dg*dg+Phi1*dgg)+dpp*G+2*dp*G1*dg+mag(P)*(G2*dg*dg+G1*dgg)
            result+=mag(Jcoef)*second
        else:
            second=2*m*Phi1*dg+M*(Phi2*dg*dg+Phi1*dgg)+dpp*G+2*dp*G1*dg+P*(G2*dg*dg+G1*dgg)
            result+=Jcoef*second
    if bound: return (mag(wt)*result).upper(),cert
    return wt*result
