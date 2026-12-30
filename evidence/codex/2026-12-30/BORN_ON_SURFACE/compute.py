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
  cut=0 if cube or z<=1 else (-np.expm1(-np.log(z)/(1-1/p)))**(1/p)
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
     with np.errstate(divide='ignore'):
      b=np.log1p(-r**p)
      t=np.exp(b/p)
      u=np.log(z)+(1-1/p)*b
      A=np.log(abs(np.expm1(u)))-np.log1p(np.exp(u))
     if z==1: A=np.where(r**p<1e-10,np.log((1-1/p)/2)+p*np.log(r),A)
     else: A=np.where(np.isfinite(A),A,0)
    R=(r[:,None]*L)**2
    B=1.5*np.log1p(4*z*np.asarray(t).reshape(-1,1)/(R+(np.asarray(t-z).reshape(-1,1))**2))
    total+=wt@(A+(B*W).sum(axis=1))
  return total
 return field
for n in [48,96,192]:
 f=setup(n)
 print(n,brentq(lambda p:f(p,1),2,10))
 print("below 2",brentq(lambda p:f(p,1),1.1,1.5),f(1.2,1),f(1.3,1))
 for p in [2,3,4,5.5,6,8,20,np.inf]:
  print(p,f(p,1) if p!=np.inf else '-',*[brentq(lambda z:f(p,z),l,h,xtol=1e-14) for l,h in ([(.01,1-1e-12),(1+1e-12,5)] if p>4 else [])])
