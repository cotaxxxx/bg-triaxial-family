"""共通の道具(numpy/scipy/mpmath)。l_i = 1 にそろえる(F は L の定数倍で変わらない)。
f'(s) = (3/2) s J(s^2),  J(sig) = int_{max(1,sig)}^inf sqrt(v-sig) W(v) dv,
W(v) = [ v(v-1)/P(v) - (v-4/3) ] / (v^3 sqrt(v-1)),  P = sqrt((v-1+a)(v-1+b))。"""
import numpy as np, mpmath as mp
from numpy.polynomial.legendre import leggauss

Z = np.arange(-60, 60, .3)
def J(s, a, b, z=Z):
    """v = max(1,s^2) + e^z の台形則。a, b は配列でよい。桁落ちを避け、W の分子を有理化して使う。"""
    sig = s*s; m = max(1.0, sig); e = np.exp(z); v = m+e; x = (m-1)+e
    a = np.asarray(a, float)[..., None]; b = np.asarray(b, float)[..., None]
    P = np.sqrt((x+a)*(x+b)); S = a+b-2; T = (a-1)*(b-1); y = v-4/3
    Q = (2/3-S)*v**3+(-7/9-T+8*S/3)*v**2+(8*T/3-16*S/9)*v-16*T/9
    pos = y > 0
    num = np.where(pos, Q/np.where(pos, v*x+y*P, 1.0), v*x-y*P)
    root = np.sqrt((m-sig)+e)
    return np.sum(root*num/(P*v**3*np.sqrt(x))*e, axis=-1)*(z[1]-z[0])
def fp(s, a, b): return 1.5*s*J(s, a, b)
def kappa(a, b): return 1.5*J(0.0, a, b)

def fp_mp(s, a, b):
    """D' と E' を別々に(E' は閉じた式)。mpmath で高い桁。"""
    s, a, b = map(mp.mpf, (s, a, b)); sig = s*s; m = max(mp.mpf(1), sig)
    g = lambda z: (lambda e: mp.sqrt(m-sig+e)*mp.sqrt(m-1+e)/((m+e)**2*mp.sqrt((m-1+e+a)*(m-1+e+b)))*e)(mp.exp(z))
    D = mp.mpf(3)/2*s*mp.quad(g, [-150, -40, -20, -10, -5, 0, 5, 10, 20, 40, 150])
    E = mp.mpf(1)/2 if s == 1 else 1/(2*s)-(1-sig)/(4*sig)*mp.log(abs((1+s)/(1-s)))
    return D-E
def kappa_mp(a, b):
    a, b = mp.mpf(a), mp.mpf(b)
    return 3*mp.quad(lambda y: y*y/mp.sqrt((a+(1-a)*y*y)*(b+(1-b)*y*y)), mp.linspace(0, 1, 5))-mp.mpf(1)/3

def F_def(s, a, b, n=200, m=200):
    """定義そのまま: F(s e_1) = <k(-log|cos th|)>。分解も一本の積分も使わない。"""
    x, w = leggauss(n); x = (x+1)/2; w = w/2
    for _ in range(3): w = w*6*x*(1-x); x = 3*x*x-2*x**3
    cuts = [0, np.pi] if s <= 1 else [0, np.arccos(1/s), np.pi]
    ph = 2*np.pi*(np.arange(m)+.5)/m; tot = 0
    for A, B in zip(cuts[:-1], cuts[1:]):
        al = A+(B-A)*x; t = np.cos(al)[:, None]; r = np.sin(al)[:, None]
        k = 1-s*t; y, zc = r*np.cos(ph), r*np.sin(ph)
        c = np.abs(k)/(np.sqrt(t*t+y*y/a+zc*zc/b)*np.sqrt((t-s)**2+a*y*y+b*zc*zc))
        g = np.where(k == 0, 0, -k*np.log(np.where(k == 0, 1, c))).mean(1)
        tot += np.sum((B-A)*w*np.sin(al)/2*g)
    return tot
