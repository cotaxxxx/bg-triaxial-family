"""Outward Arb checks of the adopted §3.2 numerical comparisons."""
from flint import arb, ctx
from config import q
def need(ok,msg):
    if not ok: raise ValueError(msg)
def run():
    ctx.prec=128
    pi=arb.pi()
    lam=lambda n: 1+2*arb(n).log()/pi
    def B(sig,chi,W,H):
        G=1/chi; U=W/chi
        return 2*pi*G*W*U*sig+3*pi*G*sig*U/(2*chi)+pi*G**3*H/2+(2*pi*G+pi*pi/4)*H
    need(16**25*1000**16 <= 5**25*6156**16,"s sigma")
    need(6**81*5**140 < 16**140,"t sigma")
    a=q("15/16")*q("16/5").log(); b=q("171/280")*arb(6).log()
    need(a<q("1.0905") and b<q("1.0943") and a<pi/2 and b<pi/2,"alpha")
    hs=(pi/64).sin()
    rows=[(32,q("5/3"),2048,arb(1),B(q("16/5"),q("48/125"),q("656/375"),q("17/15"))/q("8/15")),
          (14,arb(4),16384,lam(32),B(q("6156/1000"),a.cos(),arb(1),arb(1))/hs),
          (19,q("14/5"),8192,lam(32)*lam(14),B(q("16/5"),b.cos(),arb(1),arb(1))/hs)]
    out=[]
    for n,r,M,D,K in rows:
        need(K<=M,"B bound")
        ratio=512*D*4*M/(r**(n-1)*(r-1))
        need(ratio<=1,"interpolation remainder")
        out.append(dict(n=n, bound=str(K), remainder_times_512=str(ratio),M=M))
    L=lam(32)*lam(14)*lam(19)
    epsilon=q("24.702")/16384+q("3/512")
    need(L<=q("24.702") and epsilon<q("0.00737") and epsilon<q("1/128"),"total budget")
    return dict(rows=out,amplification=str(L),epsilon=str(epsilon),state="PASS")
if __name__=="__main__": print(run())
