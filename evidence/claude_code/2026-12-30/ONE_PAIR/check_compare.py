"""第二段: NOTE_ONE_PAIR_PER_AXIS.md の各行の検算。"""
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from onepair import fp, fp_mp, J, kappa
mp.mp.dps = 20
def I(s, f):
    S = mp.mpf(s)**2-1; top = 1/S if S > 0 else mp.inf
    pts = [0, top/4, top] if S > 0 else [0, 1, 10, 1000, mp.inf]
    return mp.quad(lambda x: mp.sqrt(abs(1-x*S))*f(x), pts)
print('1. 固定した x での u の積分 int (s-u) du = 2 s K/(1+x)^2')
for s, x in ((.3, .5), (.3, 40.), (.95, 7.), (1., 3.), (1.7, .4)):
    K = np.sqrt(1-x*(s*s-1)); lo, hi = (x*s-K)/(1+x), (x*s+K)/(1+x)
    u = np.linspace(-1, 1, 2000001); m = x*(s-u)**2 <= 1-u*u
    print('  s=%.2f x=%5.1f 端 [%.4f, %.4f], 集合 [%.4f, %.4f], 差 %.1e' % (s, x, lo, hi, u[m].min(), u[m].max(), (hi-lo)*(s-(hi+lo)/2)-2*s*K/(1+x)**2))
print('2. A=int K/(1+x)^2, B=int K/(1+x)^3 の閉じた形と、2sB - sA/2 = E\'')
for s in (.2, .8, .99, 1.01, 1.3, 5.):
    S = mp.mpf(s)**2-1; s_ = mp.mpf(s); Lam = mp.log(abs((1+s_)/(1-s_))); A = 1-S*Lam/(2*s_); B = mp.mpf(1)/2-S/(4*s_**2)*(1+S*Lam/(2*s_))
    print('  s=%.2f' % s, *[mp.nstr(q, 3) for q in (I(s, lambda x: (1+x)**-2)-A, I(s, lambda x: (1+x)**-3)-B, 2*s_*B-s_*A/2-(1/(2*s_)+S*Lam/(4*s_**2)))])
print('3. s*=1 の形 (R=1.678380331, a=b=R^2) での (f\'(1+h)-f\'(1-h))/2h : 有限の極限をもたない')
R2 = 1.6783803310**2
for h in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5): print('  h=%.0e  %+.4f' % (h, (fp(1+h, R2, R2)-fp(1-h, R2, R2))/(2*h)))
print('4. a+b=8/3 の上での kappa の最小 (a=0.. の端を含む): %.6f' % min(kappa(a, 8/3-a) for a in np.linspace(1e-9, 4/3, 400)))
print('5. 帰り道 1:1.4:60 (a\' = -grad Phi, 和 0)')
def pi(A):
    A = A/np.exp(np.log(A).mean())
    return np.array([quad(lambda x: A[i]*np.exp(x)/(1+2*A[i]*np.exp(x))*np.prod((1+2*A*np.exp(x))**-.5), -40, 60, limit=400, epsabs=1e-12, epsrel=1e-11)[0] for i in range(3)])
a0 = np.log([1, 1.4, 60.]); a0 -= a0.mean()
sol = solve_ivp(lambda t, a: pi(np.exp(-2*a))-pi(np.exp(2*a)), (0, 4.4), a0, rtol=1e-9, atol=1e-11, dense_output=True)
def ab(t, i):
    l2 = np.exp(2*sol.sol(t)); o = [j for j in range(3) if j != i]; return l2[o[0]]/l2[i], l2[o[1]]/l2[i]
def star(t, i): return brentq(lambda s: J(s, *ab(t, i)), 1e-3, 2000, xtol=1e-9)
for i, n in ((1, '中間軸'), (0, '最短軸')):
    tb = brentq(lambda t: kappa(*ab(t, i)), 1, 3); te = brentq(lambda t: sum(ab(t, i))-8/3, 3, 4.4); ts = brentq(lambda t: J(1., *ab(t, i)), 2, 3.4)
    T = np.linspace(tb+1e-3, te-1e-3, 251); v = np.array([star(t, i) for t in T]); A = np.array([ab(t, i) for t in T])
    print('  %s 誕生 t=%.4f, 表面 t=%.4f, 無限遠 t=%.4f, 251 時刻で増え続けたか %s, a と b がともに減ったか %s' % (n, tb, ts, te, bool(np.all(np.diff(v) > 0)), bool(np.all(np.diff(A, axis=0) < 0))))
    if i == 1: print('    s*(4.119) = %.2f' % star(4.119, 1))
