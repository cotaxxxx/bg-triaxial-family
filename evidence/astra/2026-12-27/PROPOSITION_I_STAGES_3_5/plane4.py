"""Independent equation (4) enclosure at q3=0, including sphere contact.
All interval lower magnitudes use geometry.mag_lo. No native kernel at q3=0.
"""
from geometry import *
from cert import UNIT,cH,split,replay_partition
from points import ranges
Q=20

def algebra(P,kind,z,phi):
    d=coords(P['r'],P['delta'],z,kind);V,N=vector(d,P['basis'],phi)
    D=squares(V);S=squares(N)
    if isinstance(D,Z):
        need(good(V,A(1)/2) and good(N,A(1)/2),'derivative complex ratio')
        need(D.real>0 and S.real>0,'derivative square root')
    else:positive(D);positive(S)
    g=d[4]/(D.sqrt()*S.sqrt())
    if isinstance(g,Z):need(g.real>=-A(1)/2,'analytic g')
    K=P['L'][2];x=d[1]*phi.cos();xd=d[3]*phi.cos()  # xi3, xi3/h
    C=P['r']*sum(P['basis'][j]*V[j] for j in range(3))/D
    J=1-1/(K*K*S)
    # P/|Z|² = C/h, with bounded combinations at r=1,h=0.
    # B = K² k0 x² / |Z|² = K² p*x*(x/h)/|V|².
    B=K*K*d[4]*x*xd/D; BP=K*K*d[4]*xd*xd*C/D
    return g,x,x*x*J+x*xd*C,B,B*J+BP,BP-B,d[5]/(2*PI)
def pd(g,p):
    v=1-g
    if abs(v).upper()<A(1)/8:
        coeff=A(2);power=A(1);s=A(0)
        for j in range(1,40):
            coeff*=A(j)/(2*j+1)
            s-=j*coeff*power;power*=v
        return s+radius(A(1)/2**135)
    return (g*p-2)/positive(1-g*g)
def value(P,kind,z,phi):
    g,x,X,B,J,C,w=algebra(P,kind,z,phi)
    f,p=functions(g);gp=p+g*pd(g,p);G=g*p;Phi=G-f
    return w*((1-3*x*x)*Phi+(gp+p)*g*X-gp*g*J-2*G*C)
def major(P,kind,c,H,d,J,axis):
    try:
        g,x,X,B,BC,C,w=algebra(P,kind,anglebox(c,H,axis==0),anglebox(d,J,axis==1))
        # For Re g>=-1/2, integral P0=2∫_0^1 [(1+g)t(2-(1-g)t)]^-1/2 dt.
        # Each non-t denominator real part>=1/2: |P0|<=8, |P0'|<=16.
        ga=abs(g).upper();G=8*ga;Gp=8+16*ga;Phi=PI*PI/4+16*ga
        return (abs(w).upper()*(abs(1-3*x*x).upper()*Phi+(Gp+8)*ga*abs(X).upper()
            +Gp*ga*abs(BC).upper()+2*G*abs(C).upper())).upper()
    except (ValueError,ZeroDivisionError):return None
def bound(P,kind,lo,hi,a,b,c,d):
    z,H=cH(lo,hi,a,b);phi,J=cH(A(0),2*PI,c,d)
    u,v=major(P,kind,z,H,phi,J,0),major(P,kind,z,H,phi,J,1)
    if u is None or v is None:return None
    return (32*H*J*(u+v)/4**Q).upper()
def gauss_leaf(P,kind,lo,hi,R):
    a,b,c,d=R;z,H=cH(lo,hi,a,b);phi,J=cH(A(0),2*PI,c,d)
    ans=A(0);ph=[(phi+J*t,w) for t,w in gauss(Q)]
    for t,w in gauss(Q):
        u=z+H*t;ans+=w*sum(v*value(P,kind,u,y) for y,v in ph)
    return H*J*ans
def make(P,tol,tick):
    ans=A(0);err=A(0);paths={};domains=ranges(P)
    for kind,lo,hi in domains:
        todo=[('',UNIT)];leaves=[]
        while todo:
            tick();path,R=todo.pop();a,b,c,d=R
            M=bound(P,kind,lo,hi,*R)
            if M is not None and M<=tol*aa((b-a)*(d-c))/(4*len(domains)):
                ans+=gauss_leaf(P,kind,lo,hi,R);err+=M;leaves.append(path);continue
            need(len(path)//2<48 and len(leaves)+len(todo)<100000,'formula (4) unresolved')
            # Alternate dimensions; choose extent-biased axis on every second split.
            axis=(len(path)//2)%2
            R0,R1=split(R,axis);todo.extend([(path+str(axis)+'1',R1),(path+str(axis)+'0',R0)])
        paths[kind]=leaves
    W=ans+radius(err);need(W.rad()<=tol,'formula (4) halfwidth')
    return W,paths,err.upper()
def verify(P,paths,tol,tick):
    domains=ranges(P);need(set(paths)=={k for k,_,_ in domains},'formula4 domains')
    err=A(0);ans=A(0)
    for kind,lo,hi in domains:
        def check(a,b,c,d):
            nonlocal ans
            tick();v=bound(P,kind,lo,hi,a,b,c,d)
            if v is None or not v<=tol*aa((b-a)*(d-c))/(4*len(domains)):return None
            ans+=gauss_leaf(P,kind,lo,hi,(a,b,c,d))
            return v
        err+=sum(replay_partition(paths[kind],UNIT,check))
    return ans+radius(err),err.upper()
