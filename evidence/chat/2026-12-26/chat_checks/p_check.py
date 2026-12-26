"""Audit check of the Proposition P plan derivations. Own float quadrature.  C by three routes; sign of C on D."""
import numpy as np
gx,gw=np.polynomial.legendre.leggauss(60)
tau=(gx+1)/2;tw=gw/2
TH=np.pi*tau**2;WT=2*np.pi*tau*tw*np.sin(TH)/2
NP=96;PH=2*np.pi*(np.arange(NP)+.5)/NP
def nodes(e,f,h):   # polar axis e
    c=np.cos(TH)[:,None];s=np.sin(TH)[:,None]
    z=c[...,None]*e+s[...,None]*(np.cos(PH)[None,:,None]*f+np.sin(PH)[None,:,None]*h)
    return z,(WT[:,None]*np.ones(NP)/NP)
def core(L,xi,v):
    z=L*v;D=np.sqrt((z*z).sum(-1));m=xi/L;S=np.sqrt((m*m).sum(-1));u=z/D[...,None];n=m/S[...,None];g=np.clip((u*n).sum(-1),0,1);return D,S,u,n,g
def FG(g):
    th=np.arccos(g);sn=np.sin(th);sm=th<1e-4
    P0=np.where(sm,2+th**2/3,2*th/np.where(sm,1,sn));F2=np.where(sm,2/3,2*(sn-th*g)/np.where(sm,1,sn)**3)
    return th*th,P0,g*P0,P0-g*F2   # F,P0,G,G'
E3=np.array([0,0,1.])
def allC(s,t,i,r,w,na=6):
    L=np.array([1,s,s*t]);b=np.arctan(w);I=np.eye(3);j=1-i
    a=np.cos(b)*I[i]+np.sin(b)*I[j];p=-np.sin(b)*I[i]+np.cos(b)*I[j];q=r*a
    xi,W=nodes(a,p,E3);v=xi-q;D,S,u,n,g=core(L,xi,v);k=(xi*v).sum(-1);F,P0,G,Gp=FG(g)
    B=k*G*(u[...,0]*u[...,1]-n[...,0]*n[...,1]);T=(W*B).sum()
    grad=[]
    for m in range(3):
        za=-L*I[m];ua=(za-u*(u@za)[...,None])/D[...,None];grad.append((W*(-xi[...,m]*F-k*P0*(ua*n).sum(-1))).sum())
    x,y=q[0],q[1];d=s-1/s
    R=(x*grad[0]+y*grad[1])/r**2
    C1=(grad[1]/y-grad[0]/x)/d if w>0 and s>1 else np.nan;C2=T/(x*y) if w>0 else np.nan
    # rotation quotient
    ax,aw=np.polynomial.legendre.leggauss(na);C3=0
    for aa,ww in zip((ax+1)/2,aw/2):
        om=aa*w;bb=np.arctan(om);A=np.cos(bb)*I[i]+np.sin(bb)*I[j];pp=-np.sin(bb)*I[i]+np.cos(bb)*I[j]
        xi,W=nodes(A,pp,E3);v=xi-r*A;D,S,u,n,g=core(L,xi,v);k=(xi*v).sum(-1);F,P0,G,Gp=FG(g)
        Om=(np.outer(I[j],I[i])-np.outer(I[i],I[j]))/(1+om*om)
        X=L*(v@Om.T)/D[...,None];ud=X-u*(u*X).sum(-1)[...,None];Y=(xi@Om.T)/L/S[...,None];nd=Y-n*(n*Y).sum(-1)[...,None]
        gd=(ud*n).sum(-1)+(u*nd).sum(-1);M=u[...,0]*u[...,1]-n[...,0]*n[...,1];Md=ud[...,0]*u[...,1]+u[...,0]*ud[...,1]-nd[...,0]*n[...,1]-n[...,0]*nd[...,1]
        dB=k*(Gp*gd*M+G*Md);C3+=ww*(W*dB).sum()
        h=np.sqrt((v*v).sum(-1));K=s*t
        global mx;mx=max(mx,(abs(dB)/((4*np.pi+4)*K*h)).max(),(abs(ud).max()/K),(abs(k*G*M)/(np.pi*h)).max())
    return C1,C2,C3*(1+w*w)/r**2,R
mx=0
if __name__=='__main__':
    print('three routes for C (gradient, T12/xy, rotation), R')
    for a in((1.3,2.,0,.5,.4),(3.2,6.,1,.8,.7),(2.,4.,0,.97,.05),(1.2,2.1,0,1.,.03),(2.9,5.7,1,1.,1.),(1.5,1.,1,.3,.5)): print(a,['%.8f'%v for v in allC(*a)])
    print('largest ratio to the stated bounds (must be <=1): %.3f'%mx)
    best=[];Rr=[]
    for s in(1.,1.02,1.1,1.3,1.55,1.8,2.1,2.4,2.65,2.9,3.2):
        for t in(1.,1.3,1.6,2.,2.3,3.,4.,4.7,5.4,6.):
            for i in(0,1):
                for r in(.05,.25,.5,.75,.9,.97,1.):
                    for w in(0.,.03,.25,.6,1.):
                        c=allC(s,t,i,r,w,4 if w else 1);best.append((c[2],s,t,i+1,r,w,c[3]))
    best.sort();print('points',len(best),'min C',best[:8],'max',best[-1])
    print('min C by r',{r:round(min(b[0] for b in best if b[4]==r),4) for r in(.05,.25,.5,.75,.9,.97,1.)})
