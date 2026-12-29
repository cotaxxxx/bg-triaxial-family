"""主張3と問5〜7の数値確認。numpy / scipy だけを使う。乱数の種は固定。
球面平均は q 方向を極にとり、k=0 の輪で t を分け、対数の特異点を変数変換でならす。
主張2・3の式は「比べる側」にだけ使い、左辺は定義から直接計算する。"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import digamma, gammaln
from scipy.integrate import quad

def frame(q):
    d = len(q); n = q/np.linalg.norm(q) if np.linalg.norm(q) > 0 else np.eye(d)[0]
    M = np.column_stack([n, np.eye(d)]); Q, _ = np.linalg.qr(M)
    Q = Q[:, :d]; Q[:, 0] = n
    return Q

def alpha_nodes(r, n):
    """t=cos(alpha)。alpha in [0,pi] を k=0 と両端で分け、端に点を集める(x -> 3x^2-2x^3 を二回)。"""
    cuts = [0.0, np.pi]
    if r > 1: cuts = [0.0, np.arccos(1/r), np.pi]
    x, w = leggauss(n); x = (x+1)/2; w = w/2
    for _ in range(2):
        w = w*6*x*(1-x); x = 3*x**2-2*x**3
    A = [a+(b-a)*x for a, b in zip(cuts[:-1], cuts[1:])]
    W = [(b-a)*w for a, b in zip(cuts[:-1], cuts[1:])]
    return np.concatenate(A), np.concatenate(W)

def sub_sphere(d, m):
    """S^{d-2} の点と重み(和が1)。d=2,3,4。"""
    if d == 2: return np.array([[1.0], [-1.0]]), np.array([.5, .5])
    ph = 2*np.pi*(np.arange(2*m)+.5)/(2*m)
    if d == 3: return np.column_stack([np.cos(ph), np.sin(ph)]), np.full(2*m, 1/(2*m))
    z, wz = leggauss(m); s = np.sqrt(1-z**2)
    Z, P = np.meshgrid(z, ph, indexing='ij'); S = np.sqrt(1-Z**2)
    W = (wz[:, None]/2*np.ones(2*m)/(2*m)).ravel()
    return np.column_stack([Z.ravel(), (S*np.cos(P)).ravel(), (S*np.sin(P)).ravel()]), W

def sphere(q, n, m):
    d = len(q); r = np.linalg.norm(q)
    a, wa = alpha_nodes(r, n); eta, we = sub_sphere(d, m)
    wa = wa*np.sin(a)**(d-2); wa = wa/(np.sqrt(np.pi)*np.exp(gammaln((d-1)/2)-gammaln(d/2)))
    Q = frame(q)
    loc = np.concatenate([np.repeat(np.cos(a)[:, None], len(eta), 0),
          (np.sin(a)[:, None, None]*eta[None]).reshape(-1, d-1)], axis=1)
    k = np.repeat(1-r*np.cos(a), len(eta))
    return loc@Q.T, (wa[:, None]*we[None]).ravel(), k

def klog(k, c):
    """k log|c|。k=0 では 0 と読む(依頼文の約束)。"""
    z = k == 0
    return np.where(z, 0.0, k*np.log(np.where(z, 1.0, np.abs(c))))

def F_direct(l, q, n=200, m=100):
    xi, w, k = sphere(q, n, m)
    c = k/(np.linalg.norm(xi/l, axis=1)*np.linalg.norm((xi-q)*l, axis=1))
    return -np.sum(w*klog(k, c))
def D_direct(l, q, n=200, m=100):
    xi, w, k = sphere(q, n, m); return np.sum(w*k*np.log(np.linalg.norm((xi-q)*l, axis=1)))
def E_direct(d, r, n=200):
    a, wa = alpha_nodes(r, n); wa = wa*np.sin(a)**(d-2)
    wa = wa/(np.sqrt(np.pi)*np.exp(gammaln((d-1)/2)-gammaln(d/2)))
    k = 1-r*np.cos(a); return np.sum(wa*klog(k, k))
def const(l):
    d = len(l); xi, w, _ = sphere(np.eye(d)[0]*.5, 200, 100)
    return np.sum(w*np.log(np.linalg.norm(xi/l, axis=1)))
def const_1d(l):
    f = lambda x: .5*((1+np.exp(x))**(-len(l)/2)-np.prod((1+np.exp(x)/l**2)**-.5))
    return quad(f, -45, 90, limit=500, epsabs=1e-13)[0]

def ball_mean(l, q, nr=60, n=120, m=60):
    """d=3 の中身の平均。球座標 u=rho*xi の三重求積(発散定理は使わない)。
    内部の q では rho=|q| の球殻で分ける。"""
    r = np.linalg.norm(q); cuts = [0, 1] if r >= 1 else [0, r, 1]
    x, w = leggauss(nr); x = (x+1)/2; w = w/2
    for _ in range(2): w = w*6*x*(1-x); x = 3*x**2-2*x**3
    tot = 0; Q = frame(q); eta, we = sub_sphere(3, m)
    y, wy = leggauss(n); y = (y+1)/2; wy = wy/2
    for _ in range(2): wy = wy*6*y*(1-y); y = 3*y**2-2*y**3
    a = np.pi*y; wa = np.pi*wy*np.sin(a)/2
    xi = np.concatenate([np.repeat(np.cos(a)[:, None], len(eta), 0),
         (np.sin(a)[:, None, None]*eta[None]).reshape(-1, 2)], axis=1)@Q.T
    W = (wa[:, None]*we[None]).ravel()
    for A, B in zip(cuts[:-1], cuts[1:]):
        for xx, ww in zip(x, w):
            rho = A+(B-A)*xx
            tot += (B-A)*ww*3*rho**2*np.sum(W*np.log(np.linalg.norm((rho*xi-q)*l, axis=1)))
    return tot
def ball_mc(l, q, N=4_000_000, seed=1):
    g = np.random.default_rng(seed); u = g.normal(size=(N, 3))
    u *= (g.random(N)**(1/3)/np.linalg.norm(u, axis=1))[:, None]
    v = np.log(np.linalg.norm((u-q)*l, axis=1)); return v.mean(), v.std()/np.sqrt(N)

def Cc(l, i):
    d = len(l); o = np.sum(l**2)-l[i]**2
    C = np.log(l[i])+1/d-1+.5*(digamma(d/2)-digamma(.5))+const_1d(l)
    return C, (3*o-(d*d-1)*l[i]**2)/(6*(d+2)*l[i]**2)

if __name__ == '__main__':
    Ls = [np.array([1.3, 1.0, .7]), np.array([2.0, 1.1, .6])]
    n0 = np.array([.48, -.6, .64])
    print('== 主張3 (d=3):  D 直接 | 中身の平均+1/3 (求積) | 差 | 乱数による中身の平均+1/3 ± 標準誤差')
    print('== 主張2       :  F 直接 - (D - E + <log|L^-1 xi|>)')
    for l in Ls:
        print('L =', l, ' <log|L^-1 xi|> 球面求積 %.13f / 一次元積分 %.13f' % (const(l), const_1d(l)))
        for r in (.3, .8, 1.25, 3.0):
            q = r*n0; D = D_direct(l, q); B = ball_mean(l, q)+1/3; mc, se = ball_mc(l, q)
            res = F_direct(l, q)-(D-E_direct(3, r)+const(l))
            print('  |q|=%.2f  %.10f | %.10f | %+.1e | %.6f ± %.6f || %+.1e' % (r, D, B, D-B, mc+1/3, se, res))
    print('== 問5: s^2 (F(s e_i) - C_i) と c_i')
    for l in Ls+[np.array([1.5, .8]), np.array([1.4, 1.1, .9, .6])]:
        d = len(l); m = 100 if d < 4 else 24
        print('d=%d L=%s' % (d, l))
        for i in range(d):
            C, c = Cc(l, i)
            v = [s*s*(F_direct(l, s*np.eye(d)[i], 160, m)-C) for s in (5., 10., 20., 40.)]
            print('  i=%d C=%+.10f c=%+.8f :' % (i+1, C, c), ' '.join('%+.8f' % x for x in v),
                  ' 外挿 %+.8f' % ((4*v[2]-v[1])/3))
    l = np.array([1.0, 1.2, np.sqrt(8/3-1.44)]); C, c = Cc(l, 0)
    print('c_1=0 の例 L=%s c=%.1e :' % (l, c), [float('%.3e' % (s*s*(F_direct(l, s*np.eye(3)[0])-C))) for s in (5., 10., 20., 40.)])
    print('== 問5 の補足: 軸でない方向 n (d=3)')
    for l in Ls:
        a, b = np.sum((l*n0)**2), np.sum(l**4*n0**2)
        C = .5*np.log(a)+1/3+const_1d(l); c = np.sum(l**2)/(10*a)-b/(5*a*a)-1/6
        print('  L=%s c=%+.8f :' % (l, c), ' '.join('%+.8f' % (s*s*(F_direct(l, s*n0)-C)) for s in (10., 20., 40.)))
    print('== 問6: E\'(1±h) (定義の差分) と 1/(d-1);  E\'\'(1±h)')
    for d in (2, 3, 4, 5):
        for h in (1e-2, 1e-3, 1e-4):
            e = h/50; g = lambda r: (E_direct(d, r+e, 400)-E_direct(d, r-e, 400))/(2*e)
            e2 = h/10; g2 = lambda r: (E_direct(d, r+e2, 400)-2*E_direct(d, r, 400)+E_direct(d, r-e2, 400))/e2**2
            print('  d=%d h=%.0e  内 %.6f 外 %.6f  1/(d-1)=%.6f | 二階 内 %+.4f 外 %+.4f' % (d, h, g(1-h), g(1+h), 1/(d-1), g2(1-h), g2(1+h)))
    print('== 主張4: L^-2 q・∇D (D の中心差分) と、平均 <(|q|^2-q・u)/|L(u-q)|^2>>0 の符号 (d=3)')
    for l in Ls:
        for r in (1.0, 1.05, 2.0):
            q = r*n0; v = q/l**2; e = 1e-4
            print('  L=%s |q|=%.2f  %+.8f' % (l, r, (D_direct(l, q+e*v)-D_direct(l, q-e*v))/(2*e)))
    print('== 問7(c): beta=1 の反例の差 P=<k;k<0> と傾き (d=2,3,4)')
    for d in (2, 3, 4):
        for h in (1e-1, 1e-2, 1e-3):
            def P(r):
                a, w = alpha_nodes(r, 200); w = w*np.sin(a)**(d-2)/(np.sqrt(np.pi)*np.exp(gammaln((d-1)/2)-gammaln(d/2)))
                k = 1-r*np.cos(a); return np.sum((w*k)[k < 0])
            e = h/50
            print('  d=%d h=%.0e P=%.3e P\'=%.3e' % (d, h, P(1+h), (P(1+h+e)-P(1+h-e))/(2*e)))
    print('== 問6: F の表面での法線方向の値と差分 (d=3, 定義から直接)')
    l = Ls[0]
    for h in (1e-1, 1e-2, 1e-3):
        f = lambda r: F_direct(l, r*n0, 300, 200)
        print('  h=%.0e F内 %.8f F外 %.8f  片側の傾き 内 %.6f 外 %.6f' % (h, f(1-h), f(1+h), (f(1-h)-f(1-2*h))/h, (f(1+2*h)-f(1+h))/h))
