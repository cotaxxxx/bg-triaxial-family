# interior: position of the middle-axis pair and the two exponents there (float)
from own_rim import *
def inter(q,L,n=140,m=280):
    q=np.array(q,float); L=np.array(L,float); r=np.linalg.norm(q); e1=q/r; e2=np.array([-e1[1],e1[0],0]); e3=np.array([0,0,1.])
    x,wt=leggauss(n); # c = w.e1 in [-1,1]; cluster near 0
    d=np.sqrt(1-r*r); sm=np.arcsinh(1/d); c=d*np.sinh(sm*x); wt=wt*sm*np.sqrt(d*d+c*c)/2
    ph=2*np.pi*(np.arange(m)+.5)/m; rt=np.sqrt(np.clip(1-c*c,0,1))
    w=c[:,None,None]*e1+rt[:,None,None]*(np.cos(ph)[None,:,None]*e2+np.sin(ph)[None,:,None]*e3)
    s=np.sqrt((r*c)**2+1-r*r); t=(s-r*c)[:,None]; xi=q+t[...,None]*w
    P=((L*w)**2).sum(-1); N=np.sqrt(((xi/L)**2).sum(-1)); g=np.minimum(1,s[:,None]/np.sqrt(P)/N); f,G,Gd=fG(g)
    W=wt[:,None]/m*t*t/s[:,None]
    return [(W*(xi[...,i]*(G-f)-s[:,None]*G*L[i]**2*w[...,i]/P)).sum() for i in range(2)]
if __name__=="__main__":
    b=.7;q=.9*np.array([np.cos(b),np.sin(b),0]); print("chk",inter(q,(1,.6,2.)))
    for y,z in ((.98,3),(.95,3),(.9,2.4),(.9,3),(.9,4),(.8,2.5),(.8,3),(.76,3),(.7,2.5),(.7,2.7),(.66,2.4),(.9,4.2),(.97,4.5)):
        L=(1,y,z); lo,hi=.02,.995; f=lambda r:inter([r,0,0],L)[0]
        if not(f(lo)>0>f(hi)): print(y,z,"no pair",f(lo),f(hi)); continue
        for _ in range(30):
            m=(lo+hi)/2
            if f(m)>0: lo=m
            else: hi=m
        r=lo; h=1e-3; exx=(f(r+h)-f(r-h))/2/h; eyy=inter([r,h,0],L)[1]/h
        g=lambda r:inter([0,r,0],L)[1]; print(y,z,"rho_x %.3f"%r,"lx %.4f ly %.4f"%(-exx,-eyy/y**2),"cusp" if -exx< -eyy/y**2 else "smooth", "short pair", g(.02)>0>g(.995))
