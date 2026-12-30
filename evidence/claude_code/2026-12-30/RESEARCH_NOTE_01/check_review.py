"""第二段：草稿 v0.1 の、第一段になかった数と主張の確認。"""
import sys
from gravity import *
from gravity import _seg
from mpmath import mp, mpf, quad as mq, sqrt as msq
def tip():
    print('== とがった先端：n = -1、半径 = q(1-y²)、先端は円すい')
    mp.dps = 25
    def h(L, u):                       # s = 1 + u。y = 1 - v と置いて、先端の桁落ちを避ける
        L, u = mpf(L), mpf(u); q2 = 1/(L*mpf('0.8')); z = (1+u)*L
        def f(v, t):
            r = q2*(v*(2-v))**2; w = msq(t*t+r); return r/(w*(w+t)) if w else mpf(0)
        lad = {mpf(10)**(-k) for k in range(1, 13)} | {abs(u)*c for c in (mpf('.1'), mpf('.5'), mpf(2), mpf(10))}
        P = lambda lo, hi: [lo]+sorted(x for x in lad if lo < x < hi)+[hi]
        g = lambda v: f(v, L*abs(u+v)); c = max(-u, mpf(0))
        near = mq(g, P(c, mpf(1)))-(mq(g, P(mpf(0), c)) if c else 0)
        return 2*L/z*(near+mq(lambda v: f(v, z+L*(1-v)), P(mpf(0), mpf(1))))
    W = mpf(4)/3/mpf('1.3')**3; lo, hi = mpf('1.2'), mpf('2.2')
    for _ in range(45):
        m = (lo+hi)/2; lo, hi = (m, hi) if h(m, 0) > W else (lo, m)
    Ls = (lo+hi)/2; r = lambda L: float(L**1.5*msq(mpf('0.8')))
    hR = (h(Ls*mp.exp(mpf('1e-3')/1.5), 0)-h(Ls*mp.exp(-mpf('1e-3')/1.5), 0))/mpf('2e-3'); q2 = 1/(Ls*mpf('.8')); c2 = 4*q2/Ls**2
    print('  先端に来る L=%.6f 比=%.5f  dh/dlog比=%.5f  円すいの傾き c²=%.4f' % (float(Ls), r(Ls), float(hR), float(c2)))
    old = {}
    for k in range(1, 9):
        o = []
        for sg in (-1, 1):
            e = mpf(10)**(-k); d = (h(Ls, sg*e*mpf('1.01'))-h(Ls, sg*e*mpf('.99')))/(sg*e/50); o.append((float(d), float(-hR/d), float(d-old.get(sg, 0)))); old[sg] = d
        print('  |1-s|=1e-%d  内: dh/ds=%.4f 速さ %.4f (1桁ごとの差 %.4f)   外: %.4f 速さ %.4f (差 %.4f)' % (k, o[0][0], o[0][1], o[0][2], o[1][0], o[1][1], o[1][2]))
