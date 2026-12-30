"""recomputation of the numbers in draft 0.3.  usage: review.py part [tracks.csv]"""
import sys,csv
from kp import *
import kp2
from scipy.optimize import brentq
def grid(p,n=16,ratio=.4,rot=False):
    x,wx=Rnodes(n,ratio); S1=x**p; w1=-np.expm1(np.log1p(-S1)/p); Sc=-np.expm1(p*np.log1p(-x))
    R=np.concatenate([x,1-x]);W=np.concatenate([wx*x,wx*(1-x)])*2; om=np.concatenate([w1,1-Sc**(1/p)]); Sc=np.concatenate([1-S1,Sc]); S=np.concatenate([S1,1-Sc[len(x):]])
    if rot: N=np.ones(1);wn=np.ones(1)
    else:
        t,wt=graded(pi/4,1e-12,ratio,n); N=np.cos(t)*(1+np.tan(t)**p)**(1/p); wn=wt/N**2; wn/=wn.sum()
    return R,W,om,S,Sc,(R[:,None]/N[None,:])**2,wn
def zero(F,g):
    v=[F(z) for z in g]; return [brentq(F,g[i],g[i+1],xtol=1e-13) for i in range(len(g)-1) if v[i]*v[i+1]<0]
part=sys.argv[1]
if part=="tracks":
    Fk=lambda p:(lambda z:f3VA(p,z)); prev=0; print("p  d_in d_out | gap   (values: vals.py)")
    for r in csv.DictReader(open(sys.argv[2])):
        p=float(r["p"]); hi,vi,ho,vo=[float(r[k]) for k in ("inside_height","inside_value","outside_height","outside_value")]
        if p==np.inf: continue
        print(p,"f at csv heights %.1e %.1e"%(f3VA(p,hi),f3VA(p,ho)) if hi<1 else "", "| gap %.5f"%(ho-hi), "wider" if ho-hi>=prev else "NARROWER"); prev=ho-hi
if part=="cross80":
    def g(p):
        a=brentq(lambda z:f3VA(p,z),.9,.98,xtol=1e-13);b=brentq(lambda z:f3VA(p,z),1.03,1.1,xtol=1e-13);return (1-a)-(b-1)
    print("equal distance at p =",brentq(g,40,120,xtol=1e-3))
if part=="cube":
    g=np.linspace(1.0005,4/3,200); v=np.array([cube3V(z)/4 for z in g]); print("cube G increasing on (1,4/3]:",(np.diff(v)>0).all(),"G(4/3)=",v[-1],"min on [4/3,50]:",min(cube3V(z)/4 for z in np.geomspace(4/3,50,200)))
    print("value: cube F(z)-F(0) in/out:",end=" ")
    from scipy.integrate import quad
    def val(z): return sum(quad(lambda s:cube3V(s)/24,a,b,limit=400,epsabs=1e-11)[0] for a,b in (((0,.9),(.9,z)) if z<1 else ((0,.9),(.9,1),(1,z))))
    print(val(.92691914),val(1.06498798))
if part=="B":
    for p in (1.25,1.262):
        h=1e-6; T=lambda z:kp2.T(p,z)/A(p); U0=2**(-2/p); a=1-1/p; vv=.5**a
        low=2*vv/(1+vv)/(2*(1-vv))*U0**(1-p/2)/(1-p/2)
        print("p",p,"dG/dzeta at 1 (numeric)",(T(1+h)-T(1-h))/2/h,"hand bound: <=3 -",low)
if part=="table2":
    def GG(p,c,rot):
        R,W,om,S,Sc,r2,wn=grid(p,rot=rot); w=1-om
        U=lambda z,c:-1.5*(W@(np.log((r2+c*c*(((1-z)-om)**2)[:,None])/(r2+c*c*((w+z)**2)[:,None]))@wn))
        I=lambda z:f3VA(p,z)-(-1.5)*0
        def tot(z):   # height in units of c ; log|h| part as in K_p (independent of c and of N)
            R0,W0,om0,S0,Sc0,r20,wn0=grid(p); w0=1-om0
            Uk=-1.5*(W0@(np.log((r20+(((1-z)-om0)**2)[:,None])/(r20+((w0+z)**2)[:,None]))@wn0))
            return f3VA(p,z)-Uk+U(z,c)
        return tot
    for nm,c,rot,ps in (("box",.6,0,2.24),("cyl",.6,1,2.65),("box",.8,0,4.06),("cyl",.8,1,4.57),("box",1.,0,5.26),("cyl",1.,1,5.85),("box",1.5,0,7.53),("cyl",1.5,1,8.20)):
        s=brentq(lambda p:GG(p,c,rot)(1.),2.0,12,xtol=1e-7); print(nm,c,"draft",ps,"recomputed %.4f"%s,flush=True)
