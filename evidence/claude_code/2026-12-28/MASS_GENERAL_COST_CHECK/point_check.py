"""Point checks for CHECK.md (design 5c2e2c8).  Floating point; not a proof.

Left-hand sides start from the definition (derivative in q of k*phi(arccos g), or the solid-angle mean).
The oblate zero of the cost theta^2 is not located here: its interval belongs to a frozen, unapproved run.
"""
import mpmath as mp

mp.mp.dps = 25
bad = []


def show(ok, name, *v):
    print(("ok    " if ok else "FAIL  ") + name, *v)
    if not ok:
        bad.append(name)


# name: (phi, phi' as a function of v = tan theta, A_phi of the table)
def power(a):
    a = mp.mpf(a)
    # phi = int_0^v s^a/(1+s^2) ds
    return (lambda th: mp.quad(lambda s: s**a / (1 + s * s), [0, mp.tan(th)]),
            lambda v: v**a, lambda v: a + 2 / (1 + v * v))


COST = {
    "theta^2": (lambda t: t * t, lambda v: 2 * mp.atan(v), lambda v: (2 + v / mp.atan(v)) / (1 + v * v)),
    "1-cos": (lambda t: 1 - mp.cos(t), lambda v: v / mp.sqrt(1 + v * v), lambda v: 3 / (1 + v * v)),
    "sin^2": (lambda t: mp.sin(t) ** 2, lambda v: 2 * v / (1 + v * v), lambda v: (3 - v * v) / (1 + v * v)),
    "-log cos": (lambda t: -mp.log(mp.cos(t)), lambda v: v, lambda v: 1 + 2 / (1 + v * v)),
    "tan^0.2": power("0.2"),
    "tan^(1/3)": power(mp.mpf(1) / 3),
    "tan^2": power(2),
}


def F(phi, q1, q3, s, x, lam):
    """k phi(theta), xi = (s,0,x), q = (q1,0,q3); theta from the cross product, stable near zero"""
    a1, a3 = s - q1, lam * (x - q3)
    n1, n3 = s, x / lam
    k = 1 - q1 * s - q3 * x
    return k * phi(mp.atan(abs(a1 * n3 - a3 * n1) / (a1 * n1 + a3 * n3)))


def Jj(dphi, H, j):
    Q = lambda y: dphi(y) / (2 * y * (1 + y * y))
    # t = e^-s on (0,1/4], v = sqrt(1-2t) on the rest
    g = lambda s: mp.exp(-s * (3 + j)) * Q(H * mp.exp(-s)) / mp.sqrt(1 - 2 * mp.exp(-s))
    f = lambda v: ((1 - v * v) / 2) ** (2 + j) * Q(H * (1 - v * v) / 2)
    c = mp.log(4)
    top = c + max(0, mp.log(H)) + 28
    n = max(2, int(top / 5))
    return mp.quad(f, [0, mp.sqrt(mp.mpf(1) / 2)]) + mp.quad(g, mp.linspace(c, top, n + 1))


def m(dphi, H):
    return Jj(dphi, H, 1) / Jj(dphi, H, 0)


def Sv(dphi, lam):
    return 4 * lam**2 - 1 + 5 * (1 - lam**2) * m(dphi, 1 / lam - lam)


def Cz6(dphi, lam):
    d = 1 - lam**2
    H = abs(d) / lam
    return 2 * d / (3 * lam**2) * Jj(dphi, H, 0) * (4 * lam**2 - 1 + 5 * d * m(dphi, H))


print("(3)-(6): derivative of the definition against the final form")
mp.mp.dps = 20
for name in ("1-cos", "sin^2", "-log cos", "theta^2"):
    phi, dphi, _ = COST[name]
    for lam in (mp.mpf("0.3"), mp.mpf("0.7"), mp.mpf("2.2")):
        h = mp.mpf(10) ** -7
        E = mp.quad(lambda x: F(phi, 0, 0, mp.sqrt(1 - x * x), x, lam), [0, .3, 1])
        d3 = lambda x: x * (F(phi, 0, h, mp.sqrt(1 - x * x), x, lam) - F(phi, 0, -h, mp.sqrt(1 - x * x), x, lam)) / (2 * h)
        d1 = lambda x: mp.sqrt(1 - x * x) / 2 * (F(phi, h, 0, mp.sqrt(1 - x * x), x, lam) - F(phi, -h, 0, mp.sqrt(1 - x * x), x, lam)) / (2 * h)
        cz = E / 3 + mp.quad(d3, [0, .3, 1])
        cx = E / 3 + mp.quad(d1, [0, .3, 1])
        c6 = Cz6(dphi, lam)
        show(abs(cz - c6) < 1e-8 and abs(cx + c6 / 2) < 1e-8, f"{name} lam={mp.nstr(lam,2)}", mp.nstr(c6, 10))