def spins():
    print('== 3節：密度と自転を替える（潰した球）。(表面に来るR, 中心に来るR, 球で中心の h > ω² か)')
    for r0 in (1.1, 1.3, 1.6):
        w = (4/3)/r0**3; o = []
        for d in (-.5, 0., .5, 1.2, 1.6):
            R = [brentq(lambda R: h_ell('oblate', R, s, d)-w, 1, 400) if h_ell('oblate', 1, s, d) > w else None for s in (1, 0)]
            o.append((d, [x and round(x, 4) for x in R]))
        print('  r0=%.1f' % r0, o)
    print('  外が重い物体の、つり合う所の数（中は h が増え、外は減るので、h(0)、h(1) と ω² の大小で数えられる）')
    for r0 in (1.1, 1.3, 1.6):
        for d in (.5, 1.2, 1.6):
            w = (4/3)/r0**3; g = lambda R, s: h_ell('oblate', R, s, d); Rs = brentq(lambda R: g(R, 1)-w, 1, 400); o = []; ok = True
            for R in (1, 1+.5*(Rs-1), Rs*.999, Rs*1.001):
                o.append(int(g(R, 0) < w < g(R, 1))+int(g(R, 1) > w)); v = np.diff([g(R, s) for s in np.linspace(0, 1, 40)]); u = np.diff([g(R, s) for s in np.linspace(1, 3, 40)]); ok &= bool(v.min() > 0 and u.max() < 0)
            print('    r0=%.1f d=%.1f 数 (球, 途中, 表面に着く直前, 直後)' % (r0, d), o, '増減の確認', ok)
    print('  (4) (1/2)|dA/dlogR| =', [round(abs((h_ell(k, R*1.0005, 0, 0)-h_ell(k, R/1.0005, 0, 0))/(2*np.log(1.0005)))/4, 5) for k, R in (('oblate', 3.875458), ('prolate', 2.259489))])
    ma = lambda e: 2*np.sqrt(1-e*e)/e**3*(3-2*e*e)*np.arcsin(e)-6*(1-e*e)/e**2
    print('  マクローリン回転楕円体の ω²/(πGρ) の最大 %.4f 、ここでの値 %.4f' % (max(ma(e) for e in np.linspace(.5, .9999, 5000)), W2))
def hump():
    print('== 密度が途中で山になる楕円体：rho = (0.6 + 2.6m² - 2.4m⁴)/平均、潰した球')
    mean = .6+2.6*3/5-2.4*3/7; rho = lambda m2: (.6+2.6*m2-2.4*m2*m2)/mean
    def h(R, s):
        a, b, c = axes('oblate', R); A = a*a; T = A*max(s*s, 1.); m2 = min(s*s, 1.)
        return 2*quad(lambda t: rho(m2*t*t)*2*t*t/np.sqrt((T+(b*b-A)*t*t)*(T+(c*c-A)*t*t))/np.sqrt(T), 0, 1, epsabs=1e-13, epsrel=1e-12)[0]
    S = np.linspace(0, 1.4, 281); print('  密度 中心 %.3f 最大 %.3f 表面 %.3f' % (rho(0), max(rho(x*x) for x in np.linspace(0, 1, 500)), rho(1.)))
    Rs, Rc = [brentq(lambda R: h(R, s)-W2, 1, 40) for s in (1, 0)]; print('  表面に来る R=%.4f  中心で生まれる R=%.4f' % (Rs, Rc))
    from scipy.optimize import minimize_scalar
    top = lambda R: (lambda m: (-m.fun, m.x))(minimize_scalar(lambda s: -h(R, s), bounds=(.2, 1), method='bounded', options={'xatol': 1e-10}))
    Rm = brentq(lambda R: top(R)[0]-W2, 2, 20); print('  二つが出会う R=%.4f  場所 s=%.4f' % (Rm, top(Rm)[1]))
    for R in (1, (1+Rc)/2, (Rc+Rs)/2, (Rs+Rm)/2, Rm+.01):
        v = [h(R, s)-W2 for s in S]; print('   R=%.4f' % R, [round(brentq(lambda s: h(R, s)-W2, S[i], S[i+1]), 4) for i in range(280) if v[i]*v[i+1] < 0])
def point():
    print('== 7節：R = 1.8 の外の一点。h = 0.37596（一様）となる赤道面の点を求め、中心が表面の 5 倍の物体と比べる')
    s = brentq(lambda s: h_ell('oblate', 1.8, s, 0)-.37596, 1, 3); d = -4/2.6   # (1+4(1-m²))/2.6 = 1 + d(m² - 0.6)
    print('  s=%.4f (x=%.4f)  中が重い物体の h=%.5f' % (s, s*1.8**(1/3), h_ell('oblate', 1.8, s, d)))
{'tip': tip, 'spins': spins, 'hump': hump, 'point': point}[sys.argv[1]]()
