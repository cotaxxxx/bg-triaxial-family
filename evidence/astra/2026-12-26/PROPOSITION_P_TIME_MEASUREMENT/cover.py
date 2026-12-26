from bounds import *
def mixed(U,V,g,s,D,k):
    m=(U+V)/2
    u=1+U
    a=u*V.sqrt()
    b=3*(U*V).sqrt()*u
    p=U.sqrt()*u
    q=3*U*u+u*u
    return k*s*D**2*(((4+pi*g)*a*a+(pi+2*g)*b)*m+2*(pi+2*g)*a*p+pi*g*q)+(1+s)*D*((pi+2*g)*a*m+pi*g*p)
def edge(a,b,y):
    H=(b-a)/2
    D=(H*H+y*y).sqrt()
    for i in range(128):
        t=pi*A(2*i+1,1)/128
        yield (a+b)/2+D*t.cos(),abs(y*t.sin()).upper()
def averaged(s,d,U,V,g,ratio):
    # ratio bounds transverse squared norm / squared longitudinal scale
    total=A(0)
    for i in range(16):
        w=A(i)/16
        P=U*ratio/(ratio+w*w)
        M=(P+V)/2
        total+=pi*(d*M*M+g*(s*(P+V)+d*(P*P+V*V)/2))
    return (total/16).upper().min(major(s,d,U,V,g))

def shape(j,d,r):
    top=A(0)
    for x,y in edge(A(0),(A(6) if d=='t' else smax).log(),alpha):
        u=1/y.cos()
        s=smax if d=='t' else x.upper().exp().max((-x.lower()).exp())
        D=4/(3*y.cos().sqrt()*A(1).min(x.lower().exp()))
        if j:
            ratio=4/((2*x.lower()).exp()) if d=='t' else 4*s*s
            K=averaged(s,s-1/s if d=='t' else s+1/s,u,u,u,ratio)
        top=top.max((pi*K/(2*r*r) if j else mixed(u,u,u,s,D,A(5)/4)).upper())
    return up(top)
def inner(j,r,s,L):
    F=L;me=0;ne=1
    if j<3:
        a,b=eta(j)
        Y=(1/s).atan()*9/10
        if j==1:Y=Y.min(A('0.45'))
        for x,y in edge(a,b,Y):
            w=(s*y.tan())**2
            g=1/(1-(1+s*s)*y.sin()**2).sqrt()
            # distance to r=0 via modulus of sinh and cosh
            x0=abs(x).lower().max(A(0))
            if not j:
                R=Y.sin()**2/(1+Y.sin()**2)
            else:
                assert x0>0
                R=x0.tanh()**2
            U=(1+w)/(1-w)
            K=averaged(s,s-1/s,U,A(1),g,A(4)) if j else major(s,s-1/s,U,A(1),g)
            me=max(me,up(pi/2*K/(R*y.cos())))
        ne,F=count(A(me),rho(2*Y/(b-a)),L,1 if j else 2)
    z=(1/s).atanh()*9/10 if j else A('0.65')
    if j:
        chi=1-(s*s-1)*z.sinh()**2
        assert chi>0
        ratio=4*(2*z).cosh()
        frac=sum(ratio/(ratio+(A(i)/16)**2) for i in range(16))/16
        mz=up(pi*(1+frac)*(z.cosh()**2+s*s*z.sinh()**2)/(chi**2*r**2*(2*z).sinh()))
    else:
        v=(s*z.sinh()/(4-z.cosh()))**2
        assert v<1
        U=(1+v)/(1-v)
        mz=up(mixed(U,A(1),U.sqrt(),s,1/((1-v).sqrt()*(1-z.cosh()/4)),1+z.exp()/4))
    nz,F=count(A(mz),rho((2*z).sinh()),F)
    return me,ne,mz,nz,up(F)
def design():
    for j in (2,0,1,3,4):
        r=[A(0),A(1)/4,A(3)/4,A(1),A(255)/256][j]
        mt,ms=[shape(j,d,r) for d in 'ts']
        nt,L=count(A(mt),rho(2*alpha/A(6).log()),A(1))
        ns,L=count(A(ms),rho(2*alpha/smax.log()),L)
        rows=[inner(j,r,((1+(pi*(2*k+1)/(2*ns)).cos())*smax.log()/2).exp().upper(),L) for k in range(ns)]
        yield dict(j=j,mt=mt,ms=ms,nt=nt,ns=ns,rows=rows,dev=inner(j,r,smax,L),N=sum(nt*(ne if j else ne//2)*nz for _,ne,_,nz,_ in rows),peak=max(x[-1] for x in rows))
if __name__=='__main__':
    import json
    a=time.process_time()
    data=sorted(design(),key=lambda x:x['j'])
    print(json.dumps(dict(rows=data,cpu=time.process_time()-a)))
