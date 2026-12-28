# Sampling checks: for accepted leaves of (i) the bundle, (ii) tight.py: |integrand| <= M on the complex boxes, Re g > -1/2, true Gauss error <= recorded err.  float only
import sys; sys.path.insert(0,'pilot_run'); sys.dont_write_bytecode=True
import numpy as np, quadrature as Q, config, primary, reference, tight, random
from flint import arb,ctx; from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor
def fder(g):
    # arccos^2 and two derivatives, analytic near g=1 through w=arccos g
    w=np.arccos(g+0j); u=1-g; small=abs(u)<1e-2; sn=np.sqrt(1-g*g+0j); sn=np.where(small,1,sn)
    f=w*w; f1=-2*w/sn; f2=(2+g*f1)/np.where(small,1,1-g*g)
    a=[2.]; 
    for n in range(1,14): a.append(a[-1]*n*n/((n+1)*(2*n+1)))
    s0=sum(c*u**(k+1) for k,c in enumerate(a)); s1=-sum(c*(k+1)*u**k for k,c in enumerate(a)); s2=sum(c*(k+1)*k*u**(k-1) for k,c in enumerate(a) if k)
    return np.where(small,s0,f),np.where(small,s1,f1),np.where(small,s2,f2)
def K(p,psi,phi):                                # own integrand from (A)/h, weight included
    c,y,z=[float(F(v)) for v in p]; qx,qy=np.sqrt((1+c)/2),np.sqrt((1-c)/2); h=2*qx*qy; s,cp,s2,c2=np.sin(psi+0j),np.cos(psi+0j),np.sin(2*psi+0j),np.cos(2*psi+0j); sf,cf=np.sin(phi+0j),np.cos(phi+0j)
    nx=-s*qx-cp*cf*qy; ny=cp*cf*qx-s*qy; nz=cp*sf; X=c2*qx-s2*cf*qy; Y=c2*qy+s2*cf*qx; W=s2*sf
    A=nx*nx+y*y*ny*ny+z*z*nz*nz; B=X*X+Y*Y/y**2+W*W/z**2; g=s/np.sqrt(A)/np.sqrt(B); f,f1,f2=fder(g); G=-g*f1; D=g*(-f1-g*f2); M=X*qx+Y*qy/y**2; wa=y*y*nx*ny/A; om=wa-X*Y/B
    return ((D+G)*M*om+s*s/A*(2*G+D)*wa-g*g*D*X*Y+(G-f)*(X*qy+Y*qx))*s2/np.pi/h,g
def gauss(p,r,m):
    x,w=np.polynomial.legendre.leggauss(m); l,rr,b,t=map(float,r); a=((l+rr)/2+(rr-l)/2*x)*np.pi/2; e=((b+t)/2+(t-b)/2*x)*np.pi; V,_=K(p,a[:,None],e[None,:]); return (w@V.real@w)*(rr-l)*(t-b)*np.pi**2/8
def job(a):
    p,who=a; rng=np.random.default_rng(3); ctx.prec=128
    if who=="tight": L=[(l,r,b,t,m,float(M1),float(M2)) for l,r,b,t,m,M1,M2 in tight.count(p)[4]]
    else:
        fn=primary.evaluate if who=="primary8" else reference.evaluate; pt=config.coordinates(("dev",p[1],p[2],p[0])); todo=Q.roots(8 if who=="primary8" else 9); L=[]
        while todo:
            i,r,d=todo.pop(); ok,_=Q.decide(fn,pt,who,r)
            if ok is None: _,x,y=Q.split(r); todo+=[(i,x,d),(i,y,d)]
            else: L.append((*r,ok[0],float(ok[2][0][0]),float(ok[2][1][0])))
    tot=sum(gauss(p,q[:4],q[4]) for q in L); area=sum((q[1]-q[0])*(q[3]-q[2]) for q in L); random.Random(1).shuffle(L); worst=[0,0]; rg=9; ge=0; 
    for l,r,b,t,m,M1,M2 in L[:400]:
        pm,pw,fm,fw=float((l+r)/2)*np.pi/2,float((r-l)/2)*np.pi/2,float((b+t)/2)*np.pi,float((t-b)/2)*np.pi; n=300; u,v=rng.uniform(-1,1,(2,n)); ed=rng.integers(0,4,n); U=np.where(ed==0,1,np.where(ed==1,-1,u)); W=np.where(ed==2,1,np.where(ed==3,-1,v)); R=rng.uniform(-1,1,n)
        for j,(ps,ph,M) in enumerate(((pm+pw*(1.25*U+.75j*W),fm+fw*R,M1),(pm+pw*R,fm+fw*(1.25*U+.75j*W),M2))):
            V,g=K(p,ps,ph); worst[j]=max(worst[j],abs(V).max()/M); rg=min(rg,g.real.min())
        S=float((r-l)*(t-b))*np.pi**2/2; ge=max(ge,abs(gauss(p,(l,r,b,t),m)-gauss(p,(l,r,b,t),48))/(8*S*(M1+M2)*4.**-m))
    return p,who,len(L),"area",area,"K %.9f"%tot,"max |F|/M psi %.3f phi %.3f"%tuple(worst),"min Re g %.3f"%rg,"max true Gauss error / bound %.2g"%ge
if __name__=="__main__":
    P=[("1/3","3/4",2),("1/5","1/3",5),("99/100","1/3",5),("-99/100","1/3",5)]
    with ProcessPoolExecutor(4) as x:
        for o in x.map(job,[(p,w) for p in P for w in ("tight","primary8","referenceA")]): print(*o,flush=True)
