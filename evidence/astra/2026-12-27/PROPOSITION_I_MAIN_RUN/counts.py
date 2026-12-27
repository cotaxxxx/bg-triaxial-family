#!/usr/bin/env python3
"""Proposition I: hand upper bounds and interpolation point counts (see BOUNDS_AND_COUNTS.md).

Standard library only.  Never evaluates W3, E or C.  Usage:  python3 -I counts.py [--eps 128|32|16] [--no-cost] [--ledger FILE]
Every formula is written once and runs on two number types:
  float : only to propose non-K6 strip parameters and trial n (and for the cost estimate);
  I     : intervals with finite-decimal (hence rational) endpoints, outward rounding.  Only I decides n.
Decision:  32 * M^+ * Lambda^+ <= eps * [rho^(n-1) (rho-1)]^-      (4 M Lambda rho^(1-n)/(rho-1) <= eps/8)
"""
import math, sys, hashlib
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Fr
from multiprocessing import Pool
DN, UP = Context(prec=32, rounding=ROUND_FLOOR), Context(prec=32, rounding=ROUND_CEILING)

class I:
    __slots__ = ('a', 'b')
    def __init__(s, a, b=None):
        if isinstance(a, Fr): a, b = DN.divide(D(a.numerator), D(a.denominator)), UP.divide(D(a.numerator), D(a.denominator))
        s.a = D(a); s.b = s.a if b is None else D(b)
        if not s.a <= s.b: raise ArithmeticError('bad interval')
    def __add__(s, o): o = iv(o); return I(DN.add(s.a, o.a), UP.add(s.b, o.b))
    def __sub__(s, o): o = iv(o); return I(DN.subtract(s.a, o.b), UP.subtract(s.b, o.a))
    def __rsub__(s, o): return iv(o) - s
    def __mul__(s, o):
        o = iv(o)
        if s.a >= 0 and o.a >= 0: return I(DN.multiply(s.a, o.a), UP.multiply(s.b, o.b))
        p = [(x, y) for x in (s.a, s.b) for y in (o.a, o.b)]
        return I(min(DN.multiply(*q) for q in p), max(UP.multiply(*q) for q in p))
    def __truediv__(s, o):
        o = iv(o)
        if not o.a > 0: raise ZeroDivisionError('denominator not proved positive')
        p = [(x, y) for x in (s.a, s.b) for y in (o.a, o.b)]
        return I(min(DN.divide(*q) for q in p), max(UP.divide(*q) for q in p))
    def __rtruediv__(s, o): return iv(o) / s
    __radd__ = __add__; __rmul__ = __mul__
def iv(x): return x if isinstance(x, I) else I(Fr(x) if isinstance(x, (int, Fr)) else bad(x))
def bad(x): raise TypeError('float in a certified expression: %r' % (x,))
def wid(f, x): return I(DN.next_minus(f(DN, x.a)), UP.next_plus(f(UP, x.b)))   # sqrt, ln, exp are correctly rounded
def sq(x):
    if not isinstance(x, I): return math.sqrt(x)
    if not x.a >= 0: raise ArithmeticError('sqrt')
    r = wid(lambda c, v: c.sqrt(v), x); return I(max(r.a, D(0)), r.b)
def ln(x): return wid(lambda c, v: c.ln(v), x) if isinstance(x, I) else math.log(x)
def ex(x): return wid(lambda c, v: c.exp(v), x) if isinstance(x, I) else math.exp(x)
def mx(x, y): return I(max(x.a, y.a), max(x.b, y.b)) if isinstance(x, I) else max(x, y)
def mn(x, y): return I(min(x.a, y.a), min(x.b, y.b)) if isinstance(x, I) else min(x, y)
def atan(q, ty):                                      # rational 0<q<=1; alternating series after two halvings
    if ty is float: return math.atan(q)
    x = iv(q)
    for _ in range(3): x = x / (1 + sq(1 + x * x))
    s, p, x2 = I(0), x, x * x
    for k in range(60):
        t = p / (2 * k + 1); s = s + t if k % 2 == 0 else s - t; p = p * x2
        if t.b < D('1e-34'): break
    return (s + I(t.b.copy_negate(), t.b)) * 8
