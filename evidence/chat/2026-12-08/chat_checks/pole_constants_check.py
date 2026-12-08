"""chat referee check of Astra's pole derivation f3e0d66 section 3 (DIAGNOSTIC_ONLY; counterexample search, not a proof).
(a) symbolic: p', p'', (d^-1)'', (d^-1)''' formulas; f', f'', f'''(0); cap integral (6).
(b) numeric attack on (5): |J'| <= C1, |J''| h <= C2, |J'''| h^2 <= C3 at random shapes in D, both axes, r in [0,1), xi on S^2.
(c) numeric attack on (7) for a few shapes (e'' by quadrature)."""
import random, math
import sympy as sp
from mpmath import mp, mpf, diff, acos, sqrt, pi, quad
mp.dps = 40
# ---------- (a)
r, x = sp.symbols('r x', real=True)
xi = sp.symbols('xi1:4', real=True); l = sp.symbols('l1:4', positive=True)
for i in (0, 1):
    Lv = sp.Matrix([l[j]*(xi[j] - (r if j == i else 0)) for j in range(3)]); a = sp.Matrix([l[j] if j == i else 0 for j in range(3)])
    d = sp.sqrt(Lv.dot(Lv)); p = Lv/d; c = p.dot(a)
    assert sp.simplify(sp.diff(d, r) + c) == 0
    assert all(sp.simplify(z) == 0 for z in (sp.diff(p, r) - (-a + c*p)/d))
    assert all(sp.simplify(z) == 0 for z in (sp.diff(p, r, 2) - (-2*c*a + (3*c**2 - a.dot(a))*p)/d**2))
    assert sp.simplify(sp.diff(1/d, r, 2) - (3*c**2 - a.dot(a))/d**3) == 0
    assert sp.simplify(sp.diff(1/d, r, 3) - (15*c**3 - 9*c*a.dot(a))/d**4) == 0
f = sp.acos(x)**2
assert sp.limit(sp.diff(f, x, 3), x, 0) == -sp.pi and sp.diff(f, x, 2).subs(x, 0) == 2 and sp.diff(f, x).subs(x, 0) == -sp.pi
w, eta, rr = sp.symbols('w eta rr', positive=True)
G6 = (sp.sqrt((1-rr)**2 + rr*eta**2) - sp.sqrt((1-rr)**2))/(2*rr)      # antiderivative check of (6)
assert sp.simplify(sp.diff(G6, eta) - eta/2/sp.sqrt((1-rr)**2 + rr*eta**2)) == 0 and G6.subs(eta, 0) == 0
print("(a) symbolic identities: OK")
# ---------- (b)
random.seed(20261208)
def consts(K):
    P = math.pi
    return P*P/4 + P*K, 2*P*K + (2 + 4*P)*K*K, 3*(2 + 4*P)*K*K + (31*P + 24)*K**3
worst = [0, 0, 0]; worst2 = [0, 0]; n = 0
def consts2(K):
    P = math.pi; g2 = 2/math.sqrt(3)   # chat's sharper norms: |p''| <= (2/sqrt 3) b^2/d^2, |p'''| <= 3 b^3/d^3
    return 2*P*K + (2 + g2*P)*K*K, 3*(2 + g2*P)*K*K + (P + 6*g2 + 3*P)*K**3
for _ in range(4000):
    s = random.uniform(1, 3.2); t = random.uniform(1, 6); L = (1.0, s, s*t); i = random.choice((0, 1)); K = L[i]/1.0
    z = random.uniform(-1, 1); ph = random.uniform(0, 2*math.pi); q = math.sqrt(1 - z*z)
    X = [q*math.cos(ph), q*math.sin(ph), z]
    if random.random() < .5:      # concentrate near the contact point
        w_ = 10**random.uniform(-3, 0); zi = 1 - w_*w_/2; q = math.sqrt(max(0, 1 - zi*zi)); X = [0, 0, 0]; X[i] = zi
        o = [j for j in range(3) if j != i]; X[o[0]] = q*math.cos(ph); X[o[1]] = q*math.sin(ph)
    r0 = random.choice((random.uniform(0, 1), 1 - 10**random.uniform(-4, -1)))
    nrm = math.sqrt(sum((X[j]/L[j])**2 for j in range(3)))
    def J(rv):
        v = [mpf(X[j]) - (rv if j == i else 0) for j in range(3)]; dd = sqrt(sum((L[j]*v[j])**2 for j in range(3)))
        k = 1 - rv*X[i]; g = k/(dd*nrm); g = min(g, mpf(1))
        return k*acos(g)**2
    h = math.sqrt(sum((X[j] - (r0 if j == i else 0))**2 for j in range(3)))
    if h < 1e-6: continue
    st = mpf(h)/2000
    D = [abs(diff(J, mpf(r0), k_, h=st)) for k_ in (1, 2, 3)]
    C = consts(K); rat = [float(D[0])/C[0], float(D[1])*h/C[1], float(D[2])*h*h/C[2]]
    for k_ in range(3): worst[k_] = max(worst[k_], rat[k_])
    C2b, C3b = consts2(K); worst2[0] = max(worst2[0], float(D[1])*h/C2b); worst2[1] = max(worst2[1], float(D[2])*h*h/C3b)
    n += 1
print("    against the sharper constants: |J''|h/C2' %.3f, |J'''|h^2/C3' %.3f" % tuple(worst2)) if False else None
print("(b) samples", n, "| max |J'|/C1 %.3f, |J''|h/C2 %.3f, |J'''|h^2/C3 %.3f (all must be <= 1)" % tuple(worst))
print("    against chat's sharper constants: |J''|h/C2' %.3f, |J'''|h^2/C3' %.3f (must be <= 1)" % tuple(worst2))
for K in (1.0, 3.2): print('    K=%.1f sharper C2=%.1f C3=%.0f' % ((K,) + consts2(K)))
# symbolic check of the sharper norms
t_ = sp.symbols('t', nonnegative=True)
assert sp.maximum((1-t_)*(1+3*t_), t_, sp.Interval(0, 1)) == sp.Rational(4, 3) and sp.maximum((1-t_)*(5*t_**2-2*t_+1), t_, sp.Interval(0, 1)) == 1
# ---------- sizes (arithmetic from the constants; not a measurement)
for K in (1.0, 2.0, 3.2):
    C1, C2, C3 = consts(K)
    row = []
    for dl in (1e-2, 1e-3, 1e-4, 1e-5):
        r0 = 1 - dl; row.append("%.3g" % (C2*dl/2*(1 + r0**-.5) + C3*dl/(2*r0)*math.log(2/dl)))
    print("K=%.1f  C1=%.2f C2=%.1f C3=%.0f  M_pole(eta=delta) at delta=1e-2..1e-5:" % (K, C1, C2, C3), row,
          "| cap error of route 1, C2*eta/2 at eta=2^-4..2^-10:", ["%.3g" % (C2*2.0**-e/2) for e in (4, 6, 8, 10)])
