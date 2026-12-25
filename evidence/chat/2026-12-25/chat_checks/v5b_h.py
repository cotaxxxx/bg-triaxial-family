"""Audit estimate for (2,3,7,0), (2,2,7,0): shape cells on which sampled H (r in (0,R]) has one sign, by margin of |H| (floats, corners and midpoints)."""
import os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import v5r_u as V, v4_points_quad as Q
for j in(1,2,3):
    for n in(8,16):
        a=[]
        for i in range(n):
            for k in range(n):
                P=V.cell(2,j,7,n,i,k);v=[]
                for s in P[:2]:
                    for t in P[2:]:
                        for r in(.004,1/16): g,e=Q.val(2,s,t,r);v.append(g/r)
                a.append((min(v),max(v)))
        a=np.array(a);one=(a[:,0]>0)|(a[:,1]<0);w=a[:,1]-a[:,0];m=np.where(a[:,0]>0,a[:,0],-a[:,1])
        print((2,j,7),'n',n,'one-signed',int(one.sum()),'of',n*n,'; margin > width/2:',int((m>w/2).sum()),'mixed',int((~one).sum()),'typical width %.4f'%np.median(w),flush=True)
