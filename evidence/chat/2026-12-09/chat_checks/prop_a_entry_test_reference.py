# chat reference: E on the axis by composite Gauss-Legendre in (w, phi) chord coordinates,
# r-derivatives by complex step / central difference. No use of Astra's formulas.
import numpy as np, json
from fractions import Fraction as F
def nodes(a,b,panels,q,grade=1.0):
    x,w=np.polynomial.legendre.leggauss(q); e=np.linspace(0,1,panels+1)**grade*(b-a)+a
    X=np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(panels)])
    W=np.concatenate([(e[i+1]-e[i])/2*w for i in range(panels)]); return X,W
def e1(r,ax,s,t,P,q=20):
    """e'(r) by complex step; integrand in chord length w in [0,2], phi in [0,pi/2]; measure w dw/2 * dphi/(pi/2)"""
    L=np.array([1,s,s*t]); i=ax-1; j=(i+1)%3; k=(i+2)%3
    w,ww=nodes(0,2,P,q,2.0); ph,wp=nodes(0,np.pi/2,P,q)
    Wm,Ph=np.meshgrid(w,ph,indexing='ij'); mu=1-Wm**2/2; tr=Wm*np.sqrt(1-Wm**2/4)
    xi=[None]*3; xi[i]=mu; xi[j]=tr*np.cos(Ph); xi[k]=tr*np.sin(Ph)
    h=1e-30; rc=r+1j*h
    v=[xi[a]-(rc if a==i else 0) for a in range(3)]
    d=np.sqrt(sum((L[a]*v[a])**2 for a in range(3))); nn=np.sqrt(sum((xi[a]/L[a])**2 for a in range(3)))
    kk=1-rc*mu; g=kk/(d*nn); J=kk*np.arccos(g)**2
    # numpy arccos branch: for Re g in (0,1) and tiny imaginary part the principal branch is the analytic one
    return float(np.einsum('i,j,ij',ww*w/2,wp/(np.pi/2),J.imag/h))
pts=[]
for ax in (1,2):
    for si,(s,t) in enumerate(((2.0,2.0),(3.2,6.0))):
        for ri,r in enumerate((0.0,0.375,1.0)):
            vals=[]
            for P in (40,80):
                if ri==0:
                    hh=1e-4; val=(e1(hh,ax,s,t,P)-e1(-hh,ax,s,t,P))/(2*hh)
                elif ri==1: val=e1(r,ax,s,t,P)/r
                else: val=e1(1.0,ax,s,t,P)
                vals.append(val)
            d=json.load(open(f'/tmp/et/result/axis{ax}_shape{si}_radius{ri}.json')); lo,hi=map(lambda z:float(F(z)),d['H'])
            inside=lo<vals[1]<hi
            print("axis",ax,(s,t),"r",r,"ref %.8f (P40-P80 diff %.1e)  Astra [%.8f, %.8f]  inside:%s"%(vals[1],abs(vals[0]-vals[1]),lo,hi,inside))
            pts.append(inside)
print("inside:",sum(pts),"/12")
