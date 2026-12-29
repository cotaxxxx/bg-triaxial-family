"""rho range.  mode d: k short axes r, axis i, one long axis R with C_i=0; threshold rho; then mpmath and distinct axes."""
import sys
from core_v09 import *
from scipy.optimize import brentq,minimize
import mpmath as mp
mp.mp.dps=30
d=int(sys.argv[1]); rho=float(sys.argv[2])
def shape(lr,spread=0.):
    lr=np.asarray(lr,float); f=lambda x:np.concatenate([lr,[0.],[x]])
    a=f(brentq(lambda x:C(f(x),d-2),1e-3,14,xtol=1e-14)); return a-a.mean()
def split(a): return dA(a,d-2,0,share(a)), dA(a,d-2,0,share(-a))   # gain, net reciprocal part
def thr(a): p,q=split(a); return p/q if q>0 else np.inf
best=min((thr(shape([x]*(d-2))),x) for x in np.linspace(-3,-.2,57))
r=minimize(lambda x:-1/thr(shape([x[0]]*(d-2))),[best[1]],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-14)).x[0]
a=shape([r]*(d-2)); print(f'd={d} equal short axes: r={np.exp(r):.6f} R={np.exp(a[-1]-a[-2]):.5f} threshold rho={thr(a):.5f}')
b=shape(r+np.linspace(-2e-3,2e-3,d-2)); 
for nm,x in (('equal',a),('distinct',b)):
    print(f'  {nm}: C_i={C(x,d-2):.2e} S_i={S(x,d-2):.4f} dC_i/dt at rho={rho}: {dA(x,d-2,0,g(x,rho)):.6e}  at rho=1: {dA(x,d-2,0,g(x,1.)):.4e} min gap {np.diff(x).min():.1e}')
# independent arithmetic: mpmath in the paper's own variable y (y=u/(1-u)), derivative by differencing A_i(0) along the flow
def Am(a,i):
    r2=[mp.e**(2*(z-a[i])) for z in a]
    f=lambda x:(lambda y:mp.mpf(d)/2*(1+y)**mp.mpf(-1.5)*mp.fprod((1+q*y)**mp.mpf(-.5) for j,q in enumerate(r2) if j!=i)*y)(mp.e**x)
    return mp.quad(f,[-80,-40,-20,-10,-5,0,5,10,20,40,80])
am=[mp.mpf(float(z)) for z in b]; i=d-2
# refine R so that C_i=0 to 1e-20
F=lambda x:Am(am[:-1]+[x],i)-mp.mpf(1)/d
x=mp.findroot(F,(am[-1],am[-1]+mp.mpf('1e-6')),tol=1e-40); am[-1]=x
v=[(Am(am,j)-rho*Am([-z for z in am],j)-(1-rho))/d for j in range(d)]
h=mp.mpf('1e-7'); D=(Am([z-h*q for z,q in zip(am,v)],i)-Am([z+h*q for z,q in zip(am,v)],i))/(2*h)
print('  mpmath distinct: C_i=',mp.nstr(F(x),3),' sum v=',mp.nstr(sum(v),3),' dC_i/dt=',mp.nstr(D,10)); print('  ratios',[mp.nstr(mp.e**(z-am[0]),8) for z in am])
