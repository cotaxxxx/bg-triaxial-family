"""Separate comparator: (A) in the interior, independent coefficient expansion of (7) at the boundary."""
from math import comb
from functools import lru_cache
from flint import arb, arb_poly, fmpq, ctx
from numeric import square,mag,clipg,widen,tail,check_den,certify
@lru_cache(None)
def series(bits):
    N=80 if bits==128 else 128
    # closed form, independent of primary recurrence
    f=arb_poly([fmpq(0)]+[fmpq(2**(n+1),n*n*comb(2*n,n)) for n in range(1,N+1)])
    ps=[]
    for k in range(4):
        ps.append((f,tail(N,k))); f=f.derivative()
    return tuple(ps)
def fder(g,j):
    t=1-clipg(g); return tuple(widen(p(t)*(-1)**k,r) for k,(p,r) in enumerate(series(ctx.prec)[:j+1]))
def evaluate(point,psi,phi,route,bound=False):
    c,h,y,z,(cx,sx),axis,sym=point
    # Reconstruct the body-axis geometry directly from T.
    sn=psi.sin(); cs=psi.cos(); s2=(2*psi).sin(); c2=(2*psi).cos()
    tx=-sx*phi.cos(); ty=cx*phi.cos(); tz=phi.sin()
    X=cx*c2+tx*s2; Y=sx*c2+ty*s2; Z=tz*s2
    x=-cx*sn+tx*cs; yy=-sx*sn+ty*cs; zz=tz*cs
    Y2=y*y; Z2=z*z; yi=1/Y2
    A=square(x)+Y2*square(yy)+Z2*square(zz)
    B=square(X)+yi*square(Y)+square(Z)/Z2
    M=cx*X+yi*sx*Y
    check_den(A,B); P=square(sn)/A; g=sn/A.sqrt()/B.sqrt()
    if bound: cert=certify(A,B,g)
    else: g=clipg(g)
    w=s2/arb.pi()
    if route=="referenceA":
        if axis: raise ValueError("A at axis")
        wa=Y2*x*yy/A; wb=X*Y/B; omega=wa-wb; D=X*sx+Y*cx
        if bound:
            pi=arb.pi(); gg=mag(g); G=2*pi*gg; dot=4*pi*gg; F=pi*pi/4+2*pi*gg
            b=(dot+G)*mag(M)*mag(omega)+mag(P)*(2*G+dot)*mag(wa)+gg*gg*dot*mag(X*Y)+(G+F)*mag(D)
            return (b*mag(w/h)).upper(),cert
        f,fp,fpp=fder(g,2); G=-g*fp; dot=g*(-fp-g*fpp)
        return w*((dot+G)*M*omega+P*(2*G+dot)*wa-g*g*dot*X*Y+(G-f)*D)/h
    if route!="reference7" or not (axis or sym): raise ValueError("7 restricted")
    # Recover rotating-frame components from analytic coordinates, not from primary.
    u=c2; v=s2*phi.cos(); r=-sn; s=cs*phi.cos()
    ac=Y2*(square(r)-square(s))/2; bc=(square(v)-square(u))/2; mc=-u/2
    aw=-Y2*r*s; bw=u*v; mw=v/2
    jw=0 if sym else 2*c*(yi-1)
    # F = -(M+P)g f' - M f. Form first and second derivative
    # coefficients of f^(j) before evaluating the scalar series.
    def coeff(da,db,dm,second=False):
        al=da/A; be=db/B
        gp=-g*(al+be)/2
        pp=-P*al
        H=(M+P)*g; Hp=(dm+pp)*g+(M+P)*gp
        if not second: return (-dm,-Hp-M*gp,-H*gp,arb(0))
        gpp=g*((al+be)*(al+be)+2*(al*al+be*be))/4
        ppp=2*P*al*al
        Hpp=ppp*g+2*(dm+pp)*gp+(M+P)*gpp
        return (arb(0),-Hpp-2*dm*gp-M*gpp,-2*Hp*gp-H*gpp-M*gp*gp,-H*gp*gp)
    cc=coeff(ac,bc,mc)
    jj=coeff(aw,bw,mw,True) if jw!=0 else (0,0,0,0)
    cs=tuple(-2*a+jw*b for a,b in zip(cc,jj))
    if bound:
        pi=arb.pi()
        fs=(pi*pi/4+2*pi*mag(g),2*pi,4*pi,16*pi)
        return (mag(w)*sum(mag(a)*b for a,b in zip(cs,fs))).upper(),cert
    vals=fder(g,3 if jw!=0 else 2)
    return w*sum(a*b for a,b in zip(cs,vals))
