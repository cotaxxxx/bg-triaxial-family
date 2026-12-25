"""Audit estimate (floats): cost of the leading stage of the v5 bundle on boundary parents, with the bundle's schedule (depth 8, 11, 14), and what an early H test would save."""
import numpy as np, sys, os, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import v5r_u as V, v4_points_quad as Q
R=1/16
def T(a):
    z=a/R;h=1-z;return R*R*((1-z*z)*h**3/3-z*h**4/2-h**5/5)/8
def Uup(ax,P,m):
    I=V.I;s,t=I(P[0],P[1]),I(P[2],P[3]);z=I(0.);c=((P[0]+P[1])/2,(P[2]+P[3])/2)
    lo,hi=V.S(V.core(ax,I(c[0]),I(c[1]),z,4));_,g=V.core(ax,s,t,z,4,True)
    for G,hw in zip(g,((P[1]-P[0])/2,(P[3]-P[2])/2)): q=V.S(G);hi+=max(abs(q[0]),abs(q[1]))*hw
    hi=hi/6+max(0,R*V.S(V.core(ax,s,t,z,5))[1]/16)
    for i in range(m): hi+=max(0,(T(R*i/m)-T(R*(i+1)/m))*V.S(V.core(ax,s,t,I(R*i/m,R*(i+1)/m),6))[1])
    return hi
def Hsign(ax,P):   # is H of one sign on P x [0,R]?  exact range at corners, optimistic
    v=[];
    for s in P[:2]:
        for t in P[2:]:
            for r in(.004,R): g,e=Q.val(ax,s,t,r);v.append(g/r)
    return min(v)>0 or max(v)<0
if __name__=="__main__":
    print('T(0)*60/R^2',T(0)*60/R/R)
    W10,W14=.062,.00025
    for ax,j,l,m,c10,c14 in((2,1,7,8,.85,1.7),(2,2,7,8,.85,1.7),(2,0,7,1,.35,.6),(1,0,4,1,.35,.6)):
        cells=[(8,i,k) for i in range(8) for k in range(8)];tot=0;boxes=511;sav=0;res=[]
        for n,step in((8,56),(16,112),(32,None)):
            if n==32 and m==1: break
            nxt=[];ok10=ok14=trivial=0
            for _,i,k in cells:
                P=V.cell(ax,j,l,n,i,k);u=Uup(ax,P,m);tr=Hsign(ax,P);trivial+=tr
                c=c10 if u+W10<0 else c10+c14;tot+=c;sav+=c if tr else 0
                if u+W10<0: ok10+=1
                elif u+W14<0: ok14+=1
                else: nxt+=[(2*n,2*i+a,2*k+b) for a in(0,1) for b in(0,1)];boxes+=step or 0
            res.append((n,len(cells),'q10',ok10,'q14',ok14,'fail',len(nxt)//4,'H already one-signed',trivial));cells=nxt
            if len(cells)>400: res.append('stop');break
        print((ax,j,l),res,'CPU s about',round(tot),'of which on H-decided shapes',round(sav),'boxes at least',boxes,flush=True)
