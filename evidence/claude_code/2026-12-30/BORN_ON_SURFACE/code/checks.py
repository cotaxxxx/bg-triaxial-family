"""Numerical checks: (1) birth law near p*, (2) tangential Hessian at x0, (3) p=4 next term, (4) anisotropic flatness, (5) lost flatness example"""
from kp import *
from scipy.optimize import brentq
ps=brentq(lambda p:f3VA(p,None,e=0.0),5,6,xtol=1e-15)
print("p*",ps,"cos(2pi/p*)",np.cos(2*pi/ps),"predicted ratio out/in at birth",np.cos(2*pi/ps)**(-ps/2),"exponent p*/2",ps/2)
Cphi=lambda p:Cin(p)*3*V(p)/A(p)
print("K_p with p as time: p-p*, e_in, e_out(depth outside), ratio, e_in/pred, e_out/pred")
for d in (1e-1,1e-2,1e-3,1e-4,1e-5):
    p=ps+d;F=lambda e:f3VA(p,None,e=e);a=F(0.0)
    ei=brentq(F,1e-30,.3,xtol=1e-40,rtol=1e-13); eo=-brentq(lambda x:F(-x),1e-30,.3,xtol=1e-40,rtol=1e-13)
    pi_=(-a/Cphi(p))**(p/2);po=(-a/Cphi(p)/np.cos(2*pi/p))**(p/2)
    print(f"{d:.0e} {ei:.6e} {-eo:.6e} ratio {-eo/ei:.5f} pred(p) {np.cos(2*pi/p)**(-p/2):.5f}  {ei/pi_:.6f} {-eo/po:.6f}")
def Hxx(p):
    x,wx=Rnodes(20,.35);lo=x
    S1=x**p;Sc2=-np.expm1(p*np.log1p(-x))
    R=np.concatenate([x,1-x]);W=np.concatenate([wx*x,wx*(1-x)])*2
    S=np.concatenate([S1,1-Sc2]);Sc=np.concatenate([1-S1,Sc2]);a=(p-1)/p;v=Sc**a;w=Sc**(1/p)
    ov=np.where(S<.5,-np.expm1(a*np.log1p(-np.minimum(S,.5))),1-v)
    om=np.where(S<.5,-np.expm1(np.log1p(-np.minimum(S,.5))/p),1-w)
    t,wt=graded(pi/4,1e-12,.35,20);N=np.cos(t)*(1+np.tan(t)**p)**(1/p);wn=wt/N**2;wn/=wn.sum()
    c,s=np.cos(t)/N,np.sin(t)/N
    m1=wn@((c**(2*p-2)+s**(2*p-2))/2)
    surf=W@(R**(2*p-2)*2/(v*ov*(1+v)))*m1
    rho2=(R[:,None]/N)**2
    vol=1.5*(W@(S/v*((1/(rho2+om[:,None]**2)+1/(rho2+(1+w)[:,None]**2))@wn)))
    return (vol-surf)*A(p)/(3*V(p))
print("H_xx=H_yy at x0:",[(p,round(Hxx(p),6)) for p in (2.0,2.5,3,4,5,ps,6,8)])
from scipy.integrate import quad
print("p=4, g=r^4+c r^6, local part over |y|<0.5: compare [w(e)-C sqrt(e+)] with -(5/36)*2pi*c*e log(1/|e|)")
def loc(e,c,U=.25,f_=None):
    G=lambda u:3*u*u+5*c*u**3
    F=lambda u:np.log(abs(1+e/G(u)))
    if e<0:
        u0=brentq(lambda u:G(u)+e,0,U,xtol=1e-18,rtol=1e-14)
        FD=lambda u,d:np.log(abs(d)*(3*(u+u0)+5*c*(u*u+u*u0+u0*u0))/G(u))
    if e>0: X=[0,np.sqrt(e/3),10*np.sqrt(e/3),U]
    else:
        X=[0,u0/2,u0,1.5*u0,20*u0,U]
    tot=0;xg,wg=graded(1.0,1e-15,.3,16)
    for a,b in zip(X[:-1],X[1:]):
        m=(a+b)/2; da=(m-a)*xg; db=(b-m)*xg
        L=FD(a+da,da) if e<0 and a==u0 else F(a+da)
        Rr=FD(b-db,db) if e<0 and b==u0 else F(b-db)
        tot+=np.sum(wg*L)*(m-a)+np.sum(wg*Rr)*(b-m)
    return pi*tot
for c in (1.,-.5):
  for sg in (1,-1):
    r=[]
    for e in (1e-4,1e-6,1e-8):
        C=pi*pi/np.sqrt(3) /1 if sg>0 else 0
        # C: pi*A*(p-1)^(-2/p)/sin(2pi/p), A={r^4<1}=pi
        r.append((loc(sg*e,c)-C*np.sqrt(e))/(sg*e))
    # slope in log(1/e)
    print("c",c,"side",sg,"slope per log(1/e):",(r[1]-r[0])/np.log(100),(r[2]-r[1])/np.log(100),"pred",-(5/36)*2*pi*c)
print("anisotropic g=y1^2+y2^q: alpha=1/2+1/q; ratio out/in of local part vs cos(pi alpha)")
def aniso(q):
    # m(v)=area{G<v}, G=y1^2+(q-1)y2^q => exact power m=A v^alpha; full-plane integral ratio
    al=.5+1/q
    # direct 2D check: integrate y1 analytically: int log|1+e/(y1^2+b)|dy1 over R
    xg,wg=graded(1.0,1e-15,.3,16)
    def lineint(b,e): # int_R log|(y^2+b+e)/(y^2+b)| dy = 2pi( sqrt(max(b+e,0)) - sqrt b )
        return 2*pi*(np.sqrt(np.maximum(b+e,0))-np.sqrt(b))
    def tot(e):
        y0=(1/(q-1))**(1/q); s=0
        ys=[0,y0/2,y0,2*y0]
        g=lambda y:lineint((q-1)*y**q,e)
        for a,b in zip(ys[:-1],ys[1:]):
            m=(a+b)/2; s+=np.sum(wg*g(a+(m-a)*xg))*(m-a)+np.sum(wg*g(b-(b-m)*xg))*(b-m)
        L=2*y0;s+=np.sum(wg*g(L/xg)*L/xg**2)
        return 2*s
    return tot(-1.)/tot(1.),np.cos(pi*al)
for q in (4,6,10): print(q,aniso(q))
