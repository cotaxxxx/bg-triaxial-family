from worker import *
import numpy as np


def cross(s, t, r, w, i, order=96):
    # Fixed Cartesian sphere. Polar variable is xi3; independent gradient formula.
    z, d = np.polynomial.legendre.leggauss(order)
    z = z[:, None]
    phi = np.arange(4 * order) * np.pi / (2 * order)
    v = np.sqrt(1 - z * z)
    xi = np.stack(np.broadcast_arrays(v * np.cos(phi), v * np.sin(phi), z), axis=-1)
    L = np.array([1, s, s * t])

    def fields(w, axis):
        q = r * np.array([1, w, 0] if axis == 1 else [w, 1, 0]) / np.hypot(1, w)
        a = (xi - q) * L
        u = a / np.linalg.norm(a, axis=-1, keepdims=True)
        n = xi / L
        S = np.linalg.norm(n, axis=-1, keepdims=True)
        n = n / S
        g = np.clip((u * n).sum(axis=-1), 0, 1)
        th = np.arccos(g)
        P = 2 / np.sinc(th / np.pi)
        W = (1 - xi @ q) * g * P

        def mean(f):
            return float(np.sum(d[:, None] * f) / (8 * order))

        shear = mean(W * (u[:, :, 0] * u[:, :, 1] - n[:, :, 0] * n[:, :, 1]))
        diag = mean(
            W * (u[:, :, 0] ** 2 - u[:, :, 1] ** 2 - n[:, :, 0] ** 2 + n[:, :, 1] ** 2)
        )
        E = [
            mean(
                xi[:, :, l] * (g * P - th**2)
                - S[:, :, 0] * L[l] * u[:, :, l] * g * g * P
            )
            for l in range(2)
        ]
        return q, E, shear, diag

    q, E, T, _ = fields(w, i)
    ans = {"direct": T / (q[0] * q[1]), "R": np.dot(E, q[:2]) / r**2}
    if s == 1:
        ans["diagonal"] = fields(0, 1)[3] / r**2
    else:
        ans["gradient"] = (E[1] / q[1] - E[0] / q[0]) / (s - 1 / s)
    return np.array([ans["gradient"], ans["R"]])


def run():
    for k, r, w in [
        (0, "3/10", "1/3"),
        (3, "1/8", "1/32"),
        (1, "3/10", "0"),
        (4, "3/10", "1/32"),
    ]:
        X = list(map(point, ["8/5", "11/10", r, w]))
        outside(X)
        for i in (1, 2):

            def ref(x, n):
                if x[3]:
                    return cross(*x, i, n)
                u = [cross(*x[:3], h, i, n) for h in [1 / 2048, 1 / 1024]]
                return (4 * u[0] - u[1]) / 3

            x = np.array([float(mid(t)) for t in X])

            def refs(n, h):
                yield ref(x, n)
                for d in np.eye(4) * h:
                    yield (
                        8 * (ref(x + d, n) - ref(x - d, n))
                        - ref(x + 2 * d, n)
                        + ref(x - 2 * d, n)
                    ) / (12 * h)

            y = list(refs(64, 1 / 4096))
            z = list(refs(96, 1 / 8192))
            for name, co in zip(
                ["C", "R", "C+R", "C-R"], [[1, 0], [0, 1], [1, 1], [1, -1]]
            ):
                for exe in (
                    ["old", "p"]
                    if k == 0 and name.startswith("C") and len(name) > 1
                    else ["p"]
                ):
                    msg = "".join(
                        " ".join(
                            [str(p), "-1"]
                            + [
                                v
                                for pair in encode(X + [point("1/2"), point("1/2")])
                                for v in pair
                            ]
                        )
                        + "\n"
                        for p in range(-1, 4)
                    )
                    out = subprocess.check_output(
                        ["build/" + exe, "10", str(i), str(k), name, "0", "240"],
                        input=msg,
                        text=True,
                    )
                    for p, row in zip(range(-1, 4), out.splitlines(), strict=True):
                        a = json.loads(row)
                        v = add(
                            span(a["sum"]),
                            span(a["fb"]),
                            sym((span(a["mx"])[1] + span(a["my"])[1]) * F(8, 4**10)),
                        )
                        b = float(z[p + 1] @ co)
                        print(
                            dump(
                                dict(
                                    exe=exe,
                                    k=k,
                                    i=i,
                                    label=name,
                                    p=p,
                                    X=encode(X),
                                    v=fmt(v),
                                    ref=b,
                                    coarse=float(y[p + 1] @ co),
                                    ok=v[0] <= F(b) <= v[1],
                                )
                            ),
                            flush=True,
                        )


if __name__ == "__main__":
    run()
