"""第二段の補い: d=3 の s^-4 の係数 b_i と、遠い停留点の位置 s* ~ sqrt(-2 b_i/c_i) の確認。"""
import numpy as np
from scipy.optimize import brentq
from check_numeric import F_direct, Cc

def coef(l, i):
    P = l[i]**2; S, T = [l[m]**2 for m in range(3) if m != i]
    b = (-.75*P*P+1.5*P*(S+T)-(3*S*S+3*T*T+2*S*T)/4)/(35*P*P)-1/60
    return Cc(l, i)[1], b
def slope(l, i, s):
    h = 1e-3*s; e = np.eye(3)[i]
    return (F_direct(l, (s+h)*e)-F_direct(l, (s-h)*e))/(2*h)

if __name__ == '__main__':
    print('b_i: s^2 (s^2 (F-C_i) - c_i) と式')
    for l in (np.array([1.3, 1., .7]), np.array([2., 1.1, .6])):
        for i in range(3):
            C, c = Cc(l, i)
            print('  L=%s i=%d b=%+.6f :' % (l, i+1, coef(l, i)[1]),
                  ['%+.6f' % (s*s*(s*s*(F_direct(l, s*np.eye(3)[i])-C)-c)) for s in (5., 10., 20.)])
    print('c_1 が小さい正の形 L=(1, 1.2, sqrt(x)): 停留点 s* (差分の根) と sqrt(-2b/c)')
    for c0 in (3e-2, 1e-2, 3e-3, 1e-3):
        l = np.array([1., 1.2, np.sqrt(8/3+10*c0-1.44)]); c, b = coef(l, 0); g = np.sqrt(-2*b/c)
        s = brentq(lambda s: slope(l, 0, s), max(1.02, .6*g), 1.6*g)
        print('  c=%.4f b=%.5f  s*=%.4f  近似 %.4f  傾き(0.9s*,1.1s*) %+.1e %+.1e' % (c, b, s, g, slope(l, 0, .9*s), slope(l, 0, 1.1*s)))
