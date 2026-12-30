"""Independent ray quadrature for the tetrahedral family. Python, NumPy, SciPy."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq, minimize_scalar

def make_field(n):
    x, weights = roots_legendre(n)
    a = (x+1)/2
    w = weights/2
    cosines = np.cos(np.pi*a[:,None]/3 + 2*np.pi*np.arange(3)/3)/np.sqrt(2)
    def field(p, offset):
        # Ray from the top: r=(1-t)L, depth=tL. t=0 at top, t=1 at bottom.
        k=(.5+1/p)**p
        def geometry(t):
            side=t[...,None]/4+(1-t[...,None])*cosines[:,None,:]
            b=np.where(side<0,k,1)*abs(side)**(p-1)
            A=(b*abs(side)).sum(axis=-1)
            # Solve phi(1-3tL/4)+A L^p=1. Initial value is an upper bound.
            L=np.minimum(A**(-1/p),(.75*p*t/A)**(1/(p-1)))
            def top(L):
                d=.75*t*L
                ln=np.log1p(-np.minimum(d,.99))
                def diff(m):
                    return np.where(d<.99,-np.expm1(m*ln),
                                    1-np.where(d>1,(-1 if m==p-1 else 1)*k,1)*abs(1-d)**m)
                return diff(p),diff(p-1)
            for _ in range(9):
                gap,m=top(L)
                h=A*L**(p-1)
                inc=(h*L-gap)/(p*(h-.75*t*(1-m)))
                L-=inc
            assert np.max(abs(inc/L))<1e-10
            gap,m=top(L)
            side_v=b*np.sign(side)*L[...,None]**(p-1)
            Z=(3*(1-m)-side_v.sum(-1))/4
            norm2=Z**2+.75*(side_v**2).sum(-1)-.25*side_v.sum(-1)**2
            return m,Z,L,norm2
        if offset>0:
            lo=np.zeros((n,1))
            hi=lo+1
            for _ in range(41):
                mid=(lo+hi)/2
                m,Z,_,_=geometry(mid)
                pos=m>offset*Z
                hi=np.where(pos,mid,hi)
                lo=np.where(pos,lo,mid)
            cut=(lo+hi)/2
            intervals=[(0,cut),(cut,1)]
        else:
            intervals=[(np.zeros((n,1)),1)]
        total=0.
        for left,right in intervals:
            # Cubic clustering at both ends of each integral.
            t=left+(right-left)*(a*a*(3-2*a))
            dt=(right-left)*6*a*(1-a)
            if np.all(left==0):
                dt*= (p-1)*(t/right)**(p-2)
                t=right*(t/right)**(p-1)
            m,Z,L,norm2=geometry(t)
            radius2=((1-t)*L)**2+(t*L+offset)**2
            proj=(1-t)*L**3*Z/m
            logterm=np.log(abs(m-offset*Z))-.5*np.log(norm2)-1.5*np.log(radius2)
            total+=w@((proj*logterm*dt)@w)
        return total # 3V f/(2 pi)
    return field

if __name__=='__main__':
    for n in (48,80,128):
        f=make_field(n)
        cross=brentq(lambda p:f(p,0.),3.70,3.80)
        print(n,'surface',cross,flush=True)
        def minimum(p):
            return minimize_scalar(lambda c:f(p,c),bounds=(.0005,.006),
                                   method='bounded',options={'xatol':2e-8})
        fold=brentq(lambda p:minimum(p).fun,3.72,3.76,xtol=1e-10)
        c=minimum(fold).x
        print('fold',fold,1+c,'side values',f(fold,.8*c),f(fold,1.2*c),flush=True)
        for p in [fold-.001,fold+.001,cross-.001,cross+.001]:
            print('p, surface, at fold height:',p,f(p,0.),f(p,c),flush=True)
    # Follow the two roots across the exterior fold and then the surface.
    for p in [3.744,3.749,3.754,3.755,3.757]:
        # For the near-surface branch, use the sign at zero to choose a side.
        edge = -.005 if f(p,0.)<0 else 0.
        near=brentq(lambda d:f(p,d),edge,0. if edge<0 else c,xtol=1e-10)
        far=brentq(lambda d:f(p,d),c,.03,xtol=1e-10)
        print('two heights',p,1+near,1+far,flush=True)
