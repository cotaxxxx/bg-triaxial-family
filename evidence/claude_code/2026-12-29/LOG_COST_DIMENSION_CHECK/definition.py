"""定義の球面積分だけ: F, 勾配, ヘッセ行列。設計書や PRE_READ の表示は使わない。
最長軸(最後の座標)を極に取り, t = sinh(a x)/sinh(a) で t=0 の近くに点を集める。"""
import numpy as np
from scipy.special import roots_jacobi
from pre_read_check import sphere
class Def:
    def __init__(s, l, n, npol):
        s.l = l = np.asarray(l, float); s.d = d = len(l); X, W = sphere(d-1, n) if d > 2 else (np.array([[1.], [-1.]]), np.array([.5, .5]))
        e = (d-3)/2; x, w = roots_jacobi(npol, e, e); a = np.arcsinh(max(l[-1]/l[:-1].min(), 1.01)); t = np.sinh(a*x)/np.sinh(a)
        w = w*((1-t*t)/(1-x*x))**e*np.cosh(a*x); w /= w.sum()
        s.X = np.concatenate([np.c_[np.sqrt(1-ti*ti)*X, np.full(len(X), ti)] for ti in t]); s.W = np.concatenate([wi*W for wi in w])
        s.c0 = np.log(np.linalg.norm(s.X/l, axis=1)); s.L2 = l*l
    def F(s, q):
        k = 1-s.X@q; return s.W@(k*(np.log(np.linalg.norm((s.X-q)*s.l, axis=1))+s.c0-np.log(k)))
    def g(s, q):
        k = 1-s.X@q; v = s.X-q; n2 = (v*v)@s.L2; P = .5*np.log(n2)+s.c0-np.log(k)
        return (s.W*(1-P))@s.X-(s.W*k/n2)@v*s.L2
    def hess(s, q):                                       # 積分の中で微分
        k = 1-s.X@q; v = (s.X-q)*s.L2; n2 = ((s.X-q)**2)@s.L2; X, W = s.X, s.W
        A = (X*(W/n2)[:, None]).T@v
        return A+A.T-(X*(W/k)[:, None]).T@X+np.diag(s.L2)*(W@(k/n2))-2*(v*(W*k/n2**2)[:, None]).T@v
