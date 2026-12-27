# the restricted five-direction polynomials against my own quadrature at random shapes and positions; and their retained terms
import sys,json,random,math;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/m1')
import tickets as T,mesh,maps,poly5 as P,numpy as np;from fractions import Fraction as F;from pathlib import Path;from geometry import A,aa
exec(open('/home/claude/r_s2/own.py').read().split('bad=0')[0].replace('/home/claude/s2','/home/claude/m1'))
from evaluate import point_cut,point_polar
plan=T.plan(T.noop);T.init('/tmp/face/tickets',plan,'rehearsal','/tmp/b2/kernel.so');random.seed(5);mx=0;n=0;terms={}
cheb=lambda n,x:np.cos(np.arange(n)*math.acos(max(-1,min(1,x))))
for (i,j),(g,iv) in T.PARENTS.items():
    s0,s1=1+.55*i,1+.55*(i+1);t0,t1=1+.625*j,1+.625*(j+1);lo,hi=[(1,2.25),(2.25,6)][g]
    for name in ('L05','U05'):
        R=T.load(('restrict',i,j,name));terms.setdefault(name,[]).append(int((np.abs(R)>=4096).sum()));tr,rs=T.extras(R);tail=float(F(int(np.abs(R[np.abs(R)<4096]).sum()),P.SCALE));terms.setdefault('extra error in units of eps',[]).append((float(tr+rs)+tail)*16)
        for _ in range(4):
            s=random.uniform(s0,s1);t=random.uniform(t0,t1);X=random.uniform(.02,.98);z=random.uniform(-.98,.98)
            # parent coordinates: log-affine inside the parent interval
            xs=2*(math.log(s)-math.log(s0))/(math.log(s1)-math.log(s0))-1;xt=2*(math.log(t)-math.log(t0))/(math.log(t1)-math.log(t0))-1
            v=R.astype(float)/2.0**48
            for x in (xs,xt,X,z):v=np.tensordot(cheb(v.shape[0],x),v,axes=(0,0))
            B=maps.bounds_i(g,16);beta=A(z).acos()/2
            if name[0]=='L':p=point_cut(aa(F(s)),aa(F(t)),maps.forward(g,16,'A',aa(F(X))),1-aa(5*B['w']),beta,False) if False else None
            S,U=F(s),F(t)
            if name[0]=='L':p=point_cut(S,U,maps.forward(g,16,'A',aa(F(X))),1-aa(5*B['w']),beta,False)
            else:p=point_polar(S,U,1-aa(5*B['v']),maps.forward(g,16,'L',aa(F(X))),beta,False)
            d=abs(E3(p,70)/float(p['q3'])-float(v));mx=max(mx,d);n+=1
            if d>1/16:print('differs',i,j,name,d)
print('compared',n,'largest difference %.2e = %.1e of eps'%(mx,mx*16));print({k:(min(v),max(v)) for k,v in terms.items()})
