"""Audit estimate: same enclosure, but the sixth-order remainder is taken on m radial pieces of [0,R] with the exact non-negative weights."""
import numpy as np, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import v5r_u as V
R=1/16
def w(y0,y1):   # int_{y0}^{y1} K(y,R) dy, K=(1/4)int_{y/R}^1 (1-v^2)(vR-y)dv ; total R^2/60
    x,q=np.polynomial.legendre.leggauss(8);K=lambda y:sum(.25*(1-((1-y/R)/2*a+(1+y/R)/2)**2)*(((1-y/R)/2*a+(1+y/R)/2)*R-y)*b*(1-y/R)/2 for a,b in zip(x,q))
    return sum(K((y1-y0)/2*a+(y1+y0)/2)*b*(y1-y0)/2 for a,b in zip(x,q))
print('weight total*60/R^2',w(0,R)*60/R**2)
def U(ax,P,m):
    I=V.I;s,t=I(P[0],P[1]),I(P[2],P[3]);z=I(0.);c=((P[0]+P[1])/2,(P[2]+P[3])/2)
    lo,hi=V.S(V.core(ax,I(c[0]),I(c[1]),z,4));_,g=V.core(ax,s,t,z,4,True)
    for G,hw in zip(g,((P[1]-P[0])/2,(P[3]-P[2])/2)): q=V.S(G);b=max(abs(q[0]),abs(q[1]))*hw;hi+=b
    hi/=6;r5=V.S(V.core(ax,s,t,z,5));hi+=max(0,R*r5[1]/16)
    for i in range(m): r6=V.S(V.core(ax,s,t,I(R*i/m,R*(i+1)/m),6));hi+=max(0,w(R*i/m,R*(i+1)/m)*r6[1])
    return hi
for ax,j,l,s,t in((2,1,7,1.688,5.633),(2,1,7,2.099,5.824),(2,2,7,2.375,5.885),(2,2,7,2.649,5.915),(2,3,7,2.788,5.921),(2,3,7,3.199,5.918)):
    print((ax,j,l),(s,t),{n:[round(float(U(ax,V.cell(ax,j,l,n,min(int((s-1-.55*j)/.55*n),n-1),min(int((t-1-.625*l)/.625*n),n-1)),m)),3) for m in(1,2,4,8)] for n in(8,16)})
