"""Audit estimate (floats, no guarantee): sup of U and of the fourth derivative over the centre parents k=0..3, both axes, on a grid."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, v4_points_quad as Q, v5r_u as V
I=V.I
S=np.linspace(1,3.2,17);T=np.linspace(1,6,17)
for ax in(1,2):
    for lo,hi in((0,.0625),(.0625,.125),(.125,.1875),(.1875,.25)):
        U=[];H=[]
        for s in S:
            for t in T:
                for r in(max(lo,.02),(lo+hi)/2,hi):
                    g,e=Q.val(ax,s,t,r);h=g/r;U.append(((e-h)/(2*r*r),s,t,r))
        print('axis',ax,'r',lo,hi,'max U',tuple(round(float(x),4) for x in max(U)),flush=True)
def e4(ax,s,t,r): return V.S(V.core(ax,I(s),I(t),I(r),4))[1]
for ax in(1,2):
    for r in(0,.0625,.125,.1875,.25):
        try: print('axis',ax,'r',r,'max fourth derivative',max((round(float(e4(ax,float(s),float(t),r)),3),round(float(s),2),round(float(t),2)) for s in S[::2] for t in T[::2]),flush=True)
        except Exception as x: print('e4',ax,r,repr(x));break
