"""草稿 v0.4 第7節と中心の型の照合。浮動小数の補助であり、証明ではない。"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'LOG_COST_DIMENSION_CHECK'))
sys.dont_write_bytecode = True
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from check_design import CS, G
from definition import Def
def I(k, T):                                   # v = k(1-x) = z^2 の形で計算
    f = lambda z: 2*z*np.exp((k-1)*np.log1p(-z*z/k))/np.sqrt(z*z+(k-z*z)/T**2) if z*z < k else 0.
    a = np.sqrt(k)/T; b = np.sqrt(k); p = sorted({0., min(a, b), min(5*a, b), min(1., b), min(3., b), min(8., b), b})
    return np.sqrt(k)/T*sum(quad(f, u, v, epsabs=0, epsrel=1e-11, limit=300)[0] for u, v in zip(p, p[1:]))
S = lambda d, T: d/2*I(d-1, T)-1; C = lambda d, T: d*I(d/2, T)-1      # (13)
e = 0
for d in (2, 3, 4, 5, 7):
    for T in (1., 1.7, 6., 20.):
        a = CS((1,)*(d-1)+(T,))[0]; e = max(e, abs(a[0]-C(d, T)/d), abs(a[1]-S(d, T)/(d-1)))
print("(13) の左辺と (11)(12): 差の最大 %.1e" % e)
TS = {2: 1.}; TC = {}
for d in range(2, 81):
    if d > 2: TS[d] = brentq(lambda T: S(d, T), 1, 3*d**1.5)
    TC[d] = brentq(lambda T: C(d, T), 1, 3*d**1.5)
print("S(2,1) = %.1e" % S(2, 1.)); print("T_S", [round(TS[d], 3) for d in range(2, 9)]); print("T_C", [round(TC[d], 3) for d in range(2, 9)])
print("d=2..80 で狭義に増えるか", all(TS[d+1] > TS[d] and TC[d+1] > TC[d] for d in range(2, 80)), " T_S<T_C", all(TS[d] < TC[d] for d in TC))
for d in (10**3, 10**5): print("d=%d" % d, "T_S/d^1.5 = %.5f  T_C/d^1.5 = %.5f" % tuple(brentq(lambda T: f(d, T), 1, 3*d**1.5)/d**1.5 for f in (S, C)), " 極限 %.5f %.5f" % (np.sqrt(np.pi)/2, np.sqrt(np.pi/2)))
print("優収束の抑え (k>=2): 違反", sum((1-v/k)**(k-1) > np.exp(-v/2)*(1+1e-14) for k in (2, 2.5, 3, 10, 100) for v in np.linspace(0, k, 400)))
print("逆の反例: 不等式は満たすが第 d-1 軸に対がない")
for d in (3, 4, 5, 6):
    l = np.ones(d); l[:d-2] = 1-.05*np.arange(d-2, 0, -1)/(d-2); l[-1] = TS[d]*(1+1e-4); a = CS(l)
    print("  l =", np.round(l, 5), " l_d/l_{d-1}>T_S:", l[-1]/l[-2] > TS[d], " l_d/l_1<T_C:", l[-1]/l[0] < TC[d], " S_{d-1} = %.2e" % a[d-2, 1], " 個数", 1+2*int(sum((a[:, 0] > 0) & (a[:, 1] < 0))))
r = np.random.default_rng(4); print("d=2 では逆も成り立つか:", all((CS((1, t))[0, 0] > 0 > CS((1, t))[0, 1]) == (1 < t < 3) for t in r.uniform(1.01, 5, 60)))
print("中心の型: C_j = 0 の形 (d=4), 定義からのヘッセ行列と四次の下降")
for l, j in (((1, 1.1, 1.2, None), 0), ((.8, 1, 1.2, None), 1), ((1, 1, 1, None), 0)):
    T = brentq(lambda T: G(l[:3]+(T,), j, 0.), 1.3, 40); l = np.array(l[:3]+(T,), float); D = Def(l, 24, 60); q = np.zeros(4); h = D.hess(q)
    q[j] = .1; g1 = (G(l, j, 1e-4)-G(l, j, 0.))/1e-4; print("  l =", np.round(l, 4), " 固有値", np.round(np.diag(h), 6), " C =", np.round(CS(l)[:, 0], 6), " F(re_j)-F(0) = %.4e, G'(0)r^4/4 = %.4e" % (D.F(q)-D.F(0*q), g1/4*1e-4))
