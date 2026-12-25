"""Audit estimate: CPU seconds of the leading stage on axis 2, l=7, k=0 (eight pieces), depths 8/11/14."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import v5r_u as V, v5b_plan as P
for j,w10,pan in((1,.05,54),(2,.10,65),(3,.19,75)):
    cells=[(i,k) for i in range(8) for k in range(8)];out=[];tot={}
    c10=pan*100*4.3e-4;c14=pan*196*4.3e-4;T=0
    for n in(8,16,32):
        nx=[];q14=0
        for i,k in cells:
            u=P.Uup(2,V.cell(2,j,7,n,i,k),8);T+=c10
            if u+w10>=0:
                T+=c14;q14+=1
                if u+7e-4>=0: nx+=[(2*i+a,2*k+b) for a in(0,1) for b in(0,1)]
        out.append((n,len(cells),q14,len(nx)//4));cells=nx
        if not nx or len(nx)>300: break
    print((2,j,7),'(shape,cells,to q14,open)',out,'dev-box s %.0f'%T,'research PC s at 4..5 times: %.0f..%.0f'%(T/5,T/4),flush=True)
