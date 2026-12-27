# thinnest shape: which of the two values is converged?  and nodes needed by one global rule (GL in psi, trapezoid in phi), with and without a Moebius map of phi
from design_formulas import *
def Kg(c,y,z,nm,nf,kap=1.):
    h=np.sqrt(1-c*c); x,w=leggauss(nm); ps=(x+1)*np.pi/4; w=w*np.pi/4; th=np.pi*(np.arange(nf)+.5)/nf
    ph=np.arctan2(np.sin(th),kap*np.cos(th)); jac=kap/(kap**2*np.cos(th)**2+np.sin(th)**2)
    P,F=np.meshgrid(ps,ph,indexing='ij'); W=(w*np.sin(2*ps))[:,None]*jac[None]/nf; s,u,v=setup(P,F); X=abm(c,(1/y**2-1)*h,y,z,u,v); Dc,Dw=dirs(y,u,v)
    return (W*(-2*F1(s,*X,Dc)+2*c/h*F1(s,*X,Dw))).sum().real
b=1.5; print("K(1.5;5/16,6):",[Kg(np.cos(2*b),.3125,6.,80,n) for n in (300,600,1200)],"mapped",Kg(np.cos(2*b),.3125,6.,80,200,19.2**.5))
cs=(np.cos(np.pi/112),.3,-np.cos(np.pi/112))
for y,z in ((.3125,6.),(.3125,2.),(.3125,1.),(.6,3.),(.9,6.)):
    k=(z/y)**.5
    for name,kk in (("plain",1.),("mapped",k)):
        ref=[Kg(c,y,z,90,240,k) for c in cs]; res=[]
        for nm in (16,24,32,40,48,64):
            if max(abs(Kg(c,y,z,nm,240,k)-r) for c,r in zip(cs,ref))<2e-7: break
        for nf in (16,24,32,48,64,96,128,192,256,384):
            if max(abs(Kg(c,y,z,90,nf,kk)-r) for c,r in zip(cs,ref))<2e-7: break
        print((y,z),name,"psi",nm,"phi",nf,"evals",nm*nf)
