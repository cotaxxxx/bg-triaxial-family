import numpy as np, mpmath as mp
from onepair import *
mp.mp.dps = 25
print("f' : 定義 F の中心差分 / 一本の積分 / mpmath(D' - E'閉じた式)")
for a, b in ((.3, .6), (1.9, 1.2), (2.5, .4), (6., 3.), (40., .05)):
    for s in (.2, .7, .97, 1.0, 1.04, 1.8, 6.):
        h = 2e-4 if s not in (.97, 1.04, 1.0) else 2e-5
        d = (F_def(s+h, a, b)-F_def(s-h, a, b))/(2*h)
        print('a=%g b=%g s=%.2f  %+.8f  %+.12f  %+.12f' % (a, b, s, d, fp(s, a, b), fp_mp(s, a, b)))
    print('   kappa: %.12f / %s' % (kappa(a, b), mp.nstr(kappa_mp(a, b), 13)))
