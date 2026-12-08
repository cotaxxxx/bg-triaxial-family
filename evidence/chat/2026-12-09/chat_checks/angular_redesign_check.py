"""chat check of Astra 2c122fd DESIGN.md: (a) pole identities of section 3 against direct differentiation
at r=1; (b) Gauss-Legendre remainder constant on worst-case-like analytic functions; (c) series bounds;
(d) table of M and q."""
import mpmath as mp, random, math
mp.mp.dps=40
random.seed(3)
def J(r,th,ph,L,i):
    j,k=(i+1)%3,(i+2)%3
    xi=[0,0,0]; xi[i]=mp.cos(th); xi[j]=mp.sin(th)*mp.cos(ph); xi[k]=mp.sin(th)*mp.sin(ph)
    v=[xi[a]-(r if a==i else 0) for a in range(3)]
    d=mp.sqrt(sum((L[a]*v[a])**2 for a in range(3))); N0=sum((xi[a]/L[a])**2 for a in range(3))
    g=(1-r*xi[i])/(d*mp.sqrt(N0)); return (1-r*xi[i])*mp.acos(g)**2
worst=0
for t in range(60):
    s=mp.mpf(random.uniform(1,3.2)); tt=mp.mpf(random.uniform(1,6)); L=[1,s,s*tt]; i=random.choice([0,1])
    th=mp.mpf(random.uniform(0.05,3.0)); ph=mp.mpf(random.uniform(0,1.5)); j,k=(i+1)%3,(i+2)%3
    w=2*mp.sin(th/2); c=mp.cos(th)
    B=L[j]**2*mp.cos(ph)**2+L[k]**2*mp.sin(ph)**2
    Ds=L[i]**2*w**2/4+(1-w**2/4)*B
    xi=[0,0,0]; xi[i]=c; xi[j]=mp.sin(th)*mp.cos(ph); xi[k]=mp.sin(th)*mp.sin(ph)
    N0=sum((xi[a]/L[a])**2 for a in range(3)); U=1/(mp.sqrt(Ds)*mp.sqrt(N0)); gam=w*U/2; v=L[i]**2/(2*Ds)
    b1=-c*U-w*gam*v; b2=2*c*w*U*v+gam*(3*w**2*v**2-L[i]**2/Ds)
    f=mp.acos(gam)**2; F1=mp.diff(lambda x:mp.acos(x)**2,gam,1); F2=mp.diff(lambda x:mp.acos(x)**2,gam,2)
    lhs1=w/2*mp.diff(lambda r:J(r,th,ph,L,i),1,1); rhs1=-w*c/2*f+w**2/4*F1*b1
    lhs2=w/2*mp.diff(lambda r:J(r,th,ph,L,i),1,2); rhs2=-c*F1*b1+w/4*(F2*b1**2+F1*b2)
    worst=max(worst,abs(lhs1-rhs1),abs(lhs2-rhs2))
print("(a) pole identities, 60 random points, max abs difference %.2e"%worst); assert worst<1e-12
# (b) GL remainder: f(z)=M/(1 - z/a) scaled, analytic in |z|<=2 with |f|<=M ; mean-normalised rule
for q in (6,10,14,16):
    xs,ws=mp.gauss_quadrature(q,'legendre') if hasattr(mp,'gauss_quadrature') else (None,None)
    import numpy as np
    x,wt=np.polynomial.legendre.leggauss(q); wt=wt/2
    worstr=0
    for a in (2.05,2.5,-2.05,3):
        Mx=1/abs(1-2/abs(a)); fn=lambda z:1/(1-z/a)
        I=float(mp.quad(lambda z:1/(1-z/a),[-1,1])/2); G=float(sum(wt*fn(x)))
        worstr=max(worstr,abs(I-G)/Mx/(4*4.0**-q))
    print("(b) q=%d  |I-G| / (4 M 4^-q) max = %.3g (must be <= 1)"%(q,worstr)); assert worstr<=1
# (c) series bounds
c=[0,mp.mpf(2)]
for n in range(1,400): c.append(c[n]*n*n/((n+1)*(2*n+1)))
assert all(c[k]<=4*mp.mpf(2)**-k for k in range(1,400))
for jj in range(0,5):
    val=sum(c[k]*mp.ff(k,jj)*mp.mpf(3)/2**1*0+c[k]*mp.ff(k,jj)*(mp.mpf(3)/2)**(k-jj) for k in range(max(jj,1),400))
    bound=12 if jj==0 else 16*2**jj*math.factorial(jj)
    print("(c) sup|f^(%d)| on |1-g|<=3/2 <= %.4g ; stated bound %d"%(jj,val,bound)); assert val<=bound
# (d) M and q
b=3.2
MA=1.6*(2*1.01*32*3*b+128*(3*b)**2+32*12*b*b); MH=(1.6/0.375)*(1.01*12+1.4*32*3*b/0.625); MT=3.2*(2.01*1.01/2*12+2.01**2/4*32*3*b)
print("(d) M_A=%.0f<=2^15  M_H=%.0f<=2^12  M_T=%.0f<=2^11"%(MA,MH,MT)); assert MA<=2**15 and MH<=2**12 and MT<=2**11
rows=[(15,16,14)]*2+[(11,16,10)]+[(15,16,14),(12,16,14),(11,16,10),(15,16,14),(12,16,14),(11,32,14),(15,512,16),(12,128,14),(11,16,10)]
for m,W,q in rows:
    assert 16*2**m*4.0**-q<=1/(2*W),(m,W,q)
    lower=[qq for qq in (6,10,14,16) if 16*2**m*4.0**-qq<=1/(2*W)][0]; assert lower==q,(m,W,q,lower)
print("(d) all 12 rows: stated q is the first of 6,10,14,16 meeting 16 M 4^-q <= W/2")
