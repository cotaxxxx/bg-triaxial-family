"""Sanity check of (B): sampled largest |integrand of (A)| on the three ellipses against (B).  Floating point, no proof material."""
import numpy as np
from design_formulas import f3, grid, setup
def A_integrand(b, y, z, P, F):                       # (A) in the body axes, b, y, z may be complex; returns the integrand of d_beta R / d
    s, u, v = setup(P, F); c, S = np.cos(b), np.sin(b); nx, ny = v[0]*c - v[1]*S, v[0]*S + v[1]*c; xx, xy = u[0]*c - u[1]*S, u[0]*S + u[1]*c
    A = nx**2 + y*y*ny**2 + z*z*v[2]**2; Bq = xx**2 + xy**2/y**2 + u[2]**2/z**2; g = s/np.sqrt(A + 0j)/np.sqrt(Bq + 0j); f, p1, p2, _ = f3(g); G = -g*p1; Gd = g*(-p1 - g*p2)
    M = xx*c + xy*S/y**2; oA = y*y*nx*ny/A; o = oA - xx*xy/Bq
    return (Gd + G)*M*o + s*s/A*(2*G + Gd)*oA - g*g*Gd*xx*xy + (G - f)*(xx*S + xy*c)
def B(g, W, chi, s, H): U = W/chi; return 2*np.pi*g*W*U*s + 3*np.pi*g*s*U/(2*chi) + np.pi*g**3*H/2 + (2*np.pi*g + np.pi**2/4)*H
P, F, W = grid(40, 60); bs = np.linspace(0, np.pi/2, 13); K = lambda b, y, z: (W*A_integrand(b, y, z, P, F)).sum()/np.sin(2*b)
from design_formulas import K8; b = .7; print("(A) = (8):", K(b, .6, 2.), K8(np.cos(2*b), np.sin(2*b), .6, 2., 40, 60)); b = .7 + .2j; print("complex angle:", K(b, .6, 2.), K8(np.cos(2*b), np.sin(2*b), .6, 2., 40, 60))
e = np.log(5/3)/2; v = max(abs(A_integrand(x + 1j*e, y, z, P, F)).max() for x in bs for y in (.3125, .5, .8, 1.) for z in (1., 2.5, 6.)); chi = 48/125; print("angle  sample %.1f <= (B) %.1f" % (v, B(1/chi, 656/375, chi, 3.2, 17/15)))
for nm, l, m, r in (("s", np.log(3.2)/2, -np.log(3.2)/2, 4.), ("t", np.log(6)/2, np.log(6)/2, 2.8)):
    v = 0
    for t in np.linspace(0, np.pi, 13):
        w = np.exp(m + l*(r*np.exp(1j*t) + np.exp(-1j*t)/r)/2)
        for x in bs:
            for o in ((1., 2.5, 6.) if nm == "s" else (.3125, .5, .8, 1.)): v = max(v, abs(A_integrand(x, *((w, o) if nm == "s" else (o, w)), P, F)).max())
    c = np.cos(l*(r - 1/r)/2); print(nm, " sample %.1f <= (B) %.1f" % (v, B(1/c, 1., c, np.exp(l*(r + 1/r)/2 - m) if nm == "s" else 3.2, 1.)))
