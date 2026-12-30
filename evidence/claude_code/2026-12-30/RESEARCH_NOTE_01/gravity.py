"""重力と自転のつり合い。単位 pi*G = 1、平均密度 1、体積 4pi/3。h(s) = g(x)/x、x = s*a。"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
W2 = (4/3)/1.3**3

# ---- 楕円体（半軸 a: 見る軸、b, c: ほか。abc = 1）----
def axes(kind, R):
    return (R**(1/3), R**(1/3), R**(-2/3)) if kind == 'oblate' else (R**(2/3), R**(-1/3), R**(-1/3))
def h_ell(kind, R, s, d, side=0):
    """方法 A：h = 2 abc ∫_λ^∞ ρ(m²(u)) du /((a²+u)Δ)、m² = x²/(a²+u)、λ = max(x²−a², 0)。v = (a²+λ)/(a²+u) と置く"""
    a, b, c = axes(kind, R); A = a*a; T = A*max(s*s, 1.0); m2 = min(s*s, 1.0)
    # u + a² = T/v, v = t² で端をなめらかにする
    f = lambda t: (1+d*(m2*t*t-0.6))*2*t*t/np.sqrt((T+(b*b-A)*t*t)*(T+(c*c-A)*t*t))/np.sqrt(T)
    return 2*quad(f, 0, 1, epsabs=1e-14, epsrel=1e-13, limit=200)[0]
def H_closed(kind, R, s):
    """方法 B の部品：一様な楕円体の閉じた式（λ を入れたもの）"""
    a, b, c = axes(kind, R); lam = max(s*s-1, 0)*a*a; A = a*a+lam; C = c*c+lam
    if abs(R-1) < 1e-9: return (4/3)/A**1.5
    if kind == 'oblate':   # 見る軸は長い二本の一つ、e² = a²−c²
        e = np.sqrt(a*a-c*c); return 2*(np.arcsin(e/np.sqrt(A))/e**3-np.sqrt(C)/(A*e*e))
    e = np.sqrt(a*a-c*c); y = e/np.sqrt(A); return 4*(np.arctanh(y)-y)/e**3
def h_layers(kind, R, s, d):
    """方法 B：ρ(m) を、大きさ m の一様な相似楕円体の重ね合わせにする。ρ = ρ(1) − ∫_m^1 2 d m' dm'"""
    I = lambda m: 2*d*m*H_closed(kind, R, s/m)
    pts = [0, s, 1] if 0 < s < 1 else [0, 1]
    return (1+0.4*d)*H_closed(kind, R, s)-sum(quad(I, p, q, epsabs=1e-13, epsrel=1e-12, limit=200)[0] for p, q in zip(pts, pts[1:]))

# ---- 楕円体でない回転体 ----
def body(n, L):
    q2 = 1/(L*(1+n/5)); w = (n-1)/(2*n) if n > 1 else 0.0
    return q2, L/np.sqrt(q2*(1-w)*(1+n*w))          # q², 長さ÷いちばん太い幅
X, WG = np.polynomial.legendre.leggauss(200)
def _seg(f, p, q):                                   # 両端に sin² の置き換え
    t = (X+1)*np.pi/4; return np.sum(WG*np.pi/4*f(p+(q-p)*np.sin(t)**2)*(q-p)*np.sin(2*t))
def h_body(n, L, s):
    """h(s) = (2/x)∫ sgn(z−z')[1 − |z−z'|/√((z−z')²+r²)] dz'。s = 0 は微分の式"""
    q2, _ = body(n, L); r2 = lambda y: q2*(1-y*y)*(1+n*y*y)
    if s == 0: return 4-2*2*_seg(lambda y: L*r2(y)/((L*y)**2+r2(y))**1.5, 0, 1)
    # z' = ±y を組にして、桁落ちを避ける
    z = s*L; near = lambda y: (lambda t, r: r/(np.sqrt(t*t+r)*(np.sqrt(t*t+r)+np.abs(t))))(z-L*y, r2(y))
    far = lambda y: (lambda t, r: r/(np.sqrt(t*t+r)*(np.sqrt(t*t+r)+t)))(z+L*y, r2(y))
    if s >= 1: return 2*L/z*_seg(lambda y: near(y)+far(y), 0, 1)
    return 2*L/z*(_seg(near, 0, s)-_seg(near, s, 1)+_seg(far, 0, 1))
def h_body_quad(n, L, s):
    q2, _ = body(n, L); r2 = lambda y: max(q2*(1-y*y)*(1+n*y*y), 0); z = s*L
    f = lambda y: np.sign(z-L*y)*(1-abs(z-L*y)/np.sqrt((z-L*y)**2+r2(y)+1e-300))
    p = [-1, s, 1] if s < 1 else [-1, 1]
    return 2*L/z*sum(quad(f, u, v, epsabs=1e-12, epsrel=1e-12, limit=500)[0] for u, v in zip(p, p[1:]))