# singular cost: the bracket of (4) with phi in closed quadrature, eta = 0.2
phi, dphi, _ = COST["tan^0.2"]
for lam in (mp.mpf("0.3"), mp.mpf("2.2")):
    d = 1 - lam**2; H = abs(d) / lam
    def g4(x):
        t = x * mp.sqrt(1 - x * x)
        return (mp.mpf(1) / 3 - x * x) * phi(mp.atan(H * t)) + d * t * t / (1 - d * x * x) * dphi(H * t) / (H * t)
    mp.mp.dps = 15
    c4, c6 = mp.quad(g4, [0, .1, .5, .9, 1]), Cz6(dphi, lam)
    show(abs(c4 - c6) < 1e-9, f"tan^0.2 lam={mp.nstr(lam,2)}, (4)=(6)", mp.nstr(c6, 10))

print("second derivative under the integral, tan^0.2, lam=1/2, axis direction")
lam = mp.mpf(1) / 2
a = mp.mpf("0.2")
# closed derivative of k phi(theta) along q3; theta = atan(V/b), k = b |L^-1 xi|
def dF(q, x):
    s = mp.sqrt(1 - x * x)
    nn = mp.sqrt(s * s + x * x / lam**2)
    W = s * x / lam - lam * (x - q) * s
    V, b = abs(W) / nn, (s * s + x * (x - q)) / nn
    v = V / b
    if V == 0:
        return mp.mpf(0)
    dV = mp.sign(W) * lam * s / nn
    db = -x / nn
    return -x * phi(mp.atan(v)) + (1 - q * x) * v**a * (dV * b - V * db) / (b * b + V * V)
def slope(h):
    # V vanishes at x0 with x/lam = lam (x-q): split there
    x0 = -lam**2 * h / (1 - lam**2)
    pts = sorted([-1, -.5, 10 * x0, 2 * x0, x0, 0, -x0, -10 * x0, .5, 1])
    return mp.quad(lambda x: dF(h, x), pts) / 2 / h
def d2(x):
    h = x * mp.mpf(10) ** -5
    return (dF(h, x) - dF(-h, x)) / (2 * h)
# x = y^5 removes the integrable singularity x^(eta-1) = x^-0.8 at the end
lim = mp.quad(lambda y: d2(y**5) * 5 * y**4, [0, .1, .5, .9, 1])
e = [abs(slope(mp.mpf(10) ** -k) - lim) for k in (1, 2, 3, 4)]
show(all(x > y for x, y in zip(e, e[1:])) and e[-1] < 1e-3 * abs(lim),
     "difference quotient of the gradient at |q| = 1e-1..1e-4 tends to the integral of the second derivative",
     mp.nstr(lim, 8), [mp.nstr(y, 3) for y in e])

print("(7), (8), table of section 6")
mp.mp.dps = 20
for name, (phi, dphi, A) in COST.items():
    P = lambda v: v * v / (2 * (1 + v * v)) * dphi(v)
    vs = [mp.mpf(10) ** k for k in (-3, -1, 0, 1, 3)]
    aa = [v * mp.diff(P, v, h=v * mp.mpf(10) ** -7) / P(v) for v in vs]
    ok = all(abs(x - A(v)) < 1e-6 for x, v in zip(aa, vs)) and all(x >= y for x, y in zip(aa, aa[1:]))
    H = mp.mpf(5)
    dm = mp.diff(lambda y: m(dphi, y), H, h=mp.mpf(10) ** -6)
    lam = mp.mpf("0.35")
    ds = mp.diff(lambda y: Sv(dphi, y), lam, h=mp.mpf(10) ** -7)
    show(ok and dm < 0 and ds > 3 * lam, name, "A at v=1e3:", mp.nstr(aa[-1], 5), " m'(5)=", mp.nstr(dm, 4), " S'(.35)=", mp.nstr(ds, 4))

print("(9): m at large H;  sign of S")
for name, want in (("-log cos", mp.mpf(1) / 3), ("tan^0.2", mp.mpf(1) / 7), ("tan^(1/3)", mp.mpf(1) / 5), ("tan^2", mp.mpf(2) / 5)):
    v = [m(COST[name][1], mp.mpf(10) ** k) for k in (2, 5, 9)]
    show(abs(v[2] - want) < abs(v[1] - want) < abs(v[0] - want) and v[2] >= want - mp.mpf(10) ** -12, name, [mp.nstr(y, 8) for y in v], "->", mp.nstr(want, 8))
for name in ("1-cos", "sin^2"):
    v = [m(COST[name][1], mp.mpf(10) ** k) for k in (2, 4, 8)]
    show(v[0] > v[1] > v[2] > 0, name, [mp.nstr(y, 6) for y in v], "-> 0")
