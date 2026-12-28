"""More point checks (floating point, not a proof)."""
import mpmath as mp
mp.mp.dps = 25
lam = mp.mpf('0.0079180961155')
print('4  centre Hessian of E for theta^2 at lambda*, bounds of Paper I 5.1/5.2')
Lm = lambda u: mp.sqrt(1-u*u+u*u/lam**2)
def F(k, L2, u):
    g = k/(mp.sqrt(L2)*Lm(u)); s2 = 1-g*g
    return k*mp.atan2(mp.sqrt(s2) if s2>0 else mp.mpf(0), g)**2
A = lambda u: 1-(1-lam**2)*u*u
def fzz(u):
    f = lambda z: F(1-z*u, A(u)-2*lam**2*z*u+lam**2*z*z, u)
    h = mp.mpf('1e-6'); return (f(h)-2*f(0)+f(-h))/h**2
def fxx(u):
    c = mp.sqrt((1-u*u)/2)         # xi1^2 averages to (1-u^2)/2; cubic-free second difference
    f = lambda x: F(1-x*c, A(u)-2*x*c+x*x, u)
    h = mp.mpf('1e-6'); return (f(h)-2*f(0)+f(-h))/h**2
pts=[0]+[mp.mpf(10)**-k for k in (5,4,3,2,1)]+[half for half in (mp.mpf('.5'),mp.mpf('.9'),mp.mpf('.99'),mp.mpf('.999'),mp.mpf('.9999'),mp.mpf('.99999'),1)]
zz=mp.quad(fzz,pts,maxdegree=5); xx=mp.quad(fxx,pts,maxdegree=5)
print('   axial', mp.nstr(zz,6), '<= -6 lam/55 =', mp.nstr(-6*lam/55,4), '   in-plane', mp.nstr(xx,6), '>= lam/24 =', mp.nstr(lam/24,4))
print('5  sight lines from the centre at lambda*: share with theta > angle')
H=1/lam-lam
for deg in (45,60,80):
    T=mp.tan(mp.radians(deg)); r=mp.sqrt(1-4*(T/H)**2); u1,u2=mp.sqrt((1-r)/2),mp.sqrt((1+r)/2)
    cosd=lambda u: lam*u/mp.sqrt(A(u))       # direction cosine of the sight line
    print('  ',deg,'by cone volume',mp.nstr(u2-u1,4),' by direction (solid angle)',mp.nstr(cosd(u2)-cosd(u1),4))
print('6  corollary 5: lambda_c against [(1-3c)/(5cK)]^(1/c), K=pi/(2 sin(pi c/2)) / (2^-c B(c,1/2))')
def S(c,lam):
    H=1/lam-lam
    def J(j):
        f=lambda x:(lambda t:t**(2+j)*(H*t)**(c-1)/(2*(1+(H*t)**2))*t/mp.sqrt(1-2*t))(mp.exp(x))
        # t=e^x up to 1/4, then y=sqrt(1-2t)
        g=lambda y:(lambda t:t**(2+j)*(H*t)**(c-1)/(2*(1+(H*t)**2)))((1-y*y)/2)
        b=mp.log(mp.mpf(1)/4); a=-mp.log(H)
        p=[a-30,a-8,a-2,a+2]+([a+8] if a+8<b-1 else [])+[b]
        return mp.quad(f,p,maxdegree=5)+mp.quad(g,[0,mp.sqrt(mp.mpf(1)/2)],maxdegree=5)
    return 4*lam**2-1+5*(1-lam**2)*J(1)/J(0)
for cs in ('0.2','0.3','0.32','0.33','0.333'):
    c=mp.mpf(cs); K=mp.pi/(2*mp.sin(mp.pi*c/2))/(2**-c*mp.beta(c,mp.mpf(1)/2))
    asy=((1-3*c)/(5*c*K))**(1/c)
    lo,hi=mp.mpf('1e-14'),mp.mpf('.5')
    for _ in range(36):
        m=mp.sqrt(lo*hi)
        if S(c,m)<0: lo=m
        else: hi=m
    print('   c =',cs,' lambda_c',mp.nstr(lo,6),' leading term',mp.nstr(asy,6))
third=mp.mpf(1)/3
print('   S at c=1/3 for lambda=1e-2,1e-3,1e-6,1e-9:',[mp.nstr(S(third,mp.mpf(10)**-k),4) for k in (2,3,6,9)])
