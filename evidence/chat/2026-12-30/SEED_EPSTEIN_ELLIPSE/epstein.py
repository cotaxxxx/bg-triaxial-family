
import mpmath as mp, numpy as np
mp.mp.dps = 20
def Z(s, y):
    s = mp.mpc(s); y = mp.mpf(y)
    t1 = 2*y**s*mp.zeta(2*s)
    t2 = 2*mp.sqrt(mp.pi)*mp.gamma(s-0.5)/mp.gamma(s)*y**(1-s)*mp.zeta(2*s-1)
    acc = mp.mpc(0); N = 1
    while True:
        term = mp.mpc(0)
        for k in range(1, N+1):
            if N % k == 0:
                term += (mp.mpf(k)/(N//k))**(s-0.5)
        term *= mp.besselk(s-0.5, 2*mp.pi*N*y)
        acc += term
        if abs(term) < mp.mpf(10)**(-18)*max(1, abs(acc)) and N > 2: break
        N += 1
    return t1 + t2 + 8*mp.pi**s/mp.gamma(s)*mp.sqrt(y)*acc
def Lam(s, y):
    s = mp.mpc(s); return mp.pi**(-s)*mp.gamma(s)*Z(s, y)
def line_vals(y):
    ts = np.arange(0.05, 25.0001, 0.05)
    return y, [float(mp.re(Lam(mp.mpc(0.5, t), y))) for t in ts]
