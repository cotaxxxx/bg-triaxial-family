import mpmath as mp, numpy as np
from onepair import *
mp.mp.dps = 25
def bis(f, lo, hi):
    lo, hi = mp.mpf(lo), mp.mpf(hi); s = f(lo) > 0; assert (f(hi) > 0) != s
    while hi-lo > 1e-12:
        m = (lo+hi)/2
        if (f(m) > 0) == s: lo = m
        else: hi = m
    return mp.nstr((lo+hi)/2, 11)
print('問5 a=b=R^2'); ob = lambda R: (R*R, R*R)
print('  s*=0', bis(lambda R: kappa_mp(*ob(R)), 1.2, 5), ' 閉じた式', bis(lambda R: 3/(R*R-1)*(R/mp.sqrt(R*R-1)*mp.atanh(mp.sqrt(R*R-1)/R)-1)-mp.mpf(1)/3, 1.2, 5))
print('  s*=1', bis(lambda R: fp_mp(1, *ob(R)), 1.1, 5), ' 閉じた式', bis(lambda R: 3*(R*R*mp.log(R*R)-R*R+1)/(R*R-1)**2-1, 1.1, 5))
print('  s*=2', bis(lambda R: fp_mp(2, *ob(R)), 1.1, 5), ' s*=inf', mp.nstr(mp.sqrt(mp.mpf(4)/3), 11))
print('問6 a=1, b=R^2'); pr = lambda R: (1, R*R)
print('  s*=0', bis(lambda R: kappa_mp(*pr(R)), 1.2, 50), ' s*=1', bis(lambda R: fp_mp(1, *pr(R)), 1.1, 50), ' s*=2', bis(lambda R: fp_mp(2, *pr(R)), 1.1, 50), ' s*=inf', mp.nstr(mp.sqrt(mp.mpf(5)/3), 11))
star = lambda a, b: bis(lambda s: fp_mp(s, a, b), 1e-3, 60)
print('問7 s*(a,b)')
for p in ((2, 2), (1.9, 1.9), (1.5, 2.5), (1.9, 3), (4, 4), (3, 5), (3.9, 6)): print('  ', p, star(*p), ' kappa', mp.nstr(kappa_mp(*p), 6))
