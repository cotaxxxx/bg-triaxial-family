import numpy as np, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import v5r_u as V, v5_design_quad as Q
def HE(ax,s,t,r): g,e=Q.val(ax,s,t,r);return g/r,e
for ax,j,l in((2,0,7),(2,1,7),(2,2,7),(2,3,7)):
    # A on a grid, curve position in t for each s
    out=[]
    for a in np.linspace(0,1,5):
        s=1+.55*(j+a);f=lambda t:HE(ax,s,t,.004)[1];lo,hi=1+.625*l,1+.625*(l+1);y0,y1=f(lo),f(hi)
        if y0*y1<0:
            for _ in range(18):
                m=(lo+hi)/2
                if f(m)*y0>0: lo=m
                else: hi=m
            tr=[]
            for r in(.01,1/32,1/16): H,e=HE(ax,s,lo,r);tr.append(round((e-H)/(2*r*r),3))
            row=[]
            for n in(8,16,32,64):
                i=min(int((s-1-.55*j)/.55*n+1e-9),n-1);k=min(int((lo-1-.625*l)/.625*n+1e-9),n-1);P=V.cell(ax,j,l,n,i,k);row.append((n,[round(float(V.U(ax,P,0.,R)[1]),3) for R in(1/16,3/64,1/32,1/64)]))
            out.append((round(s,3),round(lo,3),'true U at r=.01,1/32,1/16',tr,'U upper for R=1/16,3/64,1/32,1/64',row))
        else: out.append((round(s,3),'no A=0 in tile: A at ends',round(y0,4),round(y1,4)))
    print((ax,j,l));[print('  ',*o) for o in out];sys.stdout.flush()
