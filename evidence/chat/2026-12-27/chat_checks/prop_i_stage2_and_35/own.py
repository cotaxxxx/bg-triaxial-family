# own float quadrature (different coordinates: chi=pi z^3 about the nearest point, or psi on the sphere) vs stage 2 W3 enclosures
import sys,json;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s2')
import numpy as np
from points import point
from primary import unpack
gx,gw=np.polynomial.legendre.leggauss(16)
def comp(a,b,n):
    ed=np.linspace(a,b,n+1);h=np.diff(ed)/2;m=(ed[1:]+ed[:-1])/2;return (m[:,None]+h[:,None]*gx).ravel(),(h[:,None]*gw).ravel()
def P0(g): e=1-g;return np.where(e<1e-6,2+2*e/3,2*np.arccos(g)/np.sqrt(np.maximum((1-g)*(1+g),1e-300)))
def E3(P,n):
    L=np.array([float(x) for x in P['L']]);e,m1,m2=[np.array([float(x) for x in v]) for v in P['frame']];d=float(P['delta']);r=1-d if d>0 else float(P['r']);ph,wp=comp(0,2*np.pi,n);D=np.cos(ph)[:,None]*m1+np.sin(ph)[:,None]*m2;tot=0.
    if P['surface']:
        z,wz=comp(0,1,n);ps=np.pi/2*z**2;w=wz*np.pi*z
        for p,q in zip(ps,w):
            nu=np.cos(p)*D-np.sin(p)*e;xi=np.cos(2*p)*e+np.sin(2*p)*D;V=L*nu;N=xi/L;v2=(V*V).sum(1);g=np.minimum(np.sin(p)/np.sqrt(v2*(N*N).sum(1)),1);G=g*P0(g)
            tot+=q*np.sin(2*p)/2/np.pi*(wp*(xi[:,2]*(G-np.arccos(g)**2)-L[2]**2*np.sin(p)*nu[:,2]*G/v2)).sum()
        return tot
    z,wz=comp(0,1,n);T=np.arcsinh(np.pi/2/d) if d<.5 else None
    if T: x=T*z;half=d*np.sinh(x);chi=2*half;w=wz*T*2*d*np.cosh(x)
    else: chi=np.pi*z;w=wz*np.pi
    for c,q in zip(chi,w):
        xi=np.cos(c)*e+np.sin(c)*D;h2=2*np.sin(c/2)**2;k=d+r*h2;v=(d-h2)*e+np.sin(c)*D;V=L*v;N=xi/L;v2=(V*V).sum(1);g=np.minimum(k/np.sqrt(v2*(N*N).sum(1)),1);G=g*P0(g)
        tot+=q*np.sin(c)/(4*np.pi)*(wp*(xi[:,2]*(G-np.arccos(g)**2)-L[2]**2*k*v[:,2]*G/v2)).sum()
    return tot
bad=0;mx=0;hm=0
for i in range(40):
    P=point(i);W=unpack(json.load(open('/home/claude/r_s2/z/out/p%02d/record.json'%i))['W3']);q3=float(P['q3']);a=E3(P,60)/q3;mid,rad=float(W.mid()),float(W.rad())
    if abs(a-mid)>rad: a=E3(P,140)/q3
    d=abs(a-mid);bad+=d>rad;mx=max(mx,d);hm=max(hm,rad)
    if d>rad: print(i,'outside',d,rad)
print('own value inside the enclosure:',40-bad,'of 40; max distance from centre %.1e; max halfwidth %.2e'%(mx,hm))
