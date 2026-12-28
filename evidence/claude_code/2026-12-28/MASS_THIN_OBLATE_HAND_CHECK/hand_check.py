"""Sanity checks for HAND_CHECK.md.  Floating point, except section C (exact rationals).

Not a proof.  The left-hand sides start from the definition in section 1 of the design
(weighted cone integral, finite differences in q), not from its later formulas.
Shapes are kept away from the T2 candidate interval on purpose.
"""
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np

mp.mp.dps = 30
bad = []


def show(name, ok, *v):
    print(("ok   " if ok else "FAIL ") + name, *v)
    if not ok:
        bad.append(name)


# ---------- A. definition -> (2),(3),(4),(5),(6)
GX, GW = np.polynomial.legendre.leggauss(400)
PH = 2 * np.pi * (np.arange(200) + 0.5) / 200
SX, SW = np.polynomial.legendre.leggauss(6)
SX, SW = (SX + 1) / 2, SW / 2


def E_eps(q, a, eps, lam):
    """density-weighted mean of arccos^2 g seen from q: integral over the ball in cone coordinates"""
    z = GX[:, None]
    s = np.sqrt(1 - z * z)
    xi = np.stack([s * np.cos(PH), s * np.sin(PH), z * np.ones_like(PH)], -1)
    L = np.array([1, 1, lam])
    k = 1 - xi @ q
    n1 = np.linalg.norm(L * (xi - q), axis=-1)
    n2 = np.linalg.norm(xi / L, axis=-1)
    f = np.arccos(np.clip(k / (n1 * n2), -1, 1)) ** 2
    W = sum(3 * w * t * t * (1 + eps * ((1 - t) * (a @ q) + t * (xi @ a))) for t, w in zip(SX, SW))
    return float(((k * W * f).mean(axis=1) * GW).sum() / 2)


def grad(axis, lam, eps):
    a = np.zeros(3)
    a[axis] = 1
    h = 2e-3
    e = lambda c: E_eps(c * h * a, a, eps, lam)
    return (8 * (e(1) - e(-1)) - (e(2) - e(-2))) / (12 * h)


Q = lambda w: mp.atan(w) / (w * (1 + w * w)) if w else mp.mpf(1)


def Cz4(lam):
    lam = mp.mpf(lam); d = 1 - lam**2; h = d / lam
    def g(x):
        t = x * mp.sqrt(1 - x * x); th = mp.atan(h * t); A = 1 - d * x * x
        G = 2 * th / (h * t) if t else 2
        return (mp.mpf(1) / 3 - x * x) * th**2 + d * t * t / A * G
    return mp.quad(g, [0, .1, .5, .9, 1])


def Cz5(lam):
    lam = mp.mpf(lam); d = 1 - lam**2; H = abs(d / lam)
    def g(x):
        t2 = x * x * (1 - x * x)
        return t2 * Q(H * mp.sqrt(t2)) * (4 * lam**2 - 1 + 5 * d * x * x)
    return 2 * d / (3 * lam**2) * mp.quad(g, [0, .1, .5, .9, 1])


T = lambda v: (1 - v * v) / 2
J = lambda j, H: mp.quad(lambda v: T(v) ** (2 + j) * Q(H * T(v)), [0, .5, .9, 1])
m = lambda H: J(1, H) / J(0, H)


def Cz6(lam):
    lam = mp.mpf(lam); d = 1 - lam**2; H = abs(d / lam)
    return 2 * d / (3 * lam**2) * J(0, H) * (4 * lam**2 - 1 + 5 * d * m(H))


for lam in (0.35, 0.8, 1.7, 3.0):
    c4, c5, c6 = Cz4(lam), Cz5(lam), Cz6(lam)
    eps = 0.6
    z = grad(2, lam, eps) / (0.75 * eps)
    x = grad(0, lam, eps) / (0.75 * eps)
    show(f"(2)(4) lam={lam}", abs(z - c4) < 1e-8, mp.nstr(c4, 12), z)
    show(f"(3) C_x=-C_z/2 lam={lam}", abs(x + c4 / 2) < 1e-8, x)
    show(f"(4)=(5)=(6) lam={lam}", abs(c4 - c5) < 1e-15 and abs(c4 - c6) < 1e-15)
show("C_z'(1)=-8/15", abs((Cz5(1.001) - Cz5(.999)) / .002 + mp.mpf(8) / 15) < 1e-4)

