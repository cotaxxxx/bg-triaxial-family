# chat reference for the proposition A v2 entry test: E' by complex step in chord coordinates (no Astra formula),
# E'' and E'''' by differences of E'; N at the pole from the regular formula (refereed in 27564d1) coded afresh in numpy.
import numpy as np, json, glob, os
from fractions import Fraction as F
def nodes(a,b,panels,q,grade=1.0):
    x,w=np.polynomial.legendre.leggauss(q); e=np.linspace(0,1,panels+1)**grade*(b-a)+a
    return (np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(panels)]),
            np.concatenate([(e[i+1]-e[i])/2*w for i in range(panels)]))
def e1(r,ax,s,t,P=60,q=20):
    L=np.array([1,s,s*t]); i=ax-1; j=(i+1)%3; k=(i+2)%3
    w,ww=nodes(0,2,P,q,2.0); ph,wp=nodes(0,np.pi/2,P,q)
    Wm,Ph=np.meshgrid(w,ph,indexing='ij'); mu=1-Wm**2/2; tr=Wm*np.sqrt(1-Wm**2/4)
    xi=[None]*3; xi[i]=mu; xi[j]=tr*np.cos(Ph); xi[k]=tr*np.sin(Ph)
    h=1e-30; rc=r+1j*h
    v=[xi[a]-(rc if a==i else 0) for a in range(3)]
    d=np.sqrt(sum((L[a]*v[a])**2 for a in range(3))); nn=np.sqrt(sum((xi[a]/L[a])**2 for a in range(3)))
    kk=1-rc*mu; J=kk*np.arccos(kk/(d*nn))**2
    return float(np.einsum('i,j,ij',ww*w/2,wp/(np.pi/2),J.imag/h))
def e2(r,ax,s,t,h=1e-4): return (e1(r+h,ax,s,t)-e1(r-h,ax,s,t))/(2*h)
def Bc(ax,s,t):
    # e'(r)/r = A + B r^2 + C r^4 + D r^6 ; fit on r = h,2h,3h,4h
    h=0.01; rs=np.array([1,2,3,4])*h; y=np.array([e1(r,ax,s,t)/r for r in rs])
    M=np.vstack([rs**0,rs**2,rs**4,rs**6]).T; return float(np.linalg.solve(M,y)[1])
def Npole(ax,s,t,P=80,q=20):
    L2=np.array([1,s*s,(s*t)**2]); i=ax-1; j=(i+1)%3; k=(i+2)%3
    th,wt=nodes(0,np.pi,P,q); ph,wp=nodes(0,np.pi/2,P,q)
    T,Ph=np.meshgrid(th,ph,indexing='ij'); w=2*np.sin(T/2); c=np.cos(T)
    Bq=L2[j]*np.cos(Ph)**2+L2[k]*np.sin(Ph)**2
    Ds=L2[i]*w**2/4+(1-w**2/4)*Bq
    N0=c**2/L2[i]+np.sin(T)**2*(np.cos(Ph)**2/L2[j]+np.sin(Ph)**2/L2[k])
    U=1/np.sqrt(Ds*N0); g=w*U/2; v=L2[i]/(2*Ds)
    b1=-c*U-w*g*v; b2=2*c*w*U*v+g*(3*w*w*v*v-L2[i]/Ds)
    ac=np.arccos(np.clip(g,0,1)); sq=np.sqrt(1-g*g)
    F1=-2*ac/sq; F2=2/(1-g*g)-2*g*ac/sq**3
    integrand=(-c*F1*b1+w/4*(F2*b1**2+F1*b2))*np.cos(T/2)   # times dtheta, phi mean
    return float(np.einsum('i,j,ij',wt,wp/(np.pi/2),integrand))
R='/home/claude/bg-triaxial-family/evidence/astra/2026-12-09/PROPOSITION_A_BUNDLE_V2/entry_results/'
def iv(name,key):
    d=json.load(open(R+name+'.json'))
    def find(x):
        if isinstance(x,dict):
            if key in x and isinstance(x[key],list) and len(x[key])==2 and all(isinstance(z,str) for z in x[key]): return x[key]
            for k_ in ('final','result','intersection','combined'):
                if k_ in x:
                    r=find(x[k_])
                    if r: return r
            for v in x.values():
                r=find(v)
                if r: return r
        return None
    a=find(d); return float(F(a[0])),float(F(a[1]))
ok=tot=0
def chk(label,val,lo,hi):
    global ok,tot; tot+=1; ins=lo<val<hi; ok+=ins
    print("%-34s ref %+.6f  Astra [%+.6f, %+.6f]  inside:%s"%(label,val,lo,hi,ins))
shapes=[(2.0,2.0),(3.2,6.0)]
for ax in (1,2):
    for si,(s,t) in enumerate(shapes):
        chk(f"e2 ax{ax} sh{si} r=0",e2(0.0,ax,s,t),*iv(f"point_{ax}_{si}_0_e2","e2"))
        chk(f"B  ax{ax} sh{si}",Bc(ax,s,t),*iv(f"point_{ax}_{si}_0_B","B"))
        chk(f"e2 ax{ax} sh{si} r=3/8",e2(0.375,ax,s,t),*iv(f"point_{ax}_{si}_1_e2","e2"))
        chk(f"N  ax{ax} sh{si}",Npole(ax,s,t),*iv(f"point_{ax}_{si}_2_e2","e2"))
sites=[(2,1883/640,1301/256,[(1,2),(129,256),(65,128)]),(2,1531/640,1141/256,[(83,128),(167,256),(21,32)]),(1,827/640,501/256,[(109,128),(219,256),(55,64)])]
for i,(ax,s,t,rs) in enumerate(sites):
    for n,dn in rs:
        r=n/dn; chk(f"face site{i} r={n}/{dn} H",e1(r,ax,s,t)/r,*iv(f"face_{i}_{n}_{dn}","H"))
print("inside:",ok,"/",tot)
# truth of e'' at the centres of the six site boxes, and where the natural enclosure sits
S=json.load(open('/home/claude/bg-triaxial-family/evidence/astra/2026-12-09/PROPOSITION_A_BUNDLE_V2/inputs/entry_v2.json'))
for i,site in enumerate(S['crossings']):
    ax=site['root'][0]
    for dpt in (9,12):
        b=[float(F(x)) for x in site[f'd{dpt}']['box']]
        vals=[e2(r,ax,s,t) for s in (b[0],b[1]) for t in (b[2],b[3]) for r in (b[4],b[5])]
        lo,hi=iv(f"site_{i}_d{dpt}","e2")
        print("site %d depth %2d: true e'' over the 8 corners in [%.4f, %.4f] (range %.4f); Astra enclosure [%.4f, %.4f] (width %.4f)"%(i,dpt,min(vals),max(vals),max(vals)-min(vals),lo,hi,hi-lo))
