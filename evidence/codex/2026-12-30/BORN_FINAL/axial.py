"""Surface crossings, low boxes/cylinders and speed. z is in units of half-height."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq, root

def setup(n):
    x,w = roots_legendre(n)
    a = (1+x)/2
    angle = np.pi*a/4
    def field(p,z,H=1,cylinder=False,dz=False):
        L = np.ones_like(a) if cylinder else (np.cos(angle)**p+np.sin(angle)**p)**(-1/p)
        W = w*L**2
        W /= W.sum()
        cut = 0 if z<=1 else (-np.expm1(-np.log(z)/(1-1/p)))**(1/p)
        total = 0
        for lo,hi in [(0,cut),(cut,1)]:
            if hi<=lo:
                continue
            for sign in [1,-1]:
                d = (hi-lo)*a**6/2
                r = lo+d if sign==1 else hi-d
                wt = w*3*d/a*2*r
                R = (r[:,None]*L/H)**2
                with np.errstate(divide='ignore'):
                    b = np.log1p(-r**p)
                    t = np.exp(b[:,None]/p)
                    u = np.log(z)+(1-1/p)*b
                    A = np.log(abs(np.expm1(u)))-np.log1p(np.exp(u))
                # Zero distance after rounding at a singular endpoint.
                A = np.where(np.isfinite(A),A,0.)
                B = 1.5*np.log1p(4*z*t/(R+(t-z)**2))
                if dz:
                    assert z==1 and 1<p<2
                    B = 3*((t+z)/(R+(t+z)**2)+(t-z)/(R+(t-z)**2))
                    A = 1/np.sinh(u)
                total += wt@(A+B@W)
        return total
    return field

if __name__ == '__main__':
    for n in (64,112):
        f = setup(n)
        for cyl in [False,True]:
            for h in [.6,.8]:
                print(n,'cylinder' if cyl else 'box',h)
                def G(p,z):
                    return f(p,z,h,cyl)
                print('crossing',brentq(lambda p:G(p,1),2,6))
                for p in [2,2.005,2.02,2.03,2.05,2.3,2.7]:
                    zs = np.r_[.7,.95,.99,.9999,1,1.000001,np.geomspace(1.001,120,80)]
                    vals = [G(p,z) for z in zs]
                    print(p,[brentq(lambda z:G(p,z),l,r)
                             for l,r,i,j in zip(zs,zs[1:],vals,vals[1:]) if i*j<0])
                if h==.8:
                    def eq(s):
                        p,z = s
                        return [G(p,z),(G(p,z+.00001)-G(p,z-.00001))/.00002]
                    sol = root(eq,[2.04,1.6])
                    assert sol.success
                    print('fold p,z',*sol.x)
    for n in (160,320):
        f = setup(n)
        p = brentq(lambda p:f(p,1),1.25,1.262)
        h = 1e-5
        dp = (f(p+h,1)-f(p-h,1))/(2*h)
        print(n,'p1, speed',p,-dp/f(p,1,dz=True))
