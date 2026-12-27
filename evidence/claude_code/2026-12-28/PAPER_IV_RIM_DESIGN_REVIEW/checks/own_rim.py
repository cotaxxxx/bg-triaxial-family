import numpy as np
from numpy.polynomial.legendre import leggauss
def grid(nm,nf):
    x,w=leggauss(nm); mu=(x+1)/2; w=w/2
    ph=2*np.pi*(np.arange(nf)+.5)/nf
    return mu[:,None],w[:,None]/nf*2,ph[None,:]   # <F> = (1/pi)∫∫F mu dmu dphi = sum w*2*mu/nf *F
def fG(g):
    # f=arccos^2, G=-g f' , Gd = g G'
    t=np.arccos(g+0j) if np.iscomplexobj(g) else np.arccos(np.clip(g,-1,1))
    s2=1-g*g; s=np.sin(t)
    with np.errstate(all='ignore'):
        tos=np.where(abs(t)<1e-4,1+t*t/6,t/np.where(s==0,1,s))
        # G=2 g t/s ; dG/dg = 2 t/s + 2g d(t/s)/dg ; d(t/s)/dg = (g t/s -1)/s^2
        d=np.where(abs(t)<1e-2,-1/3.-(2/15.)*t*t,(g*tos-1)/np.where(s2==0,1,s2))
    f=t*t; G=2*g*tos; Gd=g*(2*tos+2*g*d)
    return f,G,Gd
def parts(beta,y,z,nm=60,nf=200):
    mu,w,ph=grid(nm,nf); c,s=np.cos(beta),np.sin(beta)
    rt=np.sqrt(1-mu*mu); w1=-mu*np.ones_like(ph); w2=rt*np.cos(ph); w3=rt*np.sin(ph)
    wx=c*w1-s*w2; wy=s*w1+c*w2
    qx,qy=c,s
    X=qx+2*mu*wx; Y=qy+2*mu*wy; Z=2*mu*w3
    P=wx**2+y*y*wy**2+z*z*w3**2; N2=X**2+Y**2/y**2+Z**2/z**2
    g=mu/np.sqrt(P)/np.sqrt(N2); f,G,Gd=fG(g)
    Mq=X*qx+Y*qy/y**2
    om=y*y*wx*wy/P-X*Y/N2
    W=w*mu
    Ex=(W*(X*(G-f)-G*mu*2*mu*mu*2*wx/(4*mu*mu*P)*1)).sum()  # k G v_x/|Lv|^2 = 2mu^2*G*2mu wx/(4mu^2 P)= mu G wx/P
    Ex=(W*(X*(G-f)-mu*G*wx/P)).sum(); Ey=(W*(Y*(G-f)-mu*G*y*y*wy/P)).sum()
    R=(W*((G-f)*Mq+mu*mu/P*G)).sum()
    D=(W*((Gd+G)*Mq*om+(mu*mu/P)*(2*G+Gd)*y*y*wx*wy/P-g*g*Gd*X*Y+(G-f)*(X*qy+Y*qx))).sum()
    return Ex,Ey,R,D
