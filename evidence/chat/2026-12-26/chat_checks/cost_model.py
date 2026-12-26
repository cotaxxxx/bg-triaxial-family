"""Own recomputation of the point counts of the P design from (M, strip) and what drives the cost.  Floats; no kernel values."""
from math import *
L_=lambda n:1+2*log(n)/pi
rad=[0,.25,.75,1-2**-10,1]
def cnt(M,R,L,step=1,tol=768):
    n=step
    while 4*tol*M*L>=R**(n-1)*(R-1): n+=step
    return n,L*L_(n)
rho=lambda y:y+sqrt(1+y*y)
def pts(j,M,al=.9*pi/2,f=.9,tol=768,top=1-2**-10):
    r=[0,.25,.75,top,1];nt,L=cnt(M[0],rho(2*al/log(6)),1,1,tol);ns,L=cnt(M[1],rho(2*al/log(3.2)),L,1,tol);N=0
    for k in range(ns):
        s=exp((1+cos(pi*(2*k+1)/(2*ns)))*log(3.2)/2);ne,F=1,L
        if j<3:
            a,b=(-atanh(.25) if j==0 else atanh(r[j])),atanh(r[j+1]);ne,F=cnt(M[2],rho(2*f*atan(1/s)/(b-a)),L,1 if j else 2,tol)
        nz,F=cnt(M[3],exp(2*f*atanh(1/s)) if s>1.0000001 else 1e6,F,1,tol);N+=nt*(ne if j else ne//2)*nz
    return N
A=[[1200869,1227732,78601,945911],[132027,138930,15910,109766],[73813,77068,4520,59162],[73682,76915,1,59034]]
A=[[x/1024 for x in r] for r in A]
def hours(N,sec): return sum(n*s for n,s in zip(N,sec))/3600
N=[pts(j,A[j]) for j in range(4)];print('reported bounds: points',N,'sum',sum(N),'hours at 3/2.1/6/2.1 s %.2f'%hours(N,(3,2.1,6,2.1)),', G at 1.35 s %.2f'%hours(N,(3,2.1,1.35,2.1)))
for lab,g in(('all bounds /8',lambda M:max(1,M/8)),('all bounds /64',lambda M:max(1,M/64)),('all bounds = 4',lambda M:4)):
    N=[pts(j,[g(m) for m in A[j]]) for j in range(4)];print(lab,N,'hours %.1f / G at 1.35 s %.1f'%(hours(N,(3,2.1,6,2.1)),hours(N,(3,2.1,1.35,2.1))))
print('G seconds per point that just meets 96 h with the reported bounds: %.2f'%((96*3600-17121*3-23133*2.1-1375*2.1)/78144))
print('--- with part 2: G stops at 1-2^-7, F computed twice (r=1 and one more layer)')
for lab,g in(('Astra point bounds',lambda M:M),('8 times larger',lambda M:8*M),('8 times smaller',lambda M:max(1,M/8))):
    B=[[g(m) for m in r] for r in A];N=[pts(j,B[j],top=1-2**-7) for j in range(4)];N[3]*=2;print(lab,N,{x:round(hours(N,(3,2.1,x,2.1)),1) for x in(1,1.35,2,3,3.5,6)})
