import numpy as np
from v4_design_pole import g12,quad
def polar(P=16,q=12,Pp=8):
    x,w=np.polynomial.legendre.leggauss(q)
    def comp(a,b,n):
        e=np.linspace(a,b,n+1);return np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(n)]),np.concatenate([(e[i+1]-e[i])/2*w for i in range(n)])
    a,wa=comp(0,np.pi,P);p,wp=comp(0,np.pi/2,Pp);A,Ph=np.meshgrid(a,p,indexing='ij');return 2*np.sin(A.ravel()/2),Ph.ravel(),np.outer(wa*np.sin(a)/2,wp/(np.pi/2)).ravel()
Qi=polar();Qp=quad(40,10,3.,16); val=lambda ax,s,t,r:g12(ax,s,t,r,Qp if r>.7 else Qi)
