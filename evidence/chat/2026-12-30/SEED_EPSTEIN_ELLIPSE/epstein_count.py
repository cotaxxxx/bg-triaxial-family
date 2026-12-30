
import mpmath as mp, numpy as np
from epstein import Lam
def total_zeros(y, T=24.975, sl=-1.5, sr=2.5, tb=0.1, h=0.02):
    # argument principle on the rectangle [sl,sr] x [tb,T]
    pts = []
    for a,b in [((sr,tb),(sr,T)),((sr,T),(sl,T)),((sl,T),(sl,tb)),((sl,tb),(sr,tb))]:
        L = abs(complex(*b)-complex(*a)); n = int(L/h)+1
        for i in range(n): pts.append(complex(*a)+(complex(*b)-complex(*a))*i/n)
    pts.append(complex(sr,tb))
    v = [complex(Lam(mp.mpc(p.real,p.imag), y)) for p in pts]
    ang = np.unwrap(np.angle(v))
    return y, (ang[-1]-ang[0])/(2*np.pi), int(np.min(np.abs(np.diff(np.angle(v)) % (2*np.pi) - np.pi)) < 0.3)
def fine_line(y, T=24.975, h=0.01):
    ts = np.arange(0.05, T, h)
    f = [float(mp.re(Lam(mp.mpc(0.5,t), y))) for t in ts]
    f = np.array(f); return y, int(np.sum(np.sign(f[1:])!=np.sign(f[:-1])))
