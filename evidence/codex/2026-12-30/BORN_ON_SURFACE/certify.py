# Integer bounds and correctly rounded Decimal.ln (Python 3)
from decimal import Decimal as D, getcontext
getcontext().prec=40
N=1024
def floor_root(x,k):
 l,h=0,N*2
 while h-l>1:
  m=(l+h)//2
  if m**k<=x:l=m
  else:h=m
 return l
for k in range(8,16):
 # p in [k/4,(k+1)/4], L^2 <= M/N
 M=1+floor_root(N**(k+1)*2**(k+1-8),k+1)
 S=D(0)
 for i in range(1,N+1):
  # ceil N*(i/N)^(k/4)
  j=min(N,1+floor_root(i**k//N**(k-4),4))
  T=floor_root((N-j)**4*N**(k-4),k)
  b=i*i*M+(N-T)**2*N
  S+=(2*i-1)*D(3)/2/N**2*(D(b+4*T*N*N).ln()-D(b).ln())
 margin=S-D(k+1)/8-D(2*k).ln()+D(k-4).ln()
 print(k,margin)
 assert margin>D('.05')