if part=="ends":
    def boxlim(c,z): # box [-1,1]^2 x [-c,c], z in units of c ; G per A=4
        y,w=graded(1.,1e-16,.3,20)
        I=lambda d:4*(w@(np.log1p(y*y+d*d)-2+2*np.sqrt(y*y+d*d)*np.arctan(1/np.sqrt(y*y+d*d))))
        return np.log(abs(1-z)/(1+z))-1.5*(I(c*abs(1-z))-I(c*(1+z)))/4
    def cyl(c,z):    # E over U uniform of log(U+d^2)
        I=lambda d:(1+d*d)*np.log(1+d*d)-(d*d*np.log(d*d) if d>0 else 0)-1
        return np.log(abs(1-z)/(1+z))-1.5*(I(c*abs(1-z))-I(c*(1+z)))
    gi=np.r_[np.linspace(.05,.99,60),.999,.9999]; go=np.r_[1.0001,1.001,np.geomspace(1.005,30,80)]
    for nm,F,c,d in (("box",boxlim,.6,"0.669/1.220"),("cyl",cyl,.6,"0.779/1.164"),("box",boxlim,.8,"0.861/1.113"),("cyl",cyl,.8,"0.905/1.082"),("box",boxlim,1,"0.927/1.065"),("cyl",cyl,1,"0.950/1.046"),("box",boxlim,1.5,"0.977/1.022"),("cyl",cyl,1.5,"0.984/1.015")):
        print(nm,c,"draft",d,"recomputed",["%.4f"%x for x in zero(lambda z:F(c,z),gi)+zero(lambda z:F(c,z),go)])
    # regular tetrahedron, inradius 1, face z=1; slices z in(-3,1): triangle of inradius sqrt2 (z+3)/4
    S=6*np.sqrt(3); ph,wp=graded(pi/3,1e-12,.4,12); x,wx=graded(1.,1e-16,.35,14)
    def tet(z):
        cuts=[-3,1] if z>1 else [-3,z,1]; tot=0
        for a,b in zip(cuts[:-1],cuts[1:]):
            for s,l in ((a+(b-a)/2*x,(b-a)/2),(b-(b-a)/2*x,(b-a)/2)):
                d=(z-s); rr=np.sqrt(2)*(s+3)/4; g=6*(.5*np.log1p((rr[:,None]/np.cos(ph))**2/np.where(d==0,1e-300,d*d)[:,None]))@wp
                tot+=l*np.sum(wx*d*g)
        return S*(np.log(abs(1-z))-np.log(1+z/3))+3*tot
    print("tetrahedron draft 0.593/1.239 recomputed",["%.4f"%x_ for x_ in zero(tet,gi)+zero(tet,go)],"center check",tet(1e-9))
if part=="pair":
    # box height 0.6: where outside pair is born, and what passes through the surface
    def G(p,c):
        R0,W0,om0,S0,Sc0,r20,wn0=grid(p,n=12); w0=1-om0
        def tot(z):
            u=lambda c:-1.5*(W0@(np.log((r20+c*c*(((1-z)-om0)**2)[:,None])/(r20+c*c*((w0+z)**2)[:,None]))@wn0))
            return f3VA(p,z,n=12)-u(1.)+u(c)
        return tot
    g=np.r_[np.linspace(.4,.98,12),.995,.999,1.001,1.004,np.geomspace(1.01,8,26)]
    for p in (2,2.1,2.2,2.23,2.25,2.4,3): print("box 0.6 p",p,["%.4f"%x for x in zero(G(p,.6),g)])
