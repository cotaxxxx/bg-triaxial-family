"""Constants of HANDOFF_BOUND_B.md by interval arithmetic (mpmath iv, outward rounding).  No value of K is computed."""
from mpmath import iv
iv.dps = 40; R = lambda a, b=1: iv.mpf(a)/b; pi = iv.pi; up = lambda x: float(x.b)
def B(g, W, chi, s, H): U = W/chi; return 2*pi*g*W*U*s + 3*pi*g*s*U/(2*chi) + pi*g**3*H/2 + (2*pi*g + pi**2/4)*H
nc, ns, nt = 32, 14, 19; lam = lambda n: 1 + 2/pi*iv.log(R(n))
# angle, rho = 5/3: all exact rationals
sh2, H, S2 = R(1, 15), R(17, 15), R(8, 15); chi = 1 - R(231, 25)*sh2; W = 1 + sh2 + R(256, 25)*sh2; Mc = B(1/chi, W, chi, R(16, 5), H)/S2
print("angle  chi =", up(chi), "(48/125) W =", up(W), "(656/375)  bound", up(Mc), "< 2^11:", up(Mc) < 2**11)
hm = iv.sin(pi/(2*nc))
def shape(l, r, mid, sbar):
    al = l*(r - 1/r)/2; ov = l*(r + 1/r)/2; c = iv.cos(al); return al, iv.exp(mid - ov), iv.exp(mid + ov), B(1/c, R(1), c, sbar(mid, ov), R(1))/hm
l = iv.log(R(16, 5))/2; al, a0, a1, Ms = shape(l, R(4), -l, lambda m, o: iv.exp(o - m)); print("s  alpha", up(al), "< pi/2;  |y| in [%.5f, %.5f]; max(|y|, 1/|y|) = %.5f; bound %.1f < 2^14: %s" % (a0.a, a1.b, max(up(a1), up(1/a0)), up(Ms), up(Ms) < 2**14))
l = iv.log(R(6))/2; al, b0, b1, Mt = shape(l, R(14, 5), l, lambda m, o: R(16, 5)); print("t  alpha", up(al), "< pi/2;  |z| in [%.5f, %.5f]; 1/|z|^2 <= %.5f <= 16/5; bound %.1f < 2^13: %s" % (b0.a, b1.b, up(1/b0**2), up(Mt), up(Mt) < 2**13))
rem = lambda n, r, M, a: a*4*M*r**(1 - n)/(r - 1); e = [rem(nc, R(5, 3), 2**11, 1), rem(ns, R(4), 2**14, lam(nc)), rem(nt, R(14, 5), 2**13, lam(nc)*lam(ns))]
print("remainders x 512:", [round(up(512*x), 4) for x in e], all(up(512*x) <= 1 for x in e)); T = lam(nc)*lam(ns)*lam(nt)
print("product of Lebesgue bounds <= %.4f ; total %.7f < 1/128 = %.7f: %s ; nodes %d" % (up(T), up(T*R(1, 2**14) + sum(e)), 1/128, up(T*R(1, 2**14) + R(3, 512)) < 1/128, nc*ns*nt))
