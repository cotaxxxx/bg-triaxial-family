"""ほかの次元(numpy/scipy)。J_d = D'/s - E'/s。D'/s = (d/2) int (v-sig)^{d/2-1}(v-1)^{d/2-1} v^{-(d+1)/2}/prod sqrt(v-1+a_j) dv。
しきい Sum a_j = (d^2-1)/3。"""
import numpy as np, sys
from scipy.special import hyp2f1
Z = np.arange(-60, 60, .25)
def G(s, d):
    q = s*s
    if s == 1: return 1/(d-1)
    return hyp2f1(.5, 1, d/2+1, q)/d if s < 1 else hyp2f1(1-d/2, 1, 1.5, 1/q)/q
def Dv(s, d, A):
    m = max(1, s*s); x = (m-1)+np.exp(Z); v = x+1
    lg = (d/2-1)*(np.log(m-s*s+np.exp(Z))+np.log(x))-(d+1)/2*np.log(v)+Z
    return d/2*np.exp(lg[None]-.5*np.log(x[None, None]+A[..., None]).sum(1)).sum(-1)*(Z[1]-Z[0])
r = np.random.default_rng(5)
S = np.unique(np.concatenate([np.geomspace(.02, 60, 150), 1-np.geomspace(1e-5, .2, 15), 1+np.geomspace(1e-5, .3, 20)]))
if __name__ == '__main__':
    for d in map(int, sys.argv[1:]):
        n = 1200; th = (d*d-1)/3
        A = np.exp(r.uniform(np.log(.01), np.log(400), (n, d-1)))
        A = np.concatenate([A, A/A.sum(1, keepdims=True)*th*np.exp(r.uniform(-.3, 2.5, (n, 1)))])  # しきいの近くも厚く
        k = Dv(0., d, A)-1/d; prev = np.sign(k); ch = np.zeros(len(A), int); up = np.zeros(len(A), int); badlow = 0
        for s in S:
            v = Dv(s, d, A)-G(s, d); eps = 1e-12*G(s, d); g = np.where(abs(v) < eps, prev, np.sign(v))
            ch += g != prev; up += g > prev; prev = g
        big = A.sum(1) > th; mis = big & (k > 0) & (ch == 0)
        # G(sig) の山の位置と、U=0 の二番目の根 v2 = 1/sin^2(2pi/d)
        q = np.linspace(1, .6*d+3, 4000); pk = q[np.argmax([G(np.sqrt(t), d) for t in q])]
        print('d=%d 形 %d: 符号変化の回数 %s, 負→正 %d, しきい以下で変化または負 %d, しきい超 kappa<=0 で変化 %d, しきい超 kappa>0 で変化なし %d | G の山 sig=%.4f, v2=%.4f' % (
            d, len(A), dict(zip(*map(lambda t: t.tolist(), np.unique(ch, return_counts=True)))), up.sum(), np.sum(~big & ((ch > 0) | (k <= 0))), np.sum(big & (k <= 0) & (ch > 0)), np.sum(big & (k > 0) & (ch == 0)), pk, 1/np.sin(2*np.pi/d)**2 if d > 4 else 1), flush=True)
        for i in np.where(mis)[0]: print('     変化なしの形: d*kappa=%.2e, 和/しきい-1=%.2e, 走査の端での d*J = %.1e, %.1e' % (d*k[i], A[i].sum()/th-1, *[d*(Dv(q, d, A[i:i+1])[0]-G(q, d)) for q in (S[0], S[-1])]))
