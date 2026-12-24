from common_kernel_ck import *
def jets(ax,s,t,r,P=24,q=8):      # signed / absolute integrals of derivatives up to order 2 of e'' and of H=e'/r
    pass
    keep={}
    pass
    # recompute J with the same code path, returning the raw jet
    w,ww=nodes(0,2,P,q,1.5); ph,wp=nodes(0,np.pi/2,P//2,q,1.0)
    W,Ph=[z.ravel() for z in np.meshgrid(w,ph,indexing='ij')]; wt=np.outer(ww*w/2,wp/(np.pi/2)).ravel(); n=W.size
    i=ax-1;j=(i+1)%3;k=(i+2)%3; mu=1-W*W/2; tr=W*np.sqrt(1-W*W/4); xi=[None]*3; xi[i]=mu; xi[j]=tr*np.cos(Ph); xi[k]=tr*np.sin(Ph)
    S=con(s,n);S[POS[(1,0,0)]]=1;T=con(t,n);T[POS[(0,1,0)]]=1;R=con(r,n);R[POS[(0,0,1)]]=1
    S2=mul(S,S); L2=[con(1.,n),S2,mul(S2,mul(T,T))]; d2=con(0.,n); b2=con(0.,n)
    for a in range(3):
        v=con(xi[a],n)-(R if a==i else 0); d2+=mul(L2[a],mul(v,v)); b2+=mul(pw(L2[a],-1.),con(xi[a]**2,n))
    kk=con(1.,n)-mul(R,con(mu,n)); g=mul(kk,mul(pw(d2,-.5),pw(b2,-.5))); g[0]=np.minimum(g[0],1.); J=mul(kk,comp(g,fder(g[0])))
    J1=np.zeros_like(J)
    for a in IDX:
        up=(a[0],a[1],a[2]+1)
        if up in POS: J1[POS[a]]=J[POS[up]]*up[2]
    HJ=mul(J1,pw(R,-1.)); E={};H={}
    for a in itertools.product(range(3),repeat=3):
        if sum(a)<=2:
            m=(a[0],a[1],a[2]+2); v=J[POS[m]]*factorial(m[0])*factorial(m[1])*factorial(m[2]); E[a]=(float(wt@v),float(wt@abs(v)))
            v=HJ[POS[a]]*factorial(a[0])*factorial(a[1])*factorial(a[2]); H[a]=(float(wt@v),float(wt@abs(v)))
    return E,H
def parent(j,l,k): return [[F(1)+F(11*j,20),F(1)+F(11*(j+1),20)],[F(1)+F(5*l,8),F(1)+F(5*(l+1),8)],[F(k,16),F(k+1,16)]]
def anc(par,path):
    b=[list(x) for x in parent(*par)]; w0=[x[1]-x[0] for x in b]
    for c in path:
        rel=[(b[i][1]-b[i][0])/w0[i] for i in range(3)]; i=rel.index(max(rel)); m=(b[i][0]+b[i][1])/2; b[i][0 if c=='1' else 1]=m
    return b
def up(I,h,m,sgn=1):
    v=I[0,0,0][0]; lin=sum(h[i]*abs(I[U[i]][0]) for i in range(3)); fat=sum(h[i]*h[k]*I[add(U[i],U[k])][1] for i in range(3) for k in range(3))
    return v,lin+m*fat,lin+m*fat/2
if __name__=="__main__":
    J=[("site0",2,(3,6,8),"110000000",16.8),("site1",2,(2,5,10),"110001001",17.4),("site2",1,(0,1,13),"111000001",14.3)]
    print("e'' upper end (centre error 0.005 added); gradient fat m*f")
    for nm,ax,p,path,f in J:
        for d in (9,6,5,4,3):
            b=anc(p,path[:d]); c=[float((x[0]+x[1])/2) for x in b]; h=[float((x[1]-x[0])/2) for x in b]; E,H=jets(ax,*c)
            print(nm,"d",d,[tuple(map(str,x)) for x in b] if d==9 else "", "centre %.4f"%E[0,0,0][0]," ".join("m=%d C1 %+.3f C2 %+.3f"%(m,E[0,0,0][0]+.005+up(E,h,m*f)[1],E[0,0,0][0]+.005+up(E,h,m*f)[2]) for m in (1,2,4)))