for name, sol in (("1-cos", True), ("sin^2", True), ("tan^0.2", True), ("tan^(1/3)", False), ("-log cos", False), ("tan^2", False)):
    s = [Sv(COST[name][1], mp.mpf(10) ** -k) for k in (9, 6, 4, 3, 2, 1)] + [Sv(COST[name][1], mp.mpf(1) / 2)]
    ch = sum(x < 0 < y for x, y in zip(s, s[1:]))
    show(ch == (1 if sol else 0) and all(x < y for x, y in zip(s, s[1:])) and (sol or s[0] > 0), name,
         "one sign change" if sol else "S>0", "S(1e-9)=", mp.nstr(s[0], 5))

print("4.2: identities, and a cost without (M)")
wob = lambda v: v ** mp.mpf("0.2") * (1 + mp.mpf("0.8") * mp.sin(3 * mp.log(1 + v)))
A = lambda v: (lambda P: v * mp.diff(P, v, h=v * mp.mpf(10) ** -7) / P(v))(lambda y: y * y / (2 * (1 + y * y)) * wob(y))
aa = [A(mp.mpf(10) ** (mp.mpf(k) / 4)) for k in range(0, 17)]
show(any(x < y for x, y in zip(aa, aa[1:])) and max(aa[8:]) > mp.mpf(1) / 3, "test cost violates (M)")
U = lambda H: H**3 * (Jj(wob, H, 0) - 2 * Jj(wob, H, 1))
for lam in (mp.mpf("0.4"), mp.mpf("0.02")):
    H = 1 / lam - lam
    HU = H * mp.diff(U, H, h=H * mp.mpf(10) ** -6)
    N, D = H**3 * Jj(wob, H, 1), H**3 * Jj(wob, H, 0)
    show(abs(HU / N - 1) < 1e-6 and abs(D * Sv(wob, lam) - ((4 * lam**2 - 1) * U(H) + 3 * (1 + lam**2) * HU)) < 1e-6 * D, f"HU'=N and D S formula, lam={mp.nstr(lam,2)}")
s = [Sv(wob, mp.mpf(10) ** -k) for k in (6, 5, 4, 3, 2, 1)]
show(min(s) < 0 < Sv(wob, mp.mpf(1) / 2), "a solution exists for it", [mp.nstr(y, 4) for y in s])

print("section 5, one concrete case: lam0=1/4, bump on H0 t in (H0/20, H0/8), M=400")
l0 = mp.mpf(1) / 4; H0 = 1 / l0 - l0
t1, t2 = mp.mpf(1) / 20, mp.mpf(1) / 8
show(t2 < (1 - 4 * l0**2) / (5 * (1 - l0**2)), "t2 below the bound", mp.nstr((1 - 4 * l0**2) / (5 * (1 - l0**2)), 5))
lo, hi = H0 * t1, H0 * t2
chi = lambda v: mp.exp(-1 / ((v - lo) * (hi - v) * 4 / (hi - lo) ** 2)) if lo < v < hi else mp.mpf(0)
def SM(lam, M=400):
    # split at the support of the bump
    d = 1 - lam**2; H = d / lam
    base = lambda j: Jj(COST["-log cos"][1], H, j)
    a_, b_ = lo / H, min(hi / H, mp.mpf(1) / 2)
    add = lambda j: mp.quad(lambda t: t ** (2 + j) * M * chi(H * t) / (2 * H * t * (1 + (H * t) ** 2)) / mp.sqrt(1 - 2 * t), [a_, (a_ + b_) / 2, b_])
    J0, J1 = base(0) + add(0), base(1) + add(1)
    return 4 * lam**2 - 1 + 5 * d * J1 / J0
v = [SM(mp.mpf(10) ** -5), SM(mp.mpf(10) ** -3), SM(l0), SM(mp.mpf(1) / 2)]
show(v[0] > 0 and v[1] > 0 and v[2] < 0 < v[3], "S at 1e-5, 1e-3, 1/4, 1/2", [mp.nstr(y, 5) for y in v], "(limit 2/3)")

print("sphere, tan^0.2: E(r e)/r^1.2")
want = mp.quad(lambda x: (1 - x * x) ** ((a + 1) / 2), [0, 1]) / (a + 1)
v = []
mp.mp.dps = 15
for r in (mp.mpf("1e-1"), mp.mpf("1e-3")):
    eps = mp.mpf("0.7")                    # density direction along e
    f = lambda x: (1 - r * x) * (1 + eps / 4 * (r + 3 * x)) * phi02(mp.atan(r * mp.sqrt(1 - x * x) / (1 - r * x)))
    phi02 = COST["tan^0.2"][0]
    v.append(mp.quad(f, [-1, 0, 1]) / 2 / r ** (a + 1))
show(abs(v[1] - want) < 1e-3 and abs(v[1] - want) < abs(v[0] - want), "limit", [mp.nstr(y, 8) for y in v], "->", mp.nstr(want, 8))
print("ALL OK" if not bad else "FAILED: " + "; ".join(bad))
raise SystemExit(bool(bad))
