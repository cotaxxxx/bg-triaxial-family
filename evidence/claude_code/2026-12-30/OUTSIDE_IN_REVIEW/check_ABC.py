"""主張A・B・C の数値確認。左辺は D(q)=<k log|L(xi-q)|>(中身の平均+1/d と同じ、確認ずみ)の中心差分と、
中身の乱数平均 l_i^2 E_B[(q_i-u_i)/|L(u-q)|^2] の二通り。右辺は主張A の積分。"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from onepair import fp
Y = np.arange(-60, 60, .02)
def M(l, q):
    """M_i = (d/2) int l_i^2/(1+l_i^2 y) (1-sig)_+^{d/2-1} prod(1+l_j^2 y)^{-1/2} dy。境界外は sig=1 の点 y0 で切り y=y0(1-t^2)。"""
    d = len(l); l2 = l*l; sig = lambda y: np.sum(q*q*l2*y[:, None]/(1+l2*y[:, None]), 1)
    if q@q > 1:
        y0 = np.exp(brentq(lambda z: sig(np.array([np.exp(z)]))[0]-1, -60, 60, xtol=1e-14)); t, w = leggauss(400); t = (t+1)/2; w = w/2
        y = y0*(1-t*t); w = w*2*t*y0
    else: y = np.exp(Y); w = y*.02
    g = np.ones_like(y) if d == 2 else np.maximum(1-sig(y), 0)**(d/2-1)
    c = w*g*np.prod(1+l2*y[:, None], 1)**-.5
    return d/2*np.sum(c[:, None]*l2/(1+l2*y[:, None]), 0)
def sph(d, n=160):
    ph = 2*np.pi*(np.arange(2*n)+.5)/(2*n)
    if d == 2: ph = 2*np.pi*np.arange(4000)/4000; return np.column_stack([np.cos(ph), np.sin(ph)]), np.full(4000, 1/4000)
    if d == 3:
        z, w = leggauss(n); Zz, P = np.meshgrid(z, ph, indexing='ij'); R = np.sqrt(1-Zz**2)
        return np.stack([Zz, R*np.cos(P), R*np.sin(P)], -1).reshape(-1, 3), np.repeat(w/2/(2*n), 2*n)
    n = 70; X3, W3 = sph(3, 60); t, w = leggauss(n); a = np.pi*(t+1)/2; w = w*np.sin(a)**2; w /= w.sum()
    return np.concatenate([np.concatenate([np.full((len(X3), 1), np.cos(b)), np.sin(b)*X3], 1) for b in a]), np.concatenate([v*W3 for v in w])
def gradD(l, q, h=1e-4):
    X, w = sph(len(l)); D = lambda q: np.sum(w*(1-X@q)*.5*np.log((((X-q)*l)**2).sum(1)))
    return np.array([(D(q+h*e)-D(q-h*e))/(2*h) for e in np.eye(len(l))])
def mc(l, q, N=2000000):
    r = np.random.default_rng(7); u = r.normal(size=(N, len(l))); u *= (r.random(N)**(1/len(l))/np.sqrt((u*u).sum(1)))[:, None]
    v = l*l*(q-u)/(((u-q)*l)**2).sum(1)[:, None]; return v.mean(0), v.std(0)/N**.5
def G(r): return (1/(2*r)+(r*r-1)/(4*r*r)*np.log(abs((1+r)/(1-r))))/r     # d=3 の E'(r)/r
if __name__ == '__main__':
    np.set_printoptions(precision=8, suppress=True)
    print('A: q_i M_i | 差分 grad D | 最大差 | 乱数との差(標準誤差単位)')
    for l, q in (([1.3, 1, .7], [.3, .4, .2]), ([1.3, 1, .7], [.9, -.8, .5]), ([2, 1.1, .6], [-.2, .5, .6]), ([2, 1.1, .6], [.3, .7, 1.5]),
                 ([1.5, .8], [.4, .5]), ([1.5, .8], [1., .7]), ([1.4, 1.1, .9, .6], [.3, .2, -.4, .3]), ([1.4, 1.1, .9, .6], [.7, .6, .8, .9])):
        l, q = np.array(l, float), np.array(q, float); a = q*M(l, q); b = gradD(l, q); m, se = mc(l, q)
        print(' d=%d |q|=%.3f' % (len(l), np.linalg.norm(q)), a, b, '%.1e' % abs(a-b).max(), np.round((m-a)/se, 1))
    print('B: d=3、軸の外の点で |grad F| = |q_i (M_i - G)| の最小 (形ごとに乱数 1500 点、|q| は 0.05〜20、二つ以上の成分が |q| の 0.2 倍以上)')
    r = np.random.default_rng(2)
    for l in (np.array([1.3, 1, .7]), np.array([2, 1.1, .6])):
        best = 9
        for _ in range(1500):
            n = r.normal(size=3); n /= np.linalg.norm(n)
            if np.sum(abs(n) > .2) < 2: continue
            R = np.exp(r.uniform(np.log(.05), np.log(20))); m = M(l, R*n); best = min(best, np.linalg.norm(R*n*(m-G(R)))*(R+1/R)**1)
            assert np.all(np.diff(m[np.argsort(l)]) > 0)
        print('  L=%s  最小 (|grad F|*(R+1/R)) = %.3e、M_i は l_i について常に増加' % (l, best))
    print('C: a=b=R^2, R=R0+tau (R0 は s*=1 の形)。(s*-1)/tau と、(s*-1) log(1/|s*-1|)/tau')
    R0 = brentq(lambda R: fp(1., R*R, R*R), 1.5, 1.8, xtol=1e-15)
    for tau in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-8):
        for t in (tau, -tau):
            s = brentq(lambda s: fp(s, (R0+t)**2, (R0+t)**2), .9, 1.1, xtol=1e-15); d = s-1; print('  tau=%+.0e  %.5f  %.5f' % (t, d/t, d*np.log(1/abs(d))/t))
