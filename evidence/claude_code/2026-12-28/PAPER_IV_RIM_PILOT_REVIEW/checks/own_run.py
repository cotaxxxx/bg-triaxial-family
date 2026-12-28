# own node integral: tight certification + own real kernel ((A)/h), trig values computed once per row / column.  Points outside the 36 and the 8,512.
import sys; sys.dont_write_bytecode=True; from tight import *; from flint import arb_poly,fmpq; import time
from concurrent.futures import ProcessPoolExecutor
def gauss(p,N=48,prec=128):
    t0=time.process_time(); ctx.prec=64; L,ev,_,_,leaves=count(p); t1=time.process_time(); ctx.prec=prec
    c,y,z=[arb(F(v).numerator)/F(v).denominator for v in p]; qx,qy=((1+c)/2).sqrt(),((1-c)/2).sqrt(); h=2*qx*qy; Y,Z2=y*y,z*z; Yi,Zi=1/Y,1/Z2
    co=[fmpq(0),fmpq(2)]
    for n in range(1,N): co.append(co[-1]*fmpq(n*n,(n+1)*(2*n+1)))
    P=arb_poly(co); P1=P.derivative(); P2=P1.derivative(); T=arb(2)**(2-N); e0,e1,e2=arb(0,T),arb(0,T*(N+2)),arb(0,T*((N+1)*N+2*(N+1)+2))
    GL={}; tot=arb(0); err=arb(0); pi=arb.pi(); q=lambda x:arb(x.numerator)/x.denominator; one=arb(0.5)+arb(0,arb(0.5))
    for l,r,b,t,m,M1,M2 in leaves:
        if m not in GL: GL[m]=[arb.legendre_p_root(m,k,weight=True) for k in range(m)]
        ps=[((q((l+r)/2)+q((r-l)/2)*x)*pi/2,w) for x,w in GL[m]]; fs=[]
        for x,w in GL[m]: sf,cf=((q((b+t)/2)+q((t-b)/2)*x)*pi).sin_cos(); fs.append((sf,cf,w))
        cell=arb(0)
        for a,w in ps:
            s,cp=a.sin_cos(); s2=2*s*cp; c2=1-2*s*s; ss=s*s; r0=arb(0); sx,sy,ux,uy=s*qx,s*qy,c2*qx,c2*qy; cx,cy,dx,dy=cp*qx,cp*qy,s2*qx,s2*qy; kz=cp*cp*Z2; kw=s2*s2*Zi
            for sf,cf,wf in fs:
                nx=-sx-cy*cf; ny=cx*cf-sy; X=ux-dy*cf; V=uy+dx*cf; f2=sf*sf
                A=nx*nx+Y*ny*ny+kz*f2; B=X*X+Yi*V*V+kw*f2; iA=1/A; g=s*(iA/B).sqrt(); g=g.intersection(one); u=1-g
                f=P(u)+e0; f1=-(P1(u)+e1); ff=P2(u)+e2; G=-g*f1; D=-g*(f1+g*ff); wa=Y*nx*ny*iA; XV=X*V; M=qx*X+Yi*qy*V
                r0+=wf*((D+G)*M*(wa-XV/B)+ss*iA*(2*G+D)*wa-g*g*D*XV+(G-f)*(X*qy+V*qx))
            cell+=w*s2*r0
        S=q((r-l)*(t-b)); tot+=cell*S*pi/8/h; err+=up(4*pi**2*S*(M1+M2)/arb(4)**m)
    v=tot+arb(0,up(err)); return p,L,ev,(v.str(12),float(v.rad()),str(v.lower()),str(v.upper())),float(up(err)),t1-t0,time.process_time()-t1
if __name__=="__main__":
    with ProcessPoolExecutor(3) as x:
        for p,L,ev,v,e,a,b in x.map(gauss,[("1/3","3/4",2),("1/5","1/3",5),("99/100","1/3",5),("-99/100","1/3",5),("1/3","3/4",3)]): print(p,"leaves",L,"evals",ev,"K",v[0],"rad %.2e rem %.2e"%(v[1],e),"cert %.2fs quad %.2fs"%(a,b),"us/eval %.1f"%(b/ev*1e6),flush=True)
