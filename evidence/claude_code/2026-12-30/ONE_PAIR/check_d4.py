"""d=4, a=(2,.5,3), s=0.5 の D'/s の式を、別の種の乱数と、確定的な求積で見直す。"""
import numpy as np
from other_d import Dv
a = np.array([2., .5, 3.]); s = .5; ref = s*Dv(s, 4, a[None])[0]; print('式 %.10f' % ref)
M = []
for seed in range(11, 23):
    r = np.random.default_rng(seed); u = r.normal(size=(2000000, 4)); u *= (r.random(len(u))**.25/np.sqrt((u**2).sum(1)))[:, None]
    M.append(((s-u[:, 0])/((s-u[:, 0])**2+(u[:, 1:]**2)@a)).mean())
M = np.array(M); print('乱数 200万点 x 12 種: %.6f ± %.6f, 差 %.2f 標準誤差' % (M.mean(), M.std(ddof=1)/12**.5, (M.mean()-ref)/(M.std(ddof=1)/12**.5)))
# 確定的: D = <(1 - s xi_1) log|L(xi - s e_1)|> (主張の使ってよい式の d 次元版) の中心差分。内部の点では滑らか
t, w = np.polynomial.legendre.leggauss(120); th = np.pi*(t+1)/2; wt = w*np.sin(th)**2; wt /= wt.sum()
z, wz = np.polynomial.legendre.leggauss(80); ph = 2*np.pi*(np.arange(120)+.5)/120
X = np.cos(th)[:, None, None]; R2 = np.sin(th)[:, None, None]**2; zz = z[None, :, None]; pp = ph[None, None]
T = R2*(a[0]*zz**2+(1-zz**2)*(a[1]*np.cos(pp)**2+a[2]*np.sin(pp)**2))
D = lambda s: np.einsum('i,j,ijk->', wt, wz/2, (1-s*X)*.5*np.log((X-s)**2+T))/120
h = 1e-4; print('求積の差分 %.10f' % ((D(s+h)-D(s-h))/(2*h)))
