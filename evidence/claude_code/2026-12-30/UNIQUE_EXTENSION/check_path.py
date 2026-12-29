"""監査の文書の t の値の検算。帰り道 a' = -grad Phi(a), a = log l, sum a = 0,
Phi = <log|L xi|> + <log|L^-1 xi|>、始まりは 1 : 1.4 : 60(体積を1にそろえる)。浮動小数。
定義の出どころ: evidence/triaxial-chat の WAY_BACK_DRAFT/REQUEST_CHECK_PROP2.md。"""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from check_numeric import sphere, klog, Cc

def pi(A):
    """<A_i xi_i^2 / sum A xi^2> を一次元積分で。"""
    A = A/np.exp(np.log(A).mean())
    f = lambda x, i: A[i]*np.exp(x)/(1+2*A[i]*np.exp(x))*np.prod((1+2*A*np.exp(x))**-.5)
    return np.array([quad(f, -40, 60, args=(i,), limit=400, epsabs=1e-12, epsrel=1e-11)[0] for i in range(3)])
rhs = lambda t, a: -(pi(np.exp(2*a))-pi(np.exp(-2*a)))
a0 = np.log([1, 1.4, 60.]); a0 -= a0.mean()
sol = solve_ivp(rhs, (0, 4.6), a0, rtol=1e-9, atol=1e-11, dense_output=True)
L = lambda t: np.exp(sol.sol(t))

def F(l, i, s, mode):
    q = s*np.eye(3)[i]; xi, w, k = sphere(q, 120, 60)
    c = k/(np.linalg.norm(xi/l, axis=1)*np.linalg.norm((xi-q)*l, axis=1))
    g = {'sign': 1.0, 'abs': np.sign(k), 'front': (k > 0)*1.0}[mode]
    return -np.sum(w*g*klog(k, c))
_F = F
def F(l, i, s, mode):
    if mode != 'abs1': return _F(l, i, s, mode)
    t = max(s, 1.0); m = 1+(t-1)**2/(2*t)          # d=3 の <|k|>
    return _F(l, i, s, 'abs')/m
def slope(l, i, s, mode='sign', h=1e-4): return (F(l, i, s+h, mode)-F(l, i, s-h, mode))/(2*h)
def crit(l, i, mode, S):
    v = [slope(l, i, s, mode) for s in S]
    return [('山' if v[j] > 0 else '谷', round(brentq(lambda s: slope(l, i, s, mode), S[j], S[j+1], xtol=1e-6), 4))
            for j in range(len(S)-1) if v[j]*v[j+1] < 0]
if __name__ == '__main__':
    for i, nm in ((1, '中間軸'), (0, '最短軸')):
        T = np.linspace(0, 4.6, 93); c = [Cc(L(t), i)[1] for t in T]
        r = [brentq(lambda t: Cc(L(t), i)[1], T[j], T[j+1]) for j in range(92) if c[j]*c[j+1] < 0]
        ts = brentq(lambda t: slope(L(t), i, 1.0, h=1e-5), 2, 3.4)
        print('%s: c_i=0 の t = %s (0<t<4.6 の刻み 0.05 での符号変化すべて)、表面を越える t = %.4f' % (nm, np.round(r, 4), ts))
    S = np.concatenate([np.linspace(.1, .96, 12), [.98, .99, .995, .999, 1.001, 1.005, 1.01, 1.02, 1.04, 1.07], np.linspace(1.1, 3, 20), np.geomspace(3.3, 40, 14)])
    for t in (2.3, 2.45, 2.5, 2.53, 2.54, 2.6, 2.7, 2.8, 2.85, 2.9, 3.5, 4.0, 4.1, 4.2):
        print('中間軸 t=%.2f' % t, {m: crit(L(t), 1, m, S) for m in ('sign', 'abs', 'abs1', 'front')})
    l = L(brentq(lambda t: slope(L(t), 1, 1.0, h=1e-5), 2, 3.4))
    print('表面を越える形での、外側の傾き/δ (δ=s-1):  F =', round(_F(l, 1, 1.0, 'sign'), 5))
    for d in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3):
        print('  δ=%.0e' % d, {m: round(slope(l, 1, 1+d, m, d/20)/d, 4) for m in ('sign', 'abs', 'abs1', 'front')})
