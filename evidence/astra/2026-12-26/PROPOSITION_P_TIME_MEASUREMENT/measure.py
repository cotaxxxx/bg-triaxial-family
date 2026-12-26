import numpy as np, angular as a, other, time, math
from plan import *
from angular import F

native = a.vectors


def ref(r, b, s, K):
    # Energy gradient in fixed physical axes, integrated over shells of chord distance.
    q = r * np.array([np.cos(b), np.sin(b), 0])
    L = np.array([1, s, K])
    phi = np.pi * np.arange(1024) / 512
    z, w = np.polynomial.legendre.leggauss(32)
    E = np.zeros(3)
    edges = sorted(
        set([0, 2] + [2.0 ** (-i) for i in range(13)] + list(np.linspace(0.25, 2, 33)))
    )
    for a, d in zip(edges, edges[1:]):
        # integrate in chi to remove the antipodal square root
        lo, hi = 2 * np.arcsin(np.array([a, d]) / 2)
        angle = ((lo + hi) / 2 + (hi - lo) * z / 2)[:, None]
        x = np.cos(angle)
        y = np.sin(angle) * np.cos(phi)
        xi = np.stack(
            [
                np.cos(b) * x - np.sin(b) * y,
                np.sin(b) * x + np.cos(b) * y,
                np.sin(angle) * np.sin(phi),
            ],
            axis=-1,
        )
        v = (xi - q) * L
        u = v / np.linalg.norm(v, axis=-1, keepdims=True)
        S = np.linalg.norm(xi / L, axis=-1)
        g = (u * (xi / L)).sum(axis=-1) / S
        t = np.arccos(np.clip(g, 0, 1))
        G = 2 * g / np.sinc(t / np.pi)
        grad = xi * (G - t * t)[..., None] - L * u * (S * g * G)[..., None]
        E += np.einsum(
            "ij,ijk->k", w[:, None] * np.sin(angle) * ((hi - lo) / 4096), grad
        )
    return (E[1] / q[1] - E[0] / q[0]) / (s - 1 / s)


def sample(c, j, tag, r, beta):
    start = time.process_time_ns()
    s, t = map(A, c["shape"])
    K = s * t
    a.s = other.s = s
    a.K = other.K = K
    if j in (0, 1, 3) or tag == "old":
        row = other.calc(j, r, beta, [24, 20, 16, 16][j])
    else:
        a.vectors = native
        factor = A(1)
        if tag in ("0", "2"):
            co0, f = beta.cos(), beta.sin()

            def vectors(d, co, sn):
                x, y, h, b = d[:4]
                return (
                    (co0 * h - f * b * co),
                    s * (f * h + co0 * b * co),
                    K * b * sn,
                ), ((co0 * x - f * y * co), (f * x + co0 * y * co) / s, y * sn / K)

            a.vectors = vectors
            factor = (2 * beta).sin()
        alt = tag == "cut"
        cut = F(1, 3) + F(int(alt), 1024)
        a.quad = 0
        vals = [a.integrate(r, k, cut, alt) for k in (True, False)]
        out = (
            (sum(x for x, m, n in vals) + A(0, 8 * sum(m for x, m, n in vals) / 4**16))
            * 2
            / r**2
            / factor
        )
        row = dict(
            lo=float(out.lower()),
            hi=float(out.upper()),
            width=float(out.rad()),
            panels=[n for x, m, n in vals],
            quad=a.quad,
        )
        a.vectors = native
    row["ns"] = time.process_time_ns() - start
    row.update(
        shape=c["shape"],
        j=j,
        tag=tag,
        r=float(r),
        beta=float(beta),
        reference=float(ref(float(r), float(beta), float(s), float(K))),
    )
    return row


def validate(d, c, j, tag, r, beta):
    assert (d["shape"], d["j"], d["tag"], d["r"], d["beta"]) == (
        c["shape"],
        j,
        tag,
        float(r),
        float(beta),
    )
    assert type(d["ns"]) == int and 0 < d["quad"] < d["ns"] / 1e9
    assert all(math.isfinite(d[k]) for k in ("lo", "hi", "reference", "width"))
    assert (
        d["lo"] < d["reference"] < d["hi"]
        and 0 < math.nextafter(d["width"], math.inf) <= 2**-16
    )


def pairs(group):
    for x, y in [("base", "old"), ("1", "cut")]:
        l, h = [group[2, k] for k in (x, y)]
        assert max(l["lo"], h["lo"]) < min(l["hi"], h["hi"])
