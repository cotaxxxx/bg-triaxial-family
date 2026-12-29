"""一般の次元 d の補題の確認。"""
import numpy as np, sympy as sp
from other_d import Dv, G, Z
r = np.random.default_rng(1)
print('A. E\'/s = G(s^2) = (d/2) int_sig (v-sig)^{d/2-1} h_d(v) dv (sig>=1), h_d = v^{-d/2-1} (2/d) sin(d p)/sin(2p), sin^2 p = 1/v')
for d in range(2, 11):
    o = []
    for s in (1.02, 1.5, 4.):
        x = s*s-1+np.exp(Z); v = 1+x; p = np.arctan(1/np.sqrt(x))
        o.append(np.sum(np.exp((d/2)*Z)*v**(-d/2-1)*np.sin(d*p)/np.sin(2*p))*.25-G(s, d))
    t, w = np.polynomial.legendre.leggauss(4000); al = np.pi*(t+1)/2; wt = w*np.sin(al)**(d-2); wt /= wt.sum()
    o.append(-np.sum(wt*np.cos(al)*np.log(abs(1-.6*np.cos(al))))/.6-G(.6, d)); print('  d=%d 差' % d, ' '.join('%+.1e' % q for q in o))
print('B. D\'/s の式と、球の中身の乱数平均 (400万点)')
for d, a in ((4, [2., .5, 3.]), (5, [.4, 2., 5., 1.])):
    u = r.normal(size=(4000000, d)); u *= (r.random(len(u))**(1/d)/np.sqrt((u**2).sum(1)))[:, None]
    for s in (.5, 1.6):
        q = (s-u[:, 0])/((s-u[:, 0])**2+(u[:, 1:]**2)@np.array(a)); print('  d=%d s=%.1f  %.6f  %.6f ± %.6f' % (d, s, s*Dv(s, d, np.array([a]))[0], q.mean(), q.std()/2000))
print('C. (U/d) の根 cot^2(pi m/d) と W の符号: N(x) が x>cot^2(pi/d) で凸 (二階差分の最小, N で割った値)')
for d in range(3, 13):
    X = 1/np.tan(np.pi*np.arange(1, d)/d)**2; x1 = X.max(); x = x1+np.geomspace(1e-3, 1e4, 4000)
    N = lambda x: x*(1+x)*np.exp(-np.log(x[:, None]-X).mean(1)); m1 = (1/(x[:, None]-X)).mean(1); m2 = (1/(x[:, None]-X)**2).mean(1)
    c = (1/x+1/(1+x)-m1)**2-1/x**2-1/(1+x)**2+m2; print('  d=%d min x^3 N\'\'/N = %.4f ; 1+平均X = %.6f = (d+1)/3 = %.6f' % (d, (c*x**3).min(), 1+X.mean(), (d+1)/3))
print('D. dG/dw (w=1/sig) の打ち切り多項式 (d=6,8 は厳密、d=7 は上から、d=5 は下から) を [sin^2(2pi/d), 1] で')
w = sp.symbols('w'); R = sp.Rational
for d in (5, 6, 7, 8):
    n = 40 if d == 5 else (6 if d == 7 else d//2)
    c = [sp.rf(1-R(d, 2), j)/sp.rf(R(3, 2), j) for j in range(n)]
    p = sum((j+1)*c[j]*w**j for j in range(n)); f = sp.lambdify(w, p); lo = np.sin(2*np.pi/d)**2; y = np.linspace(lo, 1, 2001)
    print('  d=%d 係数 %s ... 左端 %.5f 右端 %s 最大 %.5f (真の右端 %s)' % (d, c[:6], f(lo), sp.nsimplify(p.subs(w, 1)) if d != 5 else '%.5f' % f(1.), max(f(y)), -R(1, (d-1)*(d-3))))
