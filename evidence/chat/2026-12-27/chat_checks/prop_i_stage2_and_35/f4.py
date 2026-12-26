# formula (4) at q3=0 against the limit E3/q3 (own quadrature at q3=2^-7,2^-8, extrapolated) and the known sphere values
import sys;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s35')
src=open('/home/claude/r_s2/own.py').read().split('bad=0')[0].replace('/home/claude/s2','/home/claude/s35');exec(src)
from stages34 import stage3_point,HALF;import plane4,math;from geometry import A,PI,mag_lo
from evaluate import point_polar
from fractions import Fraction as F
for i in (1,31,34):
    p=stage3_point(i);W,_,_=plane4.make(p,HALF,lambda:None);s,t=p['shape'];j=i%10
    b=PI/4 if j==4 else A(0);v=[]
    for h in (1/64,1/128):
        q=point_polar(s,t,A(1),A(math.acos(h)),b,True);v.append(E3(q,100)/float(q['q3']))
    lim=(4*v[1]-v[0])/3;print(i,'formula (4) minus own limit %.1e'%(float(W.mid())-lim),'halfwidth %.1e'%float(W.rad()),'' if i!=1 else 'contains pi^2/32: %s'%W.contains(PI*PI/32),flush=True)
