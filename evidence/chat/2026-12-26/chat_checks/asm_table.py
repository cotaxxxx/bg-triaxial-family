"""Float check of the six-region table: signs of A,T and the number of sign changes of H, on a grid of shapes."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, v4_points_quad as Q
from collections import Counter
C=Counter();W={(1,1,1,1):(0,0),(1,-1,1,1):(1,0),(-1,-1,1,1):(0,0),(1,-1,1,-1):(1,1),(-1,-1,1,-1):(0,1),(-1,-1,-1,-1):(0,0)}
R=np.r_[.02,.1:.96:.1,.97,1.];bad=0;mn=9
for y in np.linspace(5/16,1,18):
    for z in np.linspace(1,6,18):
        k=[];n=[]
        for ax in(1,2):
            h=np.array([Q.val(ax,1/y,z,r)[0]/r for r in R]);s=np.sign(h);k+=[int(s[0]),int(s[-1])];n.append(int((s[1:]!=s[:-1]).sum()))
        k=tuple(k);C[k,tuple(n)]+=1;bad+=W.get(k)!=tuple(n)
print('grid 324 shapes, off the table',bad);[print(k,v) for k,v in sorted(C.items(),reverse=True)]
print('sphere A',Q.val(1,1,1,.02)[0]/.02,'4/3 ; T',Q.val(1,1,1,1.)[0],np.pi**2/32)
