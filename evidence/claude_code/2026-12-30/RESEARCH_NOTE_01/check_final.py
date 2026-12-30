"""最終確認（草稿 v0.5）のための短い計算。引数：tip | ell"""
import sys
from gravity import *
from mpmath import mp, mpf, quad as mq, sqrt as msq, beta, findroot
W = mpf(4)/3/mpf('1.3')**3
def make(p):
    """一様な回転体、半径 = q(1-y²)^p（p = 1 が円すい、p > 1 はもっと鋭い先、p < 1 は鈍い先）。s = 1+u"""
    I = beta(mpf(1)/2, 2*mpf(p)+1)                      # ∫(1-y²)^{2p} dy
    def h(L, u):
        L, u = mpf(L), mpf(u); q2 = mpf(4)/3/(L*I); z = (1+u)*L
        def f(v, t):
            r = q2*(v*(2-v))**(2*p); w = msq(t*t+r); return r/(w*(w+t)) if w else mpf(0)
        lad = {mpf(10)**(-k) for k in range(1, 13)} | {abs(u)*c for c in (mpf('.1'), mpf('.5'), mpf(2), mpf(10))}
        if u < 0:                                        # 中の点では、その場所の半径の大きさでも区切る
            e = -u; rad = msq(q2)*(2*e)**p/L; lad |= {e+s*c*rad for s in (-1, 1) for c in (mpf('.3'), 3, 30)}
        P = lambda a, b: [a]+sorted(x for x in lad if a < x < b)+[b]
        g = lambda v: f(v, L*abs(u+v)); c = max(-u, mpf(0))
        near = mq(g, P(c, mpf(1)))-(mq(g, P(mpf(0), c)) if c else 0)
        return 2*L/z*(near+mq(lambda v: f(v, z+L*(1-v)), P(mpf(0), mpf(1))))
    return h
def arrive(h, u, lo='1.0', hi='2.6'):
    lo, hi = mpf(lo), mpf(hi)
    for _ in range(40):
        m = (lo+hi)/2; lo, hi = (m, hi) if h(m, u) > W else (lo, m)
    return (lo+hi)/2
def tip():
    mp.dps = 20; h = make(mpf(1)); x = mpf('1e-3')
    hR = lambda L, u: (h(L*mp.exp(x/1.5), u)-h(L*mp.exp(-x/1.5), u))/(2*x)
    hs = lambda h, L, u: (h(L, u*mpf('1.01'))-h(L, u*mpf('.99')))/(u/50)
    L0 = arrive(h, 0); print('円すい：L0=%.6f' % float(L0))
    for k in (1, 2, 3, 4, 6, 8):
        o = []
        for sg in (-1, 1):
            u = sg*mpf(10)**(-k); L = arrive(h, u); o += [float(abs(hR(L, u)/hs(h, L, u))), float(abs(hR(L0, 0)/hs(h, L0, u)))]
        print('  1e-%d  内：その場所に来る形で %.4f、先端に来た形で %.4f   外：%.4f、%.4f' % (k, *o))
    print('  傾きの大きさの、1桁ごとの増え方（先端に来た形）')
    v = {sg: [abs(hs(h, L0, sg*mpf(10)**(-k))) for k in range(1, 9)] for sg in (-1, 1)}
    for sg, nm in ((-1, '内'), (1, '外')): print('   ', nm, ['%.4f' % float(b-a) for a, b in zip(v[sg], v[sg][1:])])
    for p in ('1.5', '2', '.75'):
        g = make(mpf(p)); L = arrive(g, 0); d = (g(L*mp.exp(x/1.5), 0)-g(L*mp.exp(-x/1.5), 0))/(2*x)
        print('半径 ∝ (1-y²)^%s：L0=%.5f' % (p, float(L)), ' 傾き 内', ['%.4f' % float(hs(g, L, -mpf(10)**(-k))) for k in (2, 3, 4, 5, 6)], ' 外', ['%.4f' % float(hs(g, L, mpf(10)**(-k))) for k in (2, 3, 4, 5, 6)], ' 外の速さ(1e-6) %.4f' % float(abs(d/hs(g, L, mpf('1e-6')))))
def ell():
    # 層の楕円体の h は、R と s と密度だけの一重積分になる
    def simple(kind, R, s, rho):
        m = min(s, 1.); S = max(s, 1.); D = lambda t: R*R*(S*S-t*t)+t*t
        return quad(lambda t: 4*rho((m*t)**2)*t*t/(S*S*np.sqrt(D(t)) if kind == 'oblate' else S*D(t)), 0, 1, epsabs=1e-13, epsrel=1e-12, limit=300)[0]
    print('短い式と方法 A の差の最大 %.1e' % max(abs(simple(k, R, s, lambda m2: 1+d*(m2-.6))-h_ell(k, R, s, d)) for k in ('oblate', 'prolate') for R in (1., 1.7, 4.) for s in (.1, .6, 1., 1.2, 2.) for d in (-.5, .5)))
    for nm, rho in [('d=%.2f' % d, (lambda d: lambda m2: 1+d*(m2-.6))(d)) for d in (.25, .75)]+[('中心が表面の %d 倍' % (1+c), (lambda c: lambda m2: (1+c*(1-m2))/(1+.4*c))(c)) for c in (1, 4, 20)]+[('途中が高い', lambda m2: (.6+2.6*m2-2.4*m2*m2)/(.6+1.56-7.2/7))]:
        for k in ('oblate', 'prolate'):
            h = lambda R, s: simple(k, R, s, rho); R = brentq(lambda R: h(R, 1)-W2, 1, 60); e = 1e-3; hR = (h(R*np.exp(e), 1)-h(R*np.exp(-e), 1))/(2*e); o = [(-3*h(R, 1)+4*h(R, 1+q)-h(R, 1+2*q))/(2*q) for q in (-e, e)]
            print('  ', nm, k, 'R表面=%.4f 速さ 内 %.4f 外 %.4f' % (R, abs(hR/o[0]), abs(hR/o[1])))
{'tip': tip, 'ell': ell}[sys.argv[1]]()
