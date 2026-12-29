"""第二段: 草稿 v0.2 の数の再計算。"""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import hyp2f1
from onepair import fp, kappa
star = lambda a, b: brentq(lambda s: fp(s, a, b)/s, 1e-3, 500, xtol=1e-12)
print('5節 s*:', {p: round(star(*p), 4) for p in ((2, 2), (1.8, 2.05), (1.95, 2.2))})
print('表 潰した球:', [round(brentq(f, 1.16, 6), 4) for f in (lambda R: fp(1., R*R, R*R), lambda R: kappa(R*R, R*R))], ' 伸ばした球:', [round(brentq(f, 1.3, 9), 4) for f in (lambda R: fp(1., 1, R*R), lambda R: kappa(1, R*R))])
print('図2 s*(R=1.3, 2.2):', star(1.69, 1.69), star(4.84, 4.84), ' 図3 R(s*=2,1.4,1,.5):', [round(brentq(lambda R: fp(s, 1, R*R)/s, 1.2911, 5.776), 4) for s in (2., 1.4, 1., .5)])
def spd(s, h=1e-4): R = lambda s: brentq(lambda R: fp(s, R*R, R*R)/s, 1.1548, 2.95, xtol=1e-14); return 2*h/np.log(R(s-h)/R(s+h))
print('図4 速さ s=.6,.9,.99,1.01,1.1,1.2:', [round(spd(s), 3) for s in (.6, .9, .99, 1.01, 1.1, 1.2)])
print('8節 平面: s>=1 の f\' (a=2, .5, 1):', [[round(s*quad(lambda y: (1+y)**-1.5*(1+a*y)**-.5, 0, 1/(s*s-1))[0]-1/s, 6) for s in (1.01, 1.5, 5.)] for a in (2., .5, 1.)])
print('8節 d>=4: f\'\'(1) (S_i=0 の形, 等しい a_j) と上界 -2/((d-1)(d-3))')
for d in (4, 5, 9, 12, 20):
    Dp = lambda s, a: s*d/2*quad(lambda y: (1+y)**-1*np.maximum(1-s*s*y/(1+y), 0)**(d/2-1)*(1+y)**-.5*(1+a*y)**(-(d-1)/2), 0, np.inf if s <= 1 else 1/(s*s-1), epsabs=1e-13, epsrel=1e-12, limit=400)[0]
    a = brentq(lambda a: Dp(1, a)-1/(d-1), .5, 60); h = 1e-3
    Ep = lambda s: s*hyp2f1(.5, 1, d/2+1, s*s)/d if s < 1 else hyp2f1(1-d/2, 1, 1.5, 1/s**2)/s
    print('  d=%d a=%.4f  %.4f (内側の差分) %.4f (外側)  上界 %.4f' % (d, a, (1/(d-1)-0-(Dp(1-h, a)-Ep(1-h))-1/(d-1))/h, (Dp(1+h, a)-Ep(1+h))/h, -2/((d-1)*(d-3))))
# 2節「約束を替えると」: 帰り道 1:1.4:60 の中間軸
def pi(A):
    A = A/np.exp(np.log(A).mean())
    return np.array([quad(lambda x: A[i]*np.exp(x)/(1+2*A[i]*np.exp(x))*np.prod((1+2*A*np.exp(x))**-.5), -40, 60, limit=400, epsabs=1e-12, epsrel=1e-11)[0] for i in range(3)])
a0 = np.log([1, 1.4, 60.]); a0 -= a0.mean()
sol = solve_ivp(lambda t, a: pi(np.exp(-2*a))-pi(np.exp(2*a)), (0, 4.2), a0, rtol=1e-9, atol=1e-11, dense_output=True)
def ab(t): l2 = np.exp(2*sol.sol(t)); return l2[0]/l2[1], l2[2]/l2[1]
x, w = np.polynomial.legendre.leggauss(120); x = (x+1)/2; w = w/2
for _ in range(2): w = w*6*x*(1-x); x = 3*x*x-2*x**3
ph = 2*np.pi*(np.arange(120)+.5)/120
def Neg(s, a, b):
    """裏側の部分 <k (-log|cos|) ; k<0>"""
    if s <= 1: return 0.
    A = np.arccos(1/s); al = A*x; t = np.cos(al)[:, None]; r = np.sin(al)[:, None]; k = 1-s*t; y, z = r*np.cos(ph), r*np.sin(ph)
    c = np.abs(k)/(np.sqrt(t*t+y*y/a+z*z/b)*np.sqrt((t-s)**2+a*y*y+b*z*z)); return np.sum(A*w*np.sin(al)/2*(-k*np.log(np.where(k == 0, 1, c))).mean(1))
def slope(s, t, m, h=1e-5): a, b = ab(t); return fp(s, a, b)-m*(Neg(s+h, a, b)-Neg(s-h, a, b))/(2*h)
S = np.r_[1.0005, np.linspace(1.002, 1.4, 200)]
print('2節: 裏側を足し算(m=2)・表だけ(m=1) の、境界外の根')
for m, T in ((2, (2.5, 2.53, 2.534, 2.536)), (1, (2.55, 2.6, 2.62, 2.625, 2.63, 2.635, 2.64, 2.65))):
    for t in T:
        v = np.array([slope(s, t, m) for s in S]); j = np.where(v[1:]*v[:-1] < 0)[0]; print('  m=%d t=%.3f' % (m, t), [round(brentq(lambda s: slope(s, t, m), S[i], S[i+1]), 4) for i in j])
