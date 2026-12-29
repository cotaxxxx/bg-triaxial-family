"""設計書を開く前の自己点検: 定義の球面積分の勾配 vs 自分の一次元表示 c_i(q) - rho(|q|)."""
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_jacobi, gammaln
def sphere(d, n):
    # S^{d-1} の積求積: 最後が円(台形), 他は Gauss-Gegenbauer
    if d == 2:
        a = 2*np.pi*(np.arange(2*n)+.5)/(2*n)
        return np.c_[np.cos(a), np.sin(a)], np.full(2*n, 1/(2*n))
    t, w = roots_jacobi(n, (d-3)/2, (d-3)/2); w = w/w.sum()
    X, W = sphere(d-1, n)
    P = np.concatenate([np.c_[np.full(len(X), ti), np.sqrt(1-ti*ti)*X] for ti in t])
    return P, np.concatenate([wi*W for wi in w])
def grad_def(l, q, X, W, h=1e-5):
    def F(q):
        k = 1-X@q
        return W@(k*(np.log(np.linalg.norm((X-q)*l, axis=1))+np.log(np.linalg.norm(X/l, axis=1))-np.log(k)))
    d = len(l); I = np.eye(d)
    return np.array([(F(q+h*I[i])-F(q-h*I[i]))/(2*h) for i in range(d)])
def c(l, q, i):
    d = len(l); L = l**2
    def f(s):
        # tau = s/(1-s)
        T = s/(1-s); u = 1+T*L
        return np.prod(u)**-.5*L[i]/u[i]*(1-np.sum(q**2*T*L/u))**(d/2-1)/(1-s)**2
    return d/2*quad(f, 0, 1, epsabs=1e-12, epsrel=1e-11, limit=400)[0]
def rho(d, r):
    C = np.exp(gammaln(d/2)-gammaln((d-1)/2))/np.sqrt(np.pi)
    return -C*quad(lambda a: np.cos(a)*np.log1p(-r*np.cos(a))*np.sin(a)**(d-2), 0, np.pi, epsabs=1e-13, limit=400)[0]/r
if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for d, n in ((2, 400), (3, 80), (4, 40), (5, 24)):
        X, W = sphere(d, n)
        for _ in range(2):
            l = np.exp(rng.uniform(-.6, .6, d)); q = rng.normal(size=d); q *= .45/np.linalg.norm(q)
            g = grad_def(l, q, X, W); r = np.linalg.norm(q)
            m = np.array([(c(l, q, i)-rho(d, r))*q[i] for i in range(d)])
            print(d, "max|diff| = %.2e" % np.abs(g-m).max(), " |grad| = %.3e" % np.linalg.norm(g))
        print("   rho(1)*(d-1) =", rho(d, 1.0)*(d-1))
