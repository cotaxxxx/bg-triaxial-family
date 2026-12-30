from gravity import *
S = np.r_[np.linspace(0, .9, 46), np.linspace(.91, .999, 40), [1.], np.linspace(1.001, 1.06, 40), np.linspace(1.07, 1.6, 60), np.geomspace(1.65, 400, 60)]
def roots(h):
    v = np.array([h(s) for s in S])-W2; j = np.where(v[1:]*v[:-1] < 0)[0]
    return [round(brentq(lambda s: h(s)-W2, S[i], S[i+1], xtol=1e-13), 4) for i in j]
def mono(h, s):          # 単調さ：符号の並び
    v = np.diff([h(x) for x in s]); sg = np.sign(np.where(abs(v) < 1e-13, 0, v)); o = [int(sg[0])]
    for x in sg[1:]:
        if x and x != o[-1]: o.append(int(x))
    return o
D5 = lambda f, e: (f(-2*e)-8*f(-e)+8*f(e)-f(2*e))/(12*e)
def side(h, sgn, e=2e-4):  # s = 1 での片側の傾き（4次）
    f = [h(1+sgn*k*e) for k in range(5)]; return sgn*(-25*f[0]+48*f[1]-36*f[2]+16*f[3]-3*f[4])/(12*e)
print('omega^2 =', W2)
print('== 1. 楕円体')
for k in ('oblate', 'prolate'):
    for d in (-.5, 0., .5):
        g = lambda s, R: h_ell(k, R, s, d); Rs, Rc = [brentq(lambda R: g(s, R)-W2, 1, 40, xtol=1e-13) for s in (1, 0)]
        hR = D5(lambda t: g(1, Rs*np.exp(t)), 1e-3); ho, hi = side(lambda s: g(s, Rs), 1), side(lambda s: g(s, Rs), -1)
        print('%s d=%+.1f  R_surface=%.6f R_centre=%.6f | h_lnR=%.5f h_s in=%.5f out=%.5f jump=%.5f (-4rho_s=%.2f) | ds/dlnR in=%s out=%.5f' % (k, d, Rs, Rc, hR, hi, ho, ho-hi, -4*(1+.4*d), 'inf' if abs(hi) < 1e-8 else '%.5f' % (-hR/hi), -hR/ho))
        lo, up = min(Rs, Rc), max(Rs, Rc); T = [1, (1+lo)/2, lo-1e-3, lo+1e-3, (lo+up)/2, up-1e-3, up+1e-3, 10, 100]
        print('    ', [('%.4f' % R, roots(lambda s: g(s, R))) for R in (T if up-lo > .01 else T[:3]+T[6:])])
        print('     h の s での増減 内/外:', {(tuple(mono(lambda s: g(s, R), S[S <= 1])), tuple(mono(lambda s: g(s, R), S[S >= 1]))) for R in np.geomspace(1, 50, 25)}, ' h(0),h(1) は R で減る:', all(np.diff([g(s, R) for R in np.geomspace(1, 100, 80)]).max() < 0 for s in (0, 1)))
print('== 2. 回転体（比 = 長さ÷いちばん太い幅）')
for n in (-.6, -.3, 0, .5, 1, 2, 4):
    g = lambda s, L: h_body(n, L, s); Ls, Lc = [brentq(lambda L: g(s, L)-W2, .9, 4, xtol=1e-13) for s in (1, 0)]
    hR = D5(lambda t: g(1, Ls*np.exp(t/1.5)), 1e-3); ho, hi = side(lambda s: g(s, Ls), 1), side(lambda s: g(s, Ls), -1)
    print('n=%+.1f  surface L=%.5f ratio=%.5f | centre L=%.5f ratio=%.5f | h_s in=%.5f out=%.5f jump=%.5f | ds/dln(ratio) in=%s out=%.5f' % (n, Ls, body(n, Ls)[1], Lc, body(n, Lc)[1], hi, ho, ho-hi, 'inf' if abs(hi) < 1e-7 else '%.5f' % (-hR/hi), -hR/ho))
    lo, up = min(Ls, Lc), max(Ls, Lc); prev = None; ev = []
    for L in np.r_[np.linspace(.6, lo-.02, 25), np.linspace(lo-.02, up+.02, 161), np.linspace(up+.03, 6, 25)]:
        r = roots(lambda s: g(s, L)); c = (len(r), sum(x < 1 for x in r))
        if c != prev: ev.append(('比%.4f' % body(n, L)[1], '全%d 内%d' % c, r)); prev = c
    print('     数の変わり目:', ev)
    Lr = np.linspace(lo, up, 7) if up-lo > .01 else [lo]
    print('     間での場所:', [('%.4f' % body(n, L)[1], roots(lambda s: g(s, L))) for L in Lr[1:-1]])
    print('     h の増減 内/外 (L=lo..up):', {(tuple(mono(lambda s: g(s, L), S[S <= 1])), tuple(mono(lambda s: g(s, L), S[S >= 1]))) for L in Lr}, ' h(0),h(1) は L で減る (L>=1):', all(np.diff([g(s, L) for L in np.linspace(1, 8, 80)]).max() < 0 for s in (0, 1)))
