from flint import arb as A, acb as Z, ctx
from flint import fmpq as F
import time, json
ctx.prec=128
pi=A.pi()
s=A(16)/5
K=5*s
c=1/A(2).sqrt()
nodes=[A.legendre_p_root(16,i,weight=True) for i in range(16)]
def coords(r,u,inner):
    if inner:
        sig=(1-r)*u.sinh()/r.sqrt()
        h=(1-r)*u.cosh()
        f=(1-sig*sig/4).sqrt()
        x=1-sig*sig/2
        y=sig*f
        a=((1-r)-sig*sig/2)/h
        b=y/h
        k=(1-r)+r*sig*sig/2
        return x,y,a,b,k,k/h,sig*h/r.sqrt()
    x,y=u.cos(),u.sin()
    h=(1+r*r-2*r*x).sqrt()
    k=1-r*x
    return x,y,(x-r)/h,y/h,k,k/h,y
def vectors(v,co,sn):
    x,y,a,b=v[:4]
    return ((a-b*co)*c,s*(a+b*co)*c,K*b*sn),((x-y*co)*c,(x+y*co)*c/s,y*sn/K)
def good(vec):
    re=sum(abs(x.real).lower().max(A(0))*abs(x.real).lower().max(A(0)) for x in vec)
    im=sum(abs(x.imag).upper()*abs(x.imag).upper() for x in vec)
    return 4*im<re
def cells():
    for x in (-1,1):
        for y in (-1,1):
            yield x,y

def arg(m,h,ext,side):
    a=h*5/4 if ext else h
    width=a/2 if side else a
    return Z(m+width*side+width*A(0,1),h*A(0,1)*3/4 if ext else 0)

def certify(fn,*args):
    whole=fn(*args,0,0)
    if whole is not None:return whole
    out=A(0)
    for x,y in cells():
        val=fn(*args,x,y)
        if val is None:return None
        out=out.max(val)
    return out

def panel(r,inner,u,du,v,dv,direction,i,j):
    a=arg(u,du,direction==0,i)
    b=arg(v,dv,direction==1,j)
    data=coords(r,a,inner)
    V,N=vectors(data,b.cos(),b.sin())
    if not good(V) or not good(N):return None
    # certify g via k/h and two square-root sectors
    w=data[5]
    if not (w.real>0 and 4*abs(w.imag)<3*w.real):return None
    return abs(data[4]*data[6]).upper()*25/18
def integrate(r,inner,cut,alt):
    global quad
    tau=(r.sqrt()/(1-r)).asinh()
    start,end=(A(0),(2*r.sqrt()*(pi*cut/2).sin()/(1-r)).asinh()) if inner else (pi*cut,pi)
    n=16 if alt and inner else 8
    total=A(0);major=A(0);num=0
    todo=[(F(i,n),F(i+1,n),F(j,8),F(j+1,8)) for i in range(n) for j in range(8)]
    while todo:
        l,h,b,t=todo.pop()
        u=start+(end-start)*(h+l)/2;du=(end-start)*(h-l)/2
        v=pi*(t+b)/2;dv=pi*(t-b)/2
        if inner:
            margin=tau/64
            assert margin<A("0.1") and du*3/4<A("0.5")
            if alt: assert u-du*5/4 > -margin and u+du*5/4 < tau+margin
            else: assert l-(h-l)/8>=F(-1,64) and h+(h-l)/8<=F(65,64)
        else:
            assert cut+(1-cut)*(l-(h-l)/8)>=F(31,96)
            assert cut+(1-cut)*(h+(h-l)/8)<=2-F(31,96) and du*3/4<A('0.55')
        m=certify(panel,r,inner,u,du,v,dv,0)
        p=certify(panel,r,inner,u,du,v,dv,1)
        if m is None or p is None:
            assert max(h-l,t-b)>F(1,65536)
            if p is not None or (m is None and du>dv):
                todo.extend([(l,(h+l)/2,b,t),((h+l)/2,h,b,t)])
            else:todo.extend([(l,h,b,(b+t)/2),(l,h,(b+t)/2,t)])
            continue
        num+=1
        major+=4*du*dv*(m+p)
        before=time.process_time()
        phi=[((v+dv*z).cos(),(v+dv*z).sin(),w) for z,w in nodes]
        for z,w in nodes:
            data=coords(r,u+du*z,inner)
            acc=A(0)
            for co,sn,wt in phi:
                (X,Y,W),(P,Q,R)=vectors(data,co,sn)
                D=X*X+Y*Y+W*W;S=P*P+Q*Q+R*R
                g=data[5]/(D*S).sqrt()
                acc+=wt*g*2*g.acos()/(1-g*g).sqrt()*(X*Y/D-P*Q/S)
            total+=du*dv*w*acc*data[4]*data[6]/(2*pi)
        quad+=time.process_time()-before
    return total,major,num
if __name__=='__main__':
    import sys
    for ix in sys.argv[1:]:
        r=[A(3)/4,A(31)/32,A(127)/128,A(127)/128,A(255)/256][int(ix)]
        alt=ix=='3'
        cut=F(1,3)+F(int(alt),1024)
        quad=0
        a=time.process_time()
        vals=[integrate(r,k,cut,alt) for k in (True,False)]
        out=(sum(x for x,m,n in vals)+A(0,8*sum(m for x,m,n in vals)/4**16))*2/r**2
        print(json.dumps(dict(ix=ix,r=str(r),C=str(out),lo=float(out.lower()),hi=float(out.upper()),width=float(out.rad()),panels=[n for x,m,n in vals],quad=quad,cpu=time.process_time()-a)),flush=True)
