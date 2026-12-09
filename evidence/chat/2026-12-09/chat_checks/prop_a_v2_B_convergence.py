import sys; sys.argv=['x']
exec(open('/tmp/v2ref.py').read().split("R='/home")[0])
import numpy as np
def Bfit(ax,s,t,P,h,q=20):
    rs=np.array([1,2,3,4])*h; y=np.array([e1(r,ax,s,t,P,q)/r for r in rs])
    M=np.vstack([rs**0,rs**2,rs**4,rs**6]).T; c=np.linalg.solve(M,y); return c
for P in (60,120,240):
    for h in (0.01,0.02,0.04):
        c=Bfit(1,3.2,6.0,P,h); print("P=%3d h=%.2f  A=%.8f B=%+.6f C=%+.3f D=%+.1f"%(P,h,*c))