# ---------- B. (7), (8), (10)-(13)
for H in (0.5, 3, 20, 400):
    H = mp.mpf(H)
    b = lambda v: v / ((1 + v * v) * mp.atan(v)) - 1 - 2 * v * v / (1 + v * v)
    ev = lambda g: mp.quad(lambda v: T(v) ** 2 * Q(H * T(v)) * g(T(v)), [0, .5, .9, .99, 1]) / J(0, H)
    bb = lambda t: b(H * t) if t else mp.mpf(0)
    cov = ev(lambda t: t * bb(t)) - ev(lambda t: t) * ev(bb)
    dm = mp.diff(m, H, h=H * mp.mpf(10) ** -8)
    show(f"(7) H={mp.nstr(H,4)}", cov < 0 and abs(H * dm - cov) < 1e-9, mp.nstr(cov, 8))
S = lambda l: 4 * l * l - 1 + 5 * (1 - l * l) * m(1 / l - l)
for lam in (0.05, 0.2, 0.5, 0.9):
    lam = mp.mpf(lam)
    ds = mp.diff(S, lam, h=lam * mp.mpf(10) ** -8)
    show(f"(8) lam={mp.nstr(lam,3)}", ds > 3 * lam, mp.nstr(ds, 8))
e = lambda H: (mp.mpf(3) / 2 + mp.mpf(7) / 6 * mp.log(2 * H)) / H
for H in (4, 30, 1000):
    D, N = [2 * mp.mpf(H) ** 3 / mp.pi * J(j, H) for j in (0, 1)]
    show(f"(10)(11) H={H}", 0 <= 1 - N <= e(H) and -2 * e(H) <= D - mp.log(H) <= mp.mpf(7) / (3 * H) <= 2 * e(H))
for r in (mp.mpf(1) / 300, mp.mpf(1) / 2000):
    u = r * r; Lr = mp.log(1 / r); H = (1 - u) / r
    bd = (13 * e(H) + 13 * u + 7 * u * Lr) / (1 - u) ** 2
    Ro = 3 * Cz6(r) / (mp.pi * r) - 5 + Lr
    Rp = 3 * Cz6(1 / r) / (mp.pi * r) - 5 + 4 * Lr
    show(f"(13) r={mp.nstr(r,4)}", max(abs(Ro), abs(Rp)) <= bd < .5, mp.nstr(Ro, 5), mp.nstr(Rp, 5), mp.nstr(bd, 5))

# ---------- C. constants, exact rationals; the only transcendental input is log 2
lo2 = 2 * (Fr(1, 3) + Fr(1, 81))
hi2 = lo2 + 2 * Fr(1, 3**5 * 5) / (1 - Fr(1, 9))
show("0.69<log2<0.70", Fr(69, 100) < lo2 and hi2 < Fr(7, 10))
l2, h2 = Fr(69, 100), Fr(7, 10)
u = Fr(1, 65536)
show("H>=255", (1 - u) * 256 >= 255)
show("log510<13/2", 9 * h2 < Fr(13, 2))
e255 = (Fr(3, 2) + Fr(7, 6) * Fr(13, 2)) / 255
show("e(255)<1/27", e255 < Fr(1, 27))
show("11/2<log256<6", 8 * l2 > Fr(11, 2) and 8 * h2 < 6)
show("(13) bound<1/2", (13 * Fr(1, 27) + 13 * u + 7 * 6 * u) / (1 - u) ** 2 < Fr(1, 2))
show("(13) both ends negative", 5 + Fr(1, 2) < 8 * l2)
H64 = 64 - Fr(1, 64)
show("63<H(1/64)<64", 63 < H64 < 64)
show("e(63)<3/25", (Fr(3, 2) + Fr(7, 6) * 5) / 63 < Fr(3, 25) and 7 * h2 < 5)
show("D<17/4", 6 * h2 + Fr(7, 3 * 63) < Fr(17, 4))
show("S(1/64)>0", -Fr(17, 4) + 5 * (1 - Fr(1, 4096)) * (1 - Fr(3, 25)) > 0, float(-Fr(17, 4) + 5 * (1 - Fr(1, 4096)) * (1 - Fr(3, 25))))
# section 6: common remainder
im, re = Fr(3, 1024), 1 + Fr(1, 1024)
show("|Im(HT)|<1/2 for H<128", 128 * re * im < Fr(1, 2), float(128 * re * im))
show("|T|<2, M<128", (1 + re**2 + im**2) / 2 < 2 and 4 * 2 * 11 < 128)
show("8*128*4^-48=2^-86", 8 * 128 * Fr(1, 4**48) == Fr(1, 2**86))
show("0<H<128 at both candidate endpoints", all(0 < 1 / l - l < 128 for l in (Fr(7918096115, 10**12), Fr(7918096116, 10**12))))
im200 = (200 - Fr(1, 200)) * re * im
show("note: hypothesis fails for the test shape 1/200", im200 > Fr(1, 2), float(im200))
print("ALL OK" if not bad else "FAILED: " + "; ".join(bad))
raise SystemExit(bool(bad))
