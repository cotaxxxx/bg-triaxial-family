import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import v5r_u as V, v5b_plan as P
u=[P.Uup(2,V.cell(2,3,7,8,i,k),8) for i in range(8) for k in range(8)]
print('(2,3,7) shape 1/8, U upper min/max',round(min(u),3),round(max(u),3),'open',sum(x+7e-4>=0 for x in u),flush=True)
for ax,j,l in((1,1,1),(1,2,0),(1,1,0),(2,0,6),(1,0,4)):
    cells=[(i,k) for i in range(8) for k in range(8)];T=0;out=[];box=511
    w=.05;pan=45;c10=pan*100*1.75e-4;c14=pan*196*1.75e-4
    for n in(8,16):
        nx=[];q=0
        for i,k in cells:
            x=P.Uup(ax,V.cell(ax,j,l,n,i,k),1);T+=c10
            if x+w>=0:
                q+=1;T+=c14
                if x+7e-4>=0: nx+=[(2*i+a,2*k+b) for a in(0,1) for b in(0,1)]
        out.append((n,len(cells),q,len(nx)//4));cells=nx
        if not nx: break
        if n==8: box+=14*len(nx)
    print((ax,j,l),out,'boxes',box,'research PC s about %.0f..%.0f'%(T/5,T/4),flush=True)
