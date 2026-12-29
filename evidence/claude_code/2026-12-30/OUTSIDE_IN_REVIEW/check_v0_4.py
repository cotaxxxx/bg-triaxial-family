"""v0.4 で新しく足された所の数の確認。"""
import numpy as np
from math import gamma
from scipy.integrate import quad
from scipy.optimize import brentq
from onepair import fp, kappa
def pairs(l):
    out = []
    for i in range(3):
        a, b = [(l[j]/l[i])**2 for j in range(3) if j != i]; k = kappa(a, b)
        out.append((round(a+b, 4), round(k, 4), round(brentq(lambda s: fp(s, a, b)/s, 1e-3, 1e4), 3) if a+b > 8/3 and k > 0 else None))
    return out
print('4節 三つの形 (a+b, kappa, s*) を軸ごとに')
for l in ((1, 1.01, 1.02), (1, 1.1, 1.35), (1, 1.1, 1.5)): print(' ', l, pairs(l))
print('  二乗の比の上限 3: kappa(3,3) =', kappa(3., 3.))
g = lambda x, a, b: 1/np.sqrt((1+a*x)*(1+b*x))-(3-x)/(3*(1+x))
def P(S, a, b):
    if S > 0: return quad(lambda t: 2*t*t/np.sqrt(S)*g(1/S-t*t, a, b)*np.sqrt(S)*np.sqrt(S)/(1+1/S-t*t)**2, 0, 1/np.sqrt(S), epsabs=1e-13, epsrel=1e-12, limit=300)[0]
    return quad(lambda x: np.sqrt(1-x*S)*g(x, a, b)/(1+x)**2, 0, np.inf, epsabs=1e-13, epsrel=1e-12, limit=300)[0]
def dratio(S, a, b, x0):
    """補足の式 ∫ (x0-x) g /(2 K(x) K(x0)^3 (1+x)^2) dx"""
    c = 2*(1-x0*S)**1.5; w = lambda x: (x0-x)*g(x, a, b)/(1+x)**2/c
    if S > 0: return quad(lambda t: 2/np.sqrt(S)*w(1/S-t*t), 0, 1/np.sqrt(S), epsrel=1e-11, limit=300)[0]
    return quad(lambda x: w(x)/np.sqrt(1-x*S), 0, np.inf, epsrel=1e-11, limit=300)[0]
print('6節 補足: 比の微分の式と差分 (S*, 式, 差分)')
for a, b in ((2., 2.), (1.5, 1.4), (4., 5.), (1.21, 2.25)):
    x0 = brentq(lambda x: g(x, a, b), 1e-6, 3); s = brentq(lambda s: fp(s, a, b)/s, 1e-3, 1e3, xtol=1e-13); S = s*s-1; R = lambda S: P(S, a, b)/np.sqrt(1-x0*S); e = 1e-4*abs(S)
    print('  a,b=%s S*=%.5f x0*S=%.3f P(S*)=%.1e  %.8f  %.8f' % ((a, b), S, x0*S, P(S, a, b), dratio(S, a, b, x0), (R(S+e)-R(S-e))/(2*e)))
print('8節 平面: 2/(1+R) = 1/(1+sqrt(1-s^2)) の解 s*(R) =', [(R, round(float(np.sqrt(1-((R-1)/2)**2)), 4)) for R in (1.001, 1.5, 2.9)])
print('9節 べき p のポテンシャルの一重積分 (p で割って p->0)')
rng = np.random.default_rng(1); l = np.array([1., 1.3, 1.9]); d = 3
u = rng.normal(size=(4000000, 3)); u *= (rng.random(4000000)**(1/3)/np.linalg.norm(u, axis=1))[:, None]
def V(q, p):
    I = lambda z: 2/p*max(1-sum(q*q*l*l*z**(2/p)/(1+l*l*z**(2/p))), 0)**((d-p)/2)/np.sqrt(np.prod(1+l*l*z**(2/p)))
    return gamma(d/2+1)/(gamma(p/2)*gamma((d-p)/2+1))*quad(I, 0, np.inf, limit=400)[0]
for q in (np.array([.3, .2, .4]), np.array([.9, .7, .8])):
    m = np.linalg.norm(l*(u-q), axis=1)
    print('  |q|=%.2f' % np.linalg.norm(q), [(p, round(V(q, p), 5), round(float((m**-p).mean()), 5)) for p in (1., .5)], end=' ')
    def dD(i):
        sg = lambda y: sum(q*q*l*l*y/(1+l*l*y)); return d/2*q[i]*quad(lambda y: l[i]**2/(1+l[i]**2*y)*np.sqrt(max(1-sg(y), 0))/np.sqrt(np.prod(1+l*l*y)), 0, np.inf, limit=400)[0]
    p = 1e-3; e = np.array([1e-3, 0, 0]); G = lambda p: (gamma(d/2+1)/(gamma(p/2)*gamma((d-p)/2+1)))*(-(d-p)*q[0])*quad(lambda y: y**(p/2)*l[0]**2/(1+l[0]**2*y)*max(1-sum(q*q*l*l*y/(1+l*l*y)), 0)**((d-p)/2-1)/np.sqrt(np.prod(1+l*l*y)), 0, np.inf, limit=400)[0]
    print(' 微分 p=1e-3: 割らない %.6f, -p で割る %.6f, (6) %.6f' % (G(p), G(p)/(-p), dD(0)))
