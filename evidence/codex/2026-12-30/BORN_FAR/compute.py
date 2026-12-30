import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
def setup(n):
 x,w=roots_legendre(n)
 v=(1+x)/2
 a=np.pi*v/4
 def field(p,z):
  cube=np.isinf(p)
  L=1/np.cos(a) if cube else (np.cos(a)**p+np.sin(a)**p)**(-1/p)
  W=w*L**2
  W/=sum(W)
  cut=0 if cube or p==1 or z<=1 else (-np.expm1(-np.log(z)/(1-1/p)))**(1/p)
  total=0
  for lo,hi in [(0,cut),(cut,1)]:
   if hi<=lo: continue
   for sign in [1,-1]:
    d=(hi-lo)*v**6/2
    r=lo+d if sign==1 else hi-d
    wt=w*3*d/v*2*r
    if cube:
     t=1
     A=np.log(abs(1-z)/(1+z))
    else:
     with np.errstate(divide='ignore',invalid='ignore'):
      b=np.log1p(-r**p)
      t=np.exp(b/p)
      u=np.log(z)+(1-1/p)*b
      A=np.log(abs(np.expm1(u)))-np.log1p(np.exp(u))
     if p==1: A=np.log(abs(1-z)/(1+z))
     elif z==1: A=np.where(r**p<1e-10,np.log((1-1/p)/2)+p*np.log(r),A)
     else: A=np.where(np.isfinite(A),A,0)
    R=(r[:,None]*L)**2
    B=1.5*np.log1p(4*z*np.asarray(t).reshape(-1,1)/(R+(np.asarray(t-z).reshape(-1,1))**2))
    total+=wt@(A+(B*W).sum(axis=1))
  return total
 return field
for n in [64,128,256]:
 f=setup(n)
 p0=brentq(lambda p:f(p,1),1.1,1.5)
 print(n,p0,f(1.28,1),f(1.3,1))
 for p in [1,1.1,1.25,1.26,1.3,1.5,1.8,1.9,1.95,1.99,1.999,5.3,6,10,np.inf]:
  grid=np.r_[np.linspace(.02,.98,20),1-10.**np.arange(-2.,-8.,-1),1+10.**np.arange(-7.,-1.),np.geomspace(1.02,200 if p==1.999 else 25,45)]
  vals=[f(p,z) for z in grid]
  roots=[brentq(lambda z:f(p,z),l,h) for l,h,i,j in zip(grid,grid[1:],vals,vals[1:]) if i*j<0]
  print(p,roots)
for n in [384,512,768]:
 f=setup(n)
 print(n,brentq(lambda p:f(p,1),1.24,1.27,xtol=1e-14))
