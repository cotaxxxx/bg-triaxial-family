import angular as a
from angular import A, Z, pi, s, K, json, time, F
from bounds import eta


def axis(s, K, r, sector):
    assert r == 1 and sector in (1, 2)
    j, q = 3, 24
    beta = A(0) if sector == 1 else pi / 2
    quad = 0
    c = beta.cos()
    f = beta.sin()
    nodes = [A.legendre_p_root(q, i, weight=True) for i in range(q)]
    end = pi / 2 if j == 3 else pi

    def coords(u):
        if j == 3:
            return (
                (2 * u).cos(),
                (2 * u).sin(),
                -u.sin(),
                u.cos(),
                u.sin(),
                4 * u.sin() ** 3 * u.cos() / pi,
            )
        x, y = u.cos(), u.sin()
        return x, y, x - r, y, (1 - r * x), (1 - r * x) * y / (2 * pi)

    def vectors(d, co, sn):
        x, y, h, b = d[:4]
        return ((c * h - f * b * co), s * (f * h + c * b * co), K * b * sn), (
            (c * x - f * y * co),
            (f * x + c * y * co) / s,
            y * sn / K,
        )

    def major(u, h, v, k, i, side1, side2):
        z = a.arg(u, h, i == 0, side1)
        p = a.arg(v, k, i == 1, side2)
        d = coords(z)
        U, N = vectors(d, p.cos(), p.sin())
        if not a.good(U) or not a.good(N):
            return None
        w = d[4]
        if j != 3:
            if not (w.real > 0 and 4 * abs(w.imag) < 3 * w.real):
                return None
        else:

            def root(V):
                return sum(x * x for x in V).sqrt()

            # |arg(ES)| < 2 atan(1/2), |sin arg| < 4/5
            def lower(V):
                return sum(abs(x.real).lower().max(A(0)) * abs(x.real).lower().max(A(0)) for x in V).sqrt()

            loss = (-w.real.lower()).max(A(0)) + 4 * abs(w.imag).upper() / 5
            if not 2 * loss < 3 * lower(U) * lower(N) / 4:
                g = w / (root(U) * root(N))
                if not g.real > -A(1) / 2:
                    return None
        m = A(5) / 3
        gu = abs(w).upper() * 4 / (3 * lower(U) * lower(N))
        return abs(d[5]).upper() * 2 * pi * gu * (2 * s * m + 3 * s * m * m)

    todo = [
        (F(i, 8), F(i + 1, 8), F(jj, 8), F(jj + 1, 8))
        for i in range(8)
        for jj in range(8)
    ]
    total = A(0)
    M = A(0)
    n = 0
    while todo:
        l, h, b, t = todo.pop()
        u = end * (l + h) / 2
        du = end * (h - l) / 2
        v = pi * (b + t) / 2
        dv = pi * (t - b) / 2
        m, p = [a.certify(major, u, du, v, dv, i) for i in (0, 1)]
        if m is None or p is None:
            assert max(h - l, t - b) > F(1, 65536)
            if p is not None or (m is None and du > dv):
                todo.extend([(l, (h + l) / 2, b, t), ((h + l) / 2, h, b, t)])
            else:
                todo.extend([(l, h, b, (b + t) / 2), (l, h, (b + t) / 2, t)])
            continue
        n += 1
        M += 4 * du * dv * (m + p)
        before = time.process_time()
        phi = [((v + dv * z).cos(), (v + dv * z).sin(), w) for z, w in nodes]
        for z, w in nodes:
            d = coords(u + du * z)
            acc = A(0)
            for co, sn, wt in phi:
                (X, Y, W), (P, Q, R) = vectors(d, co, sn)
                D = X * X + Y * Y + W * W
                S = P * P + Q * Q + R * R
                g = d[4] / (D * S).sqrt()
                G = 2 * g * g.acos() / (1 - g * g).sqrt()
                Qg = (G - 2 * g * g) / (1 - g * g)
                xy = X * Y / D
                pq = P * Q / S
                delta = s - 1 / s
                db = (
                    s * (X * X / D + Q * Q / S)
                    - (Y * Y / D + P * P / S) / s
                    - 2 * delta * (xy * xy + pq * pq)
                )
                acc += wt * (G * db - delta * Qg * (xy - pq) ** 2)
            total += du * dv * w * acc * d[5]
        quad += time.process_time() - before
    out = (total + A(0, 8 * M / 4**q)) * (3 - 2 * sector) / r**2
    return dict(
        quad=quad,
        j=j,
        r=str(r.mid()),
        beta=str(beta.mid()),
        panels=n,
        lo=float(out.lower()),
        hi=float(out.upper()),
        width=float(out.rad()),
    )