PI = I(D('3.1415926535897932384626433832795'), D('3.1415926535897932384626433832796'))
def pi(ty): return math.pi if ty is float else PI
def N(q, ty): return float(q) if ty is float else iv(q)
def cospi(q):                                         # cos(pi q), rational 0<=q<=1, interval
    if q > Fr(1, 2): return 0 - cospi(1 - q)
    x2 = (PI * q) * (PI * q); s = t = I(1)
    for k in range(1, 40):
        t = t * x2 / ((2 * k - 1) * (2 * k)); s = s - t if k % 2 else s + t
        if t.b < D('1e-34'): break
    return s + I(t.b.copy_negate(), t.b)
def sinpi(q): return cospi(abs(Fr(1, 2) - q)) if 0 <= q <= 1 else None

# ---------------------------------------------------------------- bounds (section 2 of the document)
def core(UZ, UN, g, C, B, K, ty, Xi=1):
    """e0 >= |E3|,  e1 >= |d E3/d alpha|; needs Re g >= 0 on the whole region."""
    p = pi(ty); r = sq(UZ); F1 = p * p / 4 + 2 * p * g
    e0 = Xi * F1 + K * B * r * p * g
    g1 = mn(C * sq(UZ * UN) * (2 + UZ + UN), g * (1 + C * UZ + C * UN))
    e1 = 2 * F1 + (2 * p + 2 * g) * g1 + K * B * (((2 + C * UZ) * r + C * r * (1 + UZ)) * p * g + r * (p + 2 * g) * g1)
    return e0, e1
def bern(c): return c + sq(1 + c * c)                 # rho of the ellipse with minor/focal ratio c
def agm(x, y):
    for _ in range(9): x, y = (x + y) / 2, sq(x * y)
    return I(min(x.a, y.a), max(x.b, y.b)) if isinstance(x, I) else x
def k6(H, Y, ty):                                     # ln rho = pi K'/(4K) = (pi/4) AGM(1,k')/AGM(1,k)
    x = pi(ty) * H / (4 * Y); e = ex(x); f = 1 / e; k0 = (e - f) / (e + f); k = k0 * k0
    kp = 2 / (e + f) * sq(1 + k); one = N(1, ty)
    return pi(ty) / 4 * agm(one, kp) / agm(one, k), k0, kp
def W1(ty): return N(Fr(1313036, 10**6), ty)          # >= 1/tanh 1

def b_shape(q, H, c, other, chart2, ty):              # q = tan(theta/2);  c = midpoint of log
    u = N(q * q, ty); cs = (1 - u) / (1 + u); U = 1 / cs; th = 2 * atan(q, ty); bb = th / H
    ext = H * sq(1 + bb * bb); z0, z1 = ex(c - ext), ex(c + ext); one = N(1, ty)
    C = mx(one, 1 / z0); e0, e1 = core(U, U, U, C, sq(U) / mn(one, z0), z1 * N(other, ty), ty)
    return mx(W1(ty) * e1, e0 / N(chart2, ty)), bern(bb), None
def tanY(Y, ty):
    if ty is float: return math.tan(Y)
    x = I(Y); x2 = x*x; c = I(1); sn = x; p = I(1); q = x
    for j in range(1, 40):
        p = p*x2/((2*j-1)*(2*j)); q=q*x2/((2*j)*(2*j+1))
        c = c-p if j%2 else c+p; sn = sn-q if j%2 else sn+q
    return (sn+I(q.b.copy_negate(),q.b))/(c+I(p.b.copy_negate(),p.b))
def tanhY(Y, ty):
    d=ex(2*N(Y,ty))
    return (d-1)/(d+1)
def b_alpha(Y, H, K, ty):
    T = tanY(Y,ty); t2=T*T; U=(1+t2)/(1-t2); s2=1+t2
    e0,_=core(U,U,U,1,sq(U),K,ty,sq(s2)); L=k6(H,N(Y,ty),ty)
    return s2*e0/T,ex(L[0]),L
def b_kappa(Y, H, sf, K, ty):
    t=tanY(Y,ty); b=sf*t; b2=b*b; U=(1+b2)/(1-b2); one=N(1,ty)
    e1=core(U,one,sq(U),1,sq((1+t*t)/(1-b2)),K,ty)[1]; L=k6(H,N(Y,ty),ty)
    return W1(ty)*e1,ex(L[0]),L
