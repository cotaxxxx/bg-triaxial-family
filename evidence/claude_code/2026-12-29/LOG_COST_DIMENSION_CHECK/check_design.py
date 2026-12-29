"""DESIGN.md (628af80) の各式と、定義からの停留点の照合。浮動小数の補助であり、証明ではない。"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import gammaln
from pre_read_check import sphere, c as c_own, rho
Q = lambda f, a, b, **k: quad(f, a, b, epsabs=1e-12, epsrel=1e-11, limit=400, **k)[0]
def H(d, s):                                   # (1)
    s = np.asarray(s, float); t, w = np.polynomial.legendre.leggauss(200); t = (t+1)/2; w = w/2
    return d*((1-s[..., None]*(1-t*t))**((d-2)/2)@w)
def Bd(d, s):                                  # (3), T=cos a
    C = np.exp(gammaln(d/2)-gammaln((d-1)/2))/np.sqrt(np.pi)
    return C*Q(lambda a: np.sin(a)**d/(1-s*np.cos(a)**2), 0, np.pi)/(d-1)
def G(l, i, s):                                # A_i は自分の一次元表示 (設計書 (7) と下で照合)
    l = np.asarray(l, float); q = np.zeros(len(l)); q[i] = np.sqrt(s)
    return c_own(l, q, i)-Bd(len(l), s)
def CS(l): return np.array([[G(l, i, 0.), G(l, i, 1.)] for i in range(len(l))])
from definition import Def

def part_A():
    print("A. 設計書の式ごとの照合 (最大差)")
    for y in (.3, .9, 1.2, 2.5):               # (5)
        f = lambda a: np.log(abs(y-np.cos(a)))*(1-np.cos(2*a))/np.pi
        num = Q(f, 0, np.arccos(y))+Q(f, np.arccos(y), np.pi) if y < 1 else Q(f, 0, np.pi)
        u = y-np.sqrt(max(y*y-1, 0)); ex = y*y-.5-np.log(2) if y <= 1 else -np.log(2*u)+u*u/2
        print("  (5) y=%.1f  %.1e" % (y, abs(num-ex)))
    e = 0
    for s, v in ((.3, .7), (.8, .25)):         # (6)
        y = np.sqrt(s); J = lambda z: z*z-.5-np.log(2) if z <= 1 else -np.log(2*(z-np.sqrt(z*z-1)))+(z-np.sqrt(z*z-1))**2/2
        h = 1e-5; lhs = (J((y+h)/np.sqrt(v))-J((y-h)/np.sqrt(v)))/(2*h)/y
        e = max(e, abs(lhs-2/v*(1 if s <= v else 1-np.sqrt(1-v/s))))
    print("  (6) 両枝  %.1e" % e)
    for d in (2, 3, 4, 5, 6):                  # (4): 球内の一座標の密度 ~ (1-x^2)^{(d-1)/2}, X=cos a
        C = 1/Q(lambda a: np.sin(a)**d, 0, np.pi)
        def J(y):
            f = lambda a: C*np.sin(a)**d*np.log(abs(y-np.cos(a))); a0 = np.arccos(y); return Q(f, 0, a0)+Q(f, a0, np.pi)
        e = max(abs((J(y+1e-4)-J(y-1e-4))/2e-4-y*float(H(d, y*y))) for y in (.2, .6, .9)); print("  (4) d=%d  %.1e" % (d, e))
    rng = np.random.default_rng(5)
    for d, n in ((3, 80), (4, 40), (5, 22)):
        X, W = sphere(d, n); l = np.sort(np.exp(rng.uniform(-.5, .5, d))); L2 = l*l; n2 = (X*X)@L2
        e7 = e14 = 0
        for i in range(d):
            for s in (.2, .5, .8):
                q = np.zeros(d); q[i] = r = np.sqrt(s); own = c_own(l, q, i); w2 = L2[i]*X[:, i]**2/n2
                e7 = max(e7, abs(W@(w2*H(d, s*w2))-own)); u = X[:, i]; R = np.sqrt(1-s+s*u*u)
                a14 = d/(2*(d-1)*r)*(W@(L2[i]/n2*u*((R+r*u)**(d-1)-(R-r*u)**(d-1)))); e14 = max(e14, abs(a14-own))
        D = Def(l, n, 2*n); q = rng.normal(size=d); q *= .4/np.linalg.norm(q); g = D.g(q); h = 1-q@q; e9 = 0; mn = 9
        gt, gw = np.polynomial.legendre.leggauss(12)
        for i in range(d):
            for j in range(i+1, d):
                cc = X@q-X[:, i]*q[i]-X[:, j]*q[j]; I = 0
                for a, wa in zip(gt, gw):
                    for b, wb in zip(gt, gw):
                        t = cc+a*q[i]*X[:, i]+b*q[j]*X[:, j]; U = np.arcsinh(t/np.sqrt(h))
                        I = I+wa*wb*d*h**(d/2)*np.cosh(d*U)/(h+t*t)*(d-np.tanh(U)*np.tanh(d*U))
                M = W@(X[:, i]**2*X[:, j]**2/n2*I)/4; mn = min(mn, M)
                e9 = max(e9, abs(q[i]*g[j]-q[j]*g[i]-(L2[j]-L2[i])*q[i]*q[j]*M))
        print("  d=%d  (7) %.1e  (14) %.1e  (8)(9) %.1e (min M=%.3f)" % (d, e7, e14, e9, mn))
    print("  (12) 最長軸 S >= (d-2)/(2(d-1)) の最小余裕:", end=" ")
    m = 9
    for _ in range(300):
        d = rng.integers(2, 8); l = np.sort(np.exp(rng.uniform(-1.5, 1.5, d))); m = min(m, G(l, d-1, 1.)-(d-2)/(2*(d-1)))
    print("%.2e" % m)
    bad = 0
    for _ in range(300):
        d = rng.integers(2, 8); l = np.sort(np.exp(rng.uniform(-1.5, 1.5, d)))
        for s in (0., .5, 1.): bad += np.any(np.diff([G(l, i, s) for i in range(d)]) <= 0)
    print("  (13) 順序の反例 (300 形 x 3):", bad)

def part_D():
    print("B. d=2, 3 : 公開版の定理 1-4")
    e = 0
    for t in (.2, 1/3, .5, .9):
        l = np.array([t, 1.]); C, S = CS(l)[0]; e = max(e, abs(C-(2*t/(1+t)-.5)), abs(S-(t-1)/(1+t)))
        if t > .34:
            s = brentq(lambda s: G(l, 0, s), 1e-9, 1-1e-9); e = max(e, abs(s-(1-((1-t)/(2*t))**2)))
    print("  定理1 C,S,場所(2): 最大差 %.1e ; B_2 と 1/(1+sqrt(1-s)): %.1e" % (e, max(abs(Bd(2, s)-1/(1+np.sqrt(1-s))) for s in (.1, .5, .9))))
    r = [brentq(lambda x: G((1, 1, x), 2, 0.), .1, .9), brentq(lambda x: G((1, 1, x), 2, 1.), .1, .95), brentq(lambda x: G((1, 1, x), 0, 1.), 1.2, 5), brentq(lambda x: G((1, 1, x), 0, 0.), 1.2, 9)]
    print("  定理4 lambda1..4 =", np.round(r, 6), " 1+sqrt2 =", round(1+2**.5, 6))
    f = lambda x: brentq(lambda y: G((x, 1, y), 1, 1.), 1.01, 9); x = brentq(lambda x: G((x, 1, f(x)), 0, 0.), .4, .99); print("  定理3 交点 =", round(x, 4), round(f(x), 4))
    print("  定理3 C2=0 の y :", [(x, round(brentq(lambda y: G((x, 1, y), 1, 0.), 1.01, 12), 3)) for x in (.1, .01, .001)], "-> 8")
    for l in ((.95, 1, 3), (.5, 1, 33/32), (.25, 1, 2)):
        a = CS(l); print("  定理2 例", l, "個数", 1+2*sum((a[:, 0] > 0) & (a[:, 1] < 0)))

def build(d, u, v):
    """§6.2 の構成: eps -> T0 -> すぐ左 -> 小さく分ける (番号は1始まり)"""
    eps = .5
    mk = lambda e, T: np.array([e]*(u-1)+[1.]*(v-u+1)+[T]*(d-v))
    while u > 1 and G(mk(eps, 1.), 0, 0.) >= 0: eps /= 1.5
    T0 = brentq(lambda T: G(mk(eps, T), u-1, 0.), 1.0001, 200); S0 = G(mk(eps, T0), u-1, 1.); T = 1+.8*(T0-1); f = .2
    while True:
        l = mk(eps, T)
        for a, b in ((0, u-1), (u-1, v), (v, d)):
            if b-a > 1: l[a:b] *= np.exp(f*(np.arange(b-a)-(b-a-1)/2)/(b-a))
        a = CS(l); J = [i+1 for i in range(d) if a[i, 0] > 0 > a[i, 1]]
        if J == list(range(u, v+1)) and np.all(np.diff(l) > 0): return l, T0, S0
        f /= 1.5; T = 1+(T-1+.02*(T0-1)/1.02) if T < .95*T0 else T
        if f < 1e-4: return None, T0, S0
if __name__ == "__main__":
    part_A(); part_D()
    print("C. §6.2 の構成どおりの全ての連続した一群")
    ok = tot = 0
    for d in (2, 3, 4, 5, 6):
        for u in range(1, d):
            for v in range(u, d):
                l, T0, S0 = build(d, u, v); tot += 1; ok += l is not None and S0 < 0
                if d in (4, 5): print("  d=%d {%d..%d}  T0=%.4f  S(T0)=%.4f  l=%s" % (d, u, v, T0, S0, None if l is None else np.round(l, 4)))
    print("  成功 %d / %d (d=2..6)" % (ok, tot))
