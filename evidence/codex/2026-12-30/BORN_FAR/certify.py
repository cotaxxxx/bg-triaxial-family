from flint import arb as R,ctx
ctx.prec=80
def lower(p,N=512,M=64):
 a=1-1/p
 def L(j):
  h=R.pi()*j/(4*M)
  return 1/(h.cos()**p+h.sin()**p)**(2/p) if j else R(1)
 l=[L(j) for j in range(M+1)]
 den=sum(l[:-1])
 A=( (2/a).log()+p*(R(N).log()+R(1)/2) )/N**2
 B=R(0)
 for i in range(1,N):
  r=R(i)/N
  u=1-r**p
  w=u**a
  A+=(2*i+1)*((1+w)/(1-w)).log()/N**2
  t=u**(1/p)
  B+=(2*i-1)*sum(l[j+1]*(1+4*t/(r*r*l[j]+(1-t)**2)).log() for j in range(M))/N**2
 return 3*B/(2*den)-A
for k in range(128,200,2):
 g=lower(R(k)/100)
 print(k,g,flush=True)
 assert g>R(5)/100