def b_z(b, s, K, chart, q3, ty):                      # tanh(Im beta) = b/s,  2 atan b <= pi/2
    b2 = N(b * b, ty); U = (1 + b2) / (1 - b2); g = 1 / (1 - b2); t = N(b, ty) / s
    C = sq((1 + t * t) / (1 - t * t)); e0, e1 = core(U, U, g, C, sq(g), K, ty)
    return (W1(ty) * e1 if chart == 1 else e0 / N(q3, ty)), (1 + t) / (1 - t), None
def b_eta(Y, H, vk, K, cosl, ty):
    t=tanY(Y,ty); b=vk*t; b2=b*b; U=(1+b2)/(1-b2); s2=1+t*t
    if not in_range(2*b*t,1-b2): raise ValueError('eta range')
    B=(1+b*t/2)/sq(1-b2)
    e0,_=core(U,U,U,1,B,K,ty,sq(s2+t*t)); L=k6(H,N(Y,ty),ty)
    return s2*e0/(t*N(cosl,ty)),ex(L[0]),L
def b_lam(Y, H, K, rmin, ty):
    t=tanhY(Y,ty); b=K*t; b2=b*b; U=(1+b2)/(1-b2)
    Xi=sq((1+t*t)/(1-t*t)); e0,_=core(U,U,U,1,1/sq(1-b2),K,ty,Xi); L=k6(H,N(Y,ty),ty)
    return e0*sq(1-t*t)/(t*N(rmin,ty)),ex(L[0]),L

def in_range(x, y): return x.b <= y.a if isinstance(x, I) else x <= y * (1 - 1e-9)     # 2 b tan y <= 1 - b^2
def solve(f, grid, Lam, eps, even, log, tag):
    """float proposal on the grid, interval decision (raising n if needed)."""
    best = None
    for q in grid:
        try: M, rho = f(q, float)[:2]
        except (ValueError, ZeroDivisionError, OverflowError): continue
        n = 1 + (math.log(32 * M * float(Lam.b) / eps) - math.log(rho - 1)) / math.log(rho)
        if best is None or n < best[0]: best = (n, q)
    n, q = max(2, math.ceil(best[0])), best[1]; M, rho, L = f(q, I)
    lhs = I(32) * M * Lam / I(Fr(eps)); lr = ln(I(rho.a)).a
    while True:
        if even and n % 2: n += 1
        if lhs.b <= DN.multiply(DN.next_minus(DN.exp(DN.multiply(D(n - 1), lr))), DN.subtract(rho.a, D(1))): break
        n += 1
    log.append('%s q=%s M=%s rho=%s Lam=%s n=%d' % (tag, q, M.b, rho.a, Lam.b, n))
    return n, q, M, rho, L
