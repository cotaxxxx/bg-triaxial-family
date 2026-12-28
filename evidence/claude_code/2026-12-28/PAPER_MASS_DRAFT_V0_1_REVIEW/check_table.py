"""Point checks for the review of Paper_mass_draft_JA v0.1 (floating point, not a proof)."""
import mpmath as mp
mp.mp.dps = 40
half = mp.mpf(1)/2

# phi given by phi'(theta) as a function of v = tan(theta); A_phi claimed in the table of section 6
costs = {
 'theta^2':      (lambda v: 2*mp.atan(v),            lambda v:(2+v/mp.atan(v))/(1+v*v)),
 'theta^3':      (lambda v: 3*mp.atan(v)**2,         lambda v:(2+2*v/mp.atan(v))/(1+v*v)),
 'theta^4':      (lambda v: 4*mp.atan(v)**3,         lambda v:(2+3*v/mp.atan(v))/(1+v*v)),
 '1-cos':        (lambda v: v/mp.sqrt(1+v*v),        lambda v:3/(1+v*v)),
 'sin^2':        (lambda v: 2*v/(1+v*v),             lambda v:(3-v*v)/(1+v*v)),
 '-log cos':     (lambda v: v,                       lambda v:1+2/(1+v*v)),
}
for c in ('0.1','0.2','0.3'):
    cc = mp.mpf(c)
    costs['tan^'+c] = (lambda v,cc=cc: v**cc, lambda v,cc=cc: cc+2/(1+v*v))

def Q(dphi, v): return dphi(v)/(2*v*(1+v*v))
def split(H):   # y = sqrt(1-2t); T=(1-y^2)/2; features at t ~ 1/H
    pts = [mp.mpf(0), half]
    for k in (1, 10, 100, 1000):
        t = k/H
        if t < half: pts.append(mp.sqrt(1-2*t))
    if H > 1: pts += [mp.sqrt(1-2*t) for t in (mp.mpf('.01')/H, mp.mpf('.1')/H) if t < half]
    return sorted(set(pts+[mp.mpf(1)]))
def J0S(dphi, lam):
    H = abs(1/lam-lam)
    f = lambda y: (lambda T: T*T*Q(dphi,H*T)*(4*lam**2-1+5*(1-lam**2)*T) if T>0 else mp.mpf(0))((1-y*y)/2)
    return mp.quad(f, split(H))
def J0(dphi, lam):
    H = abs(1/lam-lam)
    f = lambda y: (lambda T: T*T*Q(dphi,H*T) if T>0 else mp.mpf(0))((1-y*y)/2)
    return mp.quad(f, split(H))
def S(dphi, lam): return J0S(dphi,lam)/J0(dphi,lam)

print('1  A_phi of the table against the log-slope of P, and monotonicity')
for n,(d,A) in costs.items():
    P = lambda v: v*v/(2*(1+v*v))*d(v)
    err = max(abs(v*mp.diff(P,v)/P(v)-A(v)) for v in map(mp.mpf,('0.03','0.7','1','4','60')))
    g = [A(mp.mpf(10)**(mp.mpf(k)/20)) for k in range(-60,121)]
    print(f'   {n:9s} max diff {mp.nstr(err,2):8s} nonincreasing on a grid: {all(a>=b for a,b in zip(g,g[1:]))}  A at v=1e6: {mp.nstr(g[-1],6)}')

print('2  axis ratio of the other shape')
for n,(d,A) in costs.items():
    if n=='-log cos':
        print('   -log cos  S at 1e-6:', mp.nstr(S(d,mp.mpf('1e-6')),8)); continue
    lo,hi = mp.mpf('1e-6'), half
    for _ in range(60):
        m = mp.sqrt(lo*hi)
        if S(d,m)<0: lo=m
        else: hi=m
    print(f'   {n:9s} {mp.nstr(lo,12)}')

print('3  J0*S for theta^2 at the two ends (independent quadrature)')
for a in (7918096115, 7918096116):
    print('  ', a, mp.nstr(J0S(costs['theta^2'][0], mp.mpf(a)/10**12), 20))
