"""Audit estimate (floats): near the round corner s=t=1, which rules can hold for k>=4 now that nothing is inherited."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import v4_points_quad as Q
for ax in(1,2):
    for s,t in((1,1),(1.001,1.001),(1.27,1.3),(1.55,1.625)):
        o=[]
        for r in(.25,.375,.5,.625,.75,.875,.95):
            g,e=Q.val(ax,s,t,r);h=g/r;o.append((r,round(h,3),round(e,3),round((e-h)/(2*r*r),3)))
        print(ax,s,t,o)