def leb(n): return 1 + 2 / PI * ln(I(n))
def nodes_log(n, c, H): return [ex(c + H * cospi(Fr(2 * i + 1, 2 * n))) for i in range(n)]
def k6_nodes(n, H, T_Y, L):
    """positive nodes alpha(Z_j), Z_j=cos((2j+1)pi/2n), from the Fourier series of sn (nome rho^-4)."""
    lr, k0, kp = L; q = ex(0 - 4 * lr); sqq = ex(0 - 2 * lr); Khat = PI / (2 * agm(I(1), kp)); out = []
    for j in range(n // 2):
        s, p = I(0), sqq
        z = Fr(1, 2) - Fr(2 * j + 1, 2 * n)           # arcsin Z_j = pi z
        q2 = q
        for m in range(400):
            a = (2 * m + 1) * z % 2; sg = 1
            if a > 1: a, sg = a - 1, -1
            c = p / (1 - q2); s = s + c * sinpi(a) if sg > 0 else s - c * sinpi(a); p = p * q; q2 = q2 * q * q
            if c.b < D('1e-28'): break
        tail = (c / (1 - q)).b; v = 2 * PI / (k0 * Khat) * (s + I(tail.copy_negate(), tail))
        out.append(4 * T_Y / PI * ln((1 + v) / (1 - v)) / 2)
    return out

# ---------------------------------------------------------------- grids (parameters are rational; fixed here)
GT = [Fr(i, 20) for i in range(3, 20)]; GA = [Fr(i, 100) for i in range(4, 58)]
GB = [Fr(i, 20) for i in range(4, 20)]; GE = [Fr(i, 200) for i in range(4, 100)]
GROUPS = [dict(name='1<=t<=9/4', t=(Fr(1), Fr(9, 4)), a1=3, tanh=Fr(4, 5), T=Fr(3, 4), cosl=Fr(4, 5), M2=131000, M2t=25000),
          dict(name='9/4<=t<=6', t=(Fr(9, 4), Fr(6)), a1=7, tanh=Fr(24, 25), T=Fr(7, 24), cosl=Fr(24, 25), M2=292000, M2t=230000)]
S0, S1 = Fr(1), Fr(16, 5); FACES = 17
YFIX = [(Fr(518,1000),Fr(168,1000),Fr(125,1000),Fr(173,1000)),
        (Fr(518,1000),Fr(168,1000),Fr(468,10000),Fr(1439,10000))]
def require(ok,msg):
    if not ok: raise ArithmeticError(msg)
def global_check():
    out=[]
    for gi,g in enumerate(GROUPS):
        ya,yk,yl,ye=YFIX[gi]; ta,tk,tl,te=tanY(ya,I),tanY(yk,I),tanhY(yl,I),tanY(ye,I)
        t0,t1=g['t']; Kmax=S1*t1
        # sf^2=s^2+s*exp(alpha)/t+(exp(alpha)/t)^2 is monotone in s and exp(alpha)/t.
        v=Fr(g['a1'])/t0; sf=sq(I(S1*S1+S1*v+v*v)); bk=sf*tk
        bl=I(Kmax)*tl; T2=g['T']**2
        vk=sq(I((1+Kmax*Kmax*T2)/(1+T2))); be=vk*te
        require(ta.b<=I(Fr(57,100)).a and (3*ta*ta).b<1,'alpha')
        require(tk.b<=I(Fr(17,100)).a and bk.b<=I([Fr(913,1000),Fr(930,1000)][gi]).a,'kappa')
        require(bl.b<=I(Fr(9,10)).a and tl.b<=I([Fr(1,8),Fr(3,64)][gi]).a,'lambda')
        require(te.b<=I([Fr(7,40),Fr(29,200)][gi]).a and in_range(2*be*te,1-be*be),'eta')
        out.append(dict(group=gi,alpha_T=str(ta.b),kappa_b=str(bk.b),lambda_b=str(bl.b),
                         eta_b=str(be.b),eta_left=str((2*be*te).b),eta_right=str((1-be*be).a)))
    return out
def width(eps, M2): return Fr(math.isqrt(int(eps / M2 * 10**14)), 10**7)     # sqrt(eps/M2) rounded down, 7 decimals
def f2(x): return (float(x.a) + float(x.b)) / 2
def two(fn, *a):                                      # same formula, float or interval arguments
    return lambda q, ty: fn(q, *[(f2(v) if ty is float else v) if isinstance(v, I) else v for v in a], ty)

def shape_nodes(g, eps, log):
    t0, t1 = g['t']; q3 = g['tanh'] * g['cosl']
    Ht = ln(I(t1) / I(t0)) / 2; ct = ln(I(t1) * I(t0)) / 2; Hs = ln(I(S1)) / 2
    nt = solve(two(b_shape, Ht, ct, S1, q3), GT, I(1), eps, 0, log, 'log t')
    ns = solve(two(b_shape, Hs, Hs, t1, q3), GT, leb(nt[0]), eps, 0, log, 'log s')
    return nt, ns, nodes_log(ns[0], Hs, Hs), nodes_log(nt[0], ct, Ht)

def point_job(a):
    gi, eps, s, t, L0, cost = a; g = GROUPS[gi]; log = []; K = s * t; tot = dict(A=0, G=0, L=0, T=0, TL=0); mxn = {}; Lp = D(0)
    def note(k, r): mxn[k] = max(mxn.get(k, (0,)), (r[0], str(r[1]), int(r[2].b) + 1, round(float(r[3].a) - 5e-4, 3)))
    w, wt = width(eps, g['M2']), width(eps, g['M2t']); a1 = ln(I(g['a1'])); eb = ln(I(7)) / 2; work = []; rows = []
    top = lambda d: ln((2 - I(d)) / I(d)) / 2         # atanh(1-d)
    ya,yk,yl,ye=YFIX[gi]
    ra = solve(two(b_alpha, a1, K), [ya], L0, eps, 1, log, 'alpha'); note('alpha', ra); La = L0 * leb(ra[0])
    al = k6_nodes(ra[0], a1, I(ya), ra[4]); He = (top(16 * w) - eb) / 2
    zL = solve(two(b_z, s, K, 1, None), GB, La, eps, 0, log, 'z layer'); note('z layer', zL)
    for x in al:
        om = ex(x) / K; sf = s * sq(1 + om + om * om)
        rA = solve(two(b_kappa, eb, sf, K), [yk], La, eps, 1, log, 'kappa<=3/4'); rG = solve(two(b_kappa, He, sf, K), [yk], La, eps, 0, log, 'kappa>=3/4')
        zA = solve(two(b_z, s, K, 1, None), GB, La * leb(rA[0]), eps, 0, log, 'z A'); zG = solve(two(b_z, s, K, 1, None), GB, La * leb(rG[0]), eps, 0, log, 'z G')
        for k, r in (('kappa<=3/4', rA), ('kappa>=3/4', rG), ('z', zA), ('z', zG)): note(k, r)
        tot['A'] += rA[0] // 2 * zA[0]; tot['G'] += rG[0] * zG[0]; tot['L'] += FACES * zL[0]
        Lp = max(Lp, (La * leb(rG[0]) * leb(zG[0])).b, (La * leb(rA[0]) * leb(zA[0])).b, (La*leb(zL[0])).b)
        work.append((f2(x), rA, zA[0], rG, zG[0], zL[0])); rows.append([rA[0],zA[0],rG[0],zG[0],zL[0]])
    lam = atan(g['T'], I); rl = solve(two(b_lam, lam, K, g['tanh']), [yl], L0, eps, 1, log, 'lambda'); note('lambda', rl); Ll = L0 * leb(rl[0])
    T2 = g['T'] ** 2; vk = sq((1 + K * K * T2) / (1 + T2)); Hh = (top(16 * wt) - a1) / 2
    re = solve(two(b_eta, Hh, vk, K, g['cosl']), [ye], Ll, eps, 0, log, 'eta'); note('eta', re)
    zT = solve(two(b_z, s, K, 2, g['tanh'] * g['cosl']), GB, Ll * leb(re[0]), eps, 0, log, 'z tip'); note('z', zT)
    zU = solve(two(b_z, s, K, 2, g['tanh'] * g['cosl']), GB, Ll, eps, 0, log, 'z tip layer')
    tot['T'] += re[0] * (rl[0] // 2) * zT[0]; tot['TL'] += FACES * (rl[0] // 2) * zU[0]; Lp = max(Lp, (Ll * leb(re[0]) * leb(zT[0])).b, (Ll*leb(zU[0])).b)
    require(Lp <= 400, 'Lebesgue product')
    c = cost_sum(f2(K), eps, w, wt, g, work, rl, re, zT[0], zU[0]) if cost else {}
    return gi, tot, mxn, c, float(Lp), hashlib.sha256('\n'.join(log).encode()).hexdigest(), log, float(al[-1].a), dict(alpha=ra[0],rows=rows,lam=rl[0],eta=re[0],zT=zT[0],zU=zU[0])

# ---------------------------------------------------------------- cost estimate (floats, proves nothing)
AS = math.atan(8 / 15) - 1e-12
_pc = {}
def panels(K, dl):
    """partition of lemma K3 with rulings H<=0.53c, atan(8/15), corrected outer h^2: list of (H, sup weight, M=max(|b|,|y|))"""
    r = 1 - dl; cap = math.atanh(.6 / K) if K > 1 else .69; e = 1 - r * r
    def fit(d1, O, H): return .75 * H * d1 + .78125 * O * H * H <= cap
    def outer(u, H):
        lo = max(0, u - 1.25 * H); c = math.cos(lo); hl = 1 + r * r - 2 * r * (c * math.cosh(.75 * H) if c > 0 else c); hh = 1 + r * r + 2 * r * math.cosh(.75 * H)
        sr = 1. if lo <= math.pi / 2 <= u + 1.25 * H else max(math.sin(lo), math.sin(min(u + 1.25 * H, math.pi))); S = sr * math.cosh(.75 * H) + math.sinh(.75 * H)
        if .75 * H > .5 or hl <= 0 or 2 * r * sr * math.sinh(.75 * H) > 240 / 161 * hl or max(math.sqrt(q) / 2 + e / 2 / math.sqrt(q) for q in (hl, hh)) > 1.2: return None
        h2 = 1 + r * r - 2 * r * math.cos(u)
        return S / 2 if fit((1 - r * math.cos(u)) / h2, r * e * S / hl ** 2, H) and fit(1, 0, H) else None
    def inner(u, H):
        if .75 * H > AS: return None
        hb = dl * math.cosh(u + 1.25 * H); hl = dl * math.cosh(max(0, u - 1.25 * H)) * math.cos(.75 * H); q = 1 - hb * hb / r / 4
        if q <= 0: return None
        J = (r * q) ** -.5; P = max(x / 2 + e / 2 / x for x in (hb, hl)); h = dl * math.cosh(u); sg = dl * math.sinh(u) / math.sqrt(r); j = (r * (1 - sg * sg / 4)) ** -.5; W = J + J ** 3 * hb * hb / 4
        return hb * hb / r / 2 if P <= 1.2 and fit((h / 2 + e / 2 / h) * j, P * W, H) and fit(h * j, hb * W, H) else None
    def one(u, H):
        if .75 * H > AS or not (H <= .53 * u or 17 / 8 * K * math.sinh(2.25 * H) <= .5) or not (fit(1, 0, H) and fit(2, 0, H)): return None
        return min(1, 2 * (u + 1.25 * H)) * math.cosh(1.5 * H)
    def march(f, x, b):
        o = []
        while x < b - 1e-12:
            H = (b - x) / 2
            if f(x + H, H) is None:
                lo, hi = 0., H
                for _ in range(20):
                    m = (lo + hi) / 2
                    if f(x + m, m) is None: hi = m
                    else: lo = m
                H = lo
            o.append((x + H, H, f(x + H, H))); x += 2 * H
        return o
    out = []
    if dl == 0: return [(H, w, max(abs(math.cos(u)), abs(math.sin(2 * u)))) for u, H, w in march(one, 0., math.pi / 2)]
    if r > .75:
        for u, H, w in march(inner, 0., math.asinh(math.sqrt(r) / dl)):
            sg = dl * math.sinh(u) / math.sqrt(r); y = sg * math.sqrt(1 - sg * sg / 4); out.append((H, w, max(y, y / (dl * math.cosh(u)))))
    for u, H, w in march(outer, math.pi / 3 if r > .75 else 0., math.pi):
        y = math.sin(u); out.append((H, w, max(y, y / math.sqrt(1 + r * r - 2 * r * math.cos(u)))))
    return out
def kernel_nodes(K, dl, tolE):                        # K class 1.15^m; 1-r snapped to a 5% grid (estimate only)
    Kb = min(19.2, 1.15 ** math.ceil(math.log(K) / math.log(1.15) - 1e-9)); d = 0. if dl <= 0 else min(1., math.exp(.05 * round(math.log(dl) / .05)))
    if (Kb, d) not in _pc:
        P = panels(Kb, d); _pc[Kb, d] = (sum(H * w for H, w, _ in P), [math.asinh(.8 / (max(M, 1e-6) * math.sqrt(Kb * Kb - .64))) for _, _, M in P])
    A, et = _pc[Kb, d]; m4 = math.floor(math.log2(tolE) * 4); tolE = 2 ** (m4 / 4); key = (Kb, d, m4)
    if key not in _pc:
        q = 12
        while 8 * 4. ** -q * A * (24 + 18 * Kb) > .375 * tolE: q += 2
        lp = math.log(1 + 2 * (67 + 66 * Kb) / (.375 * tolE)); _pc[key] = q * sum(8 * math.ceil(lp / x / 8) for x in et)
    return _pc[key]
def cost_sum(K, eps, w, wt, g, work, rl, re, zT, zU):
    c = dict(A=0, G=0, L=0, T=0, TL=0, max=0); w, wt = float(w), float(wt)
    def cheb(n): return [math.cos(math.pi * (2 * j + 1) / 2 / n) for j in range(n)]
    def mp(n, H, L):                                  # K6 nodes in floats
        lr, k0, kp = map(f2, L); q = math.exp(-4 * lr); Kh = math.pi / 2 / agm(1., kp); Y = math.pi * H / 4 / math.atanh(k0)
        return [4 * Y / math.pi * math.atanh(2 * math.pi / k0 / Kh * sum(q ** (m + .5) / (1 - q ** (2 * m + 1)) * math.sin((2 * m + 1) * math.asin(z)) for m in range(60))) for z in cheb(n)]
    def add(k, dl, q3, m):
        v = kernel_nodes(K, dl, eps / 3200 * q3); c[k] += v * m; c['max'] = max(c['max'], v)
    e0 = math.atanh(.75); e1 = math.atanh(1 - 16 * w)
    for al, rA, zA, rG, zG, zL in work:
        th = math.tanh(al); rho = 1 / math.cosh(al)
        def dl(om): ka = 1 - om; return rho ** 2 * om * (1 + ka) / (1 + math.hypot(ka * rho, th))
        for x in mp(rA[0], e0, rA[4])[:rA[0] // 2]: add('A', dl(1 - math.tanh(x)), th, zA)
        for x in mp(rG[0], (e1 - e0) / 2, rG[4]): add('G', dl(2 / (1 + math.exp(2 * (x + (e1 + e0) / 2)))), th, zG)
        for j in range(FACES): add('L', dl(j * w), th, zL)
    a1 = math.log(g['a1']); h1 = math.atanh(1 - 16 * wt)
    for la in mp(rl[0], math.atan(g['T']), rl[4])[:rl[0] // 2]:
        for x in mp(re[0], (h1 - a1) / 2, re[4]): d = 2 / (1 + math.exp(2 * (x + (h1 + a1) / 2))); add('T', d, (1 - d) * math.cos(la), zT)
        for j in range(FACES): add('TL', j * wt, (1 - j * wt) * math.cos(la), zU)
    return c

def main():
    cost = '--no-cost' not in sys.argv; led = open(sys.argv[sys.argv.index('--ledger') + 1], 'w') if '--ledger' in sys.argv else None
    print('GLOBAL',global_check(),flush=True)
    with Pool(4) as pool:
        for eps in [Fr(1, int(sys.argv[sys.argv.index('--eps') + 1]))] if '--eps' in sys.argv else (Fr(1, 128), Fr(1, 32), Fr(1, 16)):
            T = {}; C = {}; dig = hashlib.sha256(); print('\n=== eps =', eps)
            for gi, g in enumerate(GROUPS):
                log = []; nt, ns, ss, ts = shape_nodes(g, eps, log); L0 = leb(nt[0]) * leb(ns[0]); m = {}; lp = 0; amin = 9; dig.update('\n'.join(log).encode())
                if led: led.write('\n'.join(['# %s %s' % (eps, g['name'])] + log) + '\n')
                print(g['name'], 'w', float(width(eps, g['M2'])), 'w tip', float(width(eps, g['M2t'])), '\n   log t', (nt[0], str(nt[1]), int(nt[2].b) + 1, round(float(nt[3].a) - 5e-4, 3)), 'log s', (ns[0], str(ns[1]), int(ns[2].b) + 1, round(float(ns[3].a) - 5e-4, 3)))
                tg = {}
                for r in pool.imap(point_job, [(gi, eps, s, t, L0, cost) for s in ss for t in ts]):
                    for k, v in r[1].items(): T[k] = T.get(k, 0) + v; tg[k] = tg.get(k, 0) + v
                    for k, v in r[2].items(): m[k] = max(m.get(k, (0,)), v)
                    for k, v in r[3].items(): C[k] = max(C.get(k, 0), v) if k == 'max' else C.get(k, 0) + v
                    lp = max(lp, r[4]); amin = min(amin, r[7]); dig.update(r[5].encode())
                    if led: led.write('\n'.join(r[6]) + '\n')
                for k, v in m.items(): print('  ', k, v)
                print('   points', tg, sum(tg.values()), 'Lebesgue product', round(lp, 1), 'smallest alpha', round(amin, 4))
            print('TOTAL', T, sum(T.values()), '\n   ledger digest', dig.hexdigest())
            if cost: n = sum(v for k, v in C.items() if k != 'max'); print('kernel nodes %.3e' % n, {k: '%.2e' % v for k, v in C.items()}, 'mean %d' % (n / sum(T.values())), 'CPU h at 24-39 ns: %.1f-%.1f' % (n * 24e-9 / 3600, n * 39e-9 / 3600))
if __name__ == '__main__': main()
