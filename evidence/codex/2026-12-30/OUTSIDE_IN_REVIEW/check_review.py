"""Figure, threshold and alternative-weight checks for Outside-in v0.2.
NumPy/SciPy. No input files. The time variable follows [4], equations (4)-(6).
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root
from scipy.special import roots_legendre


def setup(order):
    global v, w, y, wy
    z, weight = roots_legendre(order)
    v, w = (1+z)/2, weight/2
    # y = exp(u) for the shares. Tail errors are tiny on the path considered.
    y = np.exp(50*z)[:, None]
    wy = (25*weight)[:, None]


def signed(s, a, b):
    """f'/s for s<=1, s^3 f' otherwise. Subtract before integrating."""
    x = 1-v*v
    t = x/max(1., s*s)
    u = 1-t
    p = np.sqrt((u+a*t)*(u+b*t))
    g = ((a+b)*u+a*b*t)/(p*(p+u))
    return 3*np.sum(w*v*np.sqrt((1-x*min(1., s*s))/u)*(4/3-g)
                    *(t if s <= 1 else x))


def cap(s, a, b):
    """Derivative of the signed contribution from k<0 only, s>1."""
    h = s-1
    z = v**4
    t = (1+h*z)/s
    r2 = (h*(1-z)/s)*(1+t)
    d = h*(s+1-z)/s
    A, B = np.sqrt(d*d+a*r2), np.sqrt(d*d+b*r2)
    N = (np.sqrt(t*t+r2/a)+np.sqrt(t*t+r2/b))/2
    # Angular average of log distance is log((A+B)/2).
    return 2*h/s*np.sum(w*v**3*(t*(1+np.log(h*z)-np.log((A+B)*N/2))-h*z*d/(A*B)))


def shares(r):
    t = 1+y*r
    return np.sum(wy*(y*r/t)/np.sqrt(np.prod(t, axis=1))[:, None], axis=0)


def flow(time, log_l):
    r = np.exp(2*log_l)
    return shares(1/r)-shares(r)


def figures():
    for name, shape, threshold in [('flat', lambda r: (r*r, r*r), np.sqrt(4/3)),
                                   ('long', lambda r: (1., r*r), np.sqrt(5/3))]:
        def R(s):
            return brentq(lambda r: signed(s, *shape(r)), 1, 10)
        print(name, 'R(infty) =', threshold)
        print('s,R', [(s, R(s)) for s in [0, .5, 1, 1.4, 1.5, 2]])
        if name == 'flat':
            for s in [.6, .9, 1.1, 1.2]:
                h = 1e-5
                print('s, speed', s, 2*h/np.log(R(s-h)/R(s+h)))
            for r in [1.1, 1.3, 2.2]:
                a, b = shape(r)
                print('R, s*', r, brentq(lambda z: signed(z,a,b), 0, 10)
                      if r > threshold else 'none')
    for a,b in [(2,2),(1.8,2.05),(1.95,2.2)]:
        print('mixed', a,b, brentq(lambda s: signed(s,a,b), 0, 10))


def path(order):
    setup(order)
    start = np.log([1., 1.4, 60.])
    sol = solve_ivp(flow, [0, 4.2], start-start.mean(), method='DOP853',
                    dense_output=True, rtol=1e-11, atol=1e-13)
    assert sol.success

    def ratios(t):
        u = sol.sol(t)
        return np.exp(2*(u[[0,2]]-u[1]))

    birth = brentq(lambda t: signed(0, *ratios(t)), 0., 3.)
    crossing = brentq(lambda t: signed(1, *ratios(t)), 2., 3.)
    infinity = brentq(lambda t: ratios(t).sum()-8/3, 3., 4.2)
    print('order, birth, crossing, infinity', order, birth, crossing, infinity)

    def alternative(s, t, m):
        a,b = ratios(t)
        return signed(s,a,b)/s**3-m*cap(s,a,b)

    for m in [1,2]:
        for t in [crossing-.01, crossing, crossing+.01, 2.8, 2.9]:
            grid = 1+np.geomspace(1e-7, 9., 240)
            values = np.array([alternative(s,t,m) for s in grid])
            zeros = [brentq(alternative,grid[i],grid[i+1],args=(t,m))
                     for i in np.flatnonzero(values[1:]*values[:-1] < 0)]
            print('m, t, exterior roots', m,t,zeros)

    def fold(st):
        s,t = st
        eps = 1.e-5
        return [alternative(s,t,1),
                (alternative(s+eps,t,1)-alternative(s-eps,t,1))/(2*eps)]

    pair = root(fold, [1.12, 2.8])
    assert pair.success and np.linalg.norm(pair.fun)<1.e-8
    print('positive part, fold s,t', pair.x)
    positions = [brentq(lambda s: signed(s,*ratios(t)), 0, 1000)
                 for t in np.linspace(birth+.0001, infinity-.0001, 251)]
    print('251 samples, min step', np.min(np.diff(positions)))


if __name__ == '__main__':
    setup(384)
    figures()
    for n in [384, 768]:
        path(n)
