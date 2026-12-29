"""A_i(s)、取り分、勾配、∂_t A_i(s)。a = 半軸の対数。浮動小数の補助。"""
import numpy as np
# Gauss-Legendre in x, y=exp-type substitution
xg,wg=np.polynomial.legendre.leggauss(400)
T=np.sinh(3.2*xg)*1.0; 
Y=np.exp(np.pi/2*np.sinh(3.2*xg)*1.0); DY=wg*3.2*np.cosh(3.2*xg)*np.pi/2*Y
def A(i,s,l):
    d=len(l); r2=(l/l[i])**2
    p=np.ones_like(Y)
    for j in range(d):
        if j!=i: p=p/np.sqrt(1+r2[j]*Y)
    return d/2*np.sum(DY*(1+Y)**(-(d+1)/2)*(1+(1-s)*Y)**(d/2-1)*p)
def pi(l): return np.array([A(i,0,l)/len(l) for i in range(len(l))])
def g(a): 
    l=np.exp(a); return pi(l)-pi(1/l)
def C(i,a): return A(i,0,np.exp(a))-1/len(a)
def S(i,a): return A(i,1,np.exp(a))-1/(len(a)-1)
def dA(i,s,a,G=None):
    l=np.exp(a); d=len(l); G=g(a) if G is None else G; r2=(l/l[i])**2
    p=np.ones_like(Y)
    for j in range(d):
        if j!=i: p=p/np.sqrt(1+r2[j]*Y)
    N=(1+Y)**(-(d+1)/2)*(1+(1-s)*Y)**(d/2-1)*p
    return d/2*sum(np.sum(DY*N*r2[j]*Y/(1+r2[j]*Y))*(G[j]-G[i]) for j in range(d))
