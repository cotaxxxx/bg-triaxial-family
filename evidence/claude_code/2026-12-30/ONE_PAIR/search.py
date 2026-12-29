"""反例探し(d=3): 格子と乱数の形で、s を動かして J=f'/(1.5 s) の符号の変化を数える。"""
import numpy as np
from onepair import J, kappa
Z = np.arange(-45, 50, .4)
def run(name, a, b, S):
    ok = (a > 0) & (b > 0); a, b = a[ok], b[ok]          # 正でない乱数は形ではないので除く
    prev = np.sign(J(1e-3, a, b, Z)); k = np.sign(kappa(a, b)); ch = np.zeros(len(a), int); up = np.zeros(len(a), int)
    first = prev.copy(); dec = np.ones(len(a), bool); small = np.inf; last = None
    for s in S:
        v = J(s, a, b, Z); small = min(small, np.min(np.abs(v)*(s+1)**4)); g = np.sign(v)
        ch += g != prev; up += (g > prev); prev = g
    big = a+b > 8/3
    print('%s: 形 %d, s %d 点 [%.3g, %.3g]' % (name, len(a), len(S), S[0], S[-1]))
    print('   符号変化の回数の分布', dict(zip(*map(lambda q: q.tolist(), np.unique(ch, return_counts=True)))), ' 負から正への変化', up.sum(), ' 桁をそろえた最小の |J|(s+1)^4 = %.1e' % small)
    print('   a+b<=8/3 で f\'<=0 が出た形:', int(np.sum(~big & ((ch > 0) | (first <= 0)))),
          ' a+b>8/3, kappa<=0 で変化あり:', int(np.sum(big & (k <= 0) & (ch > 0))),
          ' a+b>8/3, kappa>0 で変化なし:', int(np.sum(big & (k > 0) & (ch == 0))), '(根が s の範囲の外)')
    m = big & (k > 0) & (ch == 0)
    if m.any(): print('      その形の a+b-8/3 の最大 %.2e、または kappa の最小 %.2e' % (np.max((a+b-8/3)[m]), np.min(kappa(a[m], b[m]))))
S = np.unique(np.concatenate([np.geomspace(.01, 300, 260), 1-np.geomspace(1e-6, .3, 40), 1+np.geomspace(1e-6, .5, 40), [1.0]]))
g = np.geomspace(.01, 400, 90); A, B = np.meshgrid(g, g); m = A <= B
run('格子', A[m], B[m], S)
r = np.random.default_rng(3); n = 2000
run('乱数', *np.exp(r.uniform(np.log(.01), np.log(400), (2, n))), S)
a = r.uniform(.01, 8/3-.01, n); run('a+b=8/3 の近く', a, 8/3-a+r.choice([-1, 1], n)*10**r.uniform(-4, -1, n), S)
# kappa=0 の近く: a を選び、b を二分法で
a = np.exp(r.uniform(np.log(.02), np.log(400), n)); lo, hi = np.full(n, 1e-6), np.full(n, 1e7)
for _ in range(70):
    c = np.sqrt(lo*hi); p = kappa(a, c) > 0; lo = np.where(p, c, lo); hi = np.where(p, hi, c)
run('kappa=0 の近く', a, lo*(1+r.choice([-1, 1], n)*10**r.uniform(-5, -1, n)), S)
