"""PRE_READ.md の閉じた式を、定義からの直接積分と比べ、境目を数値で求める。"""
import numpy as np
def J(l):
    b=l*l-1
    return 1. if b==0 else np.arctan(np.sqrt(b))/np.sqrt(b) if b>0 else np.arctanh(np.sqrt(-b))/np.sqrt(-b)
hz=lambda l:1.5*l*l*(1-J(l))/(l*l-1)-1/6
he=lambda l:.75*(l*l*J(l)-1)/(l*l-1)-1/6
Sz=lambda l:1.5*l*l*(l*l-1-2*np.log(l))/(l*l-1)**2-.5
Se=lambda l:(1+2*l-l*l)/(2*(1+l)**2)
def root(f,a,b):
    fa=f(a)
    for _ in range(80):
        m=(a+b)/2
        if f(m)*fa>0: a=m
        else: b=m
    return a
_u,_w=np.polynomial.legendre.leggauss(300); _u=(_u+1)/2; _w=_w/2
_p=(np.arange(256)+.5)*2*np.pi/256
def F(l,r,axis):
    """定義そのまま。q̂ を極にした球座標、1−s=2u² で k=0 付近を細かくとる。"""
    s=(1-2*_u**2)[:,None]; w=(_w*4*_u/2)[:,None]/256
    c=np.sqrt(1-s*s); a,b=c*np.cos(_p),c*np.sin(_p); s=s+0*a
    x,q=((a,b,s),(0,0,r)) if axis=='z' else ((s,a,b),(r,0,0))
    k=1-r*s; L=(1,1,l)
    d=np.sqrt(sum((L[i]*(x[i]-q[i]))**2 for i in range(3)))
    n=np.sqrt(sum((x[i]/L[i])**2 for i in range(3)))
    return float((w*k*np.log(d*n/k)).sum())
if __name__=='__main__':
    print('境目 hz=0:',root(hz,.1,.9),' Sz=0:',root(Sz,.1,.9),' Se=0:',root(Se,1.5,9),1+2**.5,' he=0:',root(he,1.5,30))
    for l in (.2,.4,.7,1.5,3.,7.):
        for ax,h,S in(('z',hz,Sz),('e',he,Se)):
            e=.02; f0=F(l,0,ax)
            d2=(16*(F(l,e,ax)-f0)-(F(l,2*e,ax)-f0))/12/e**2
            xs=np.array([.02,.01,.005,.0025])          # 差分商を 1, x log x, x, x² log x で当てる
            D=[(F(l,1,ax)-F(l,1-x,ax))/x for x in xs]
            M=np.stack([1+0*xs,xs*np.log(xs),xs,xs**2*np.log(xs)],1)
            print(f'λ={l} {ax}: h {h(l):+.7f} 直接 {d2:+.7f} | S {S(l):+.5f} 直接 {np.linalg.solve(M,D)[0]:+.5f}')
