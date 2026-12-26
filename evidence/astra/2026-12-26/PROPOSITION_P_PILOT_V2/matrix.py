"""Off-sample component registry and independent high-precision finite differences."""

from ledger import *
import subprocess, sys
import mpmath as mp

NAMES = ["C", "R", "C+R", "C-R"]


def cases(k, i, label):
    # k=0 direct, 1 rotating, 2 mixed, 3 & 4 exact antiderivatives
    r, w = [
        ("3/10", "1/3"),
        ("3/10", "1/32"),
        ("1/8", "1/32"),
        ("1/8", "1/32"),
        ("3/10", "1/32"),
    ][k]
    X = ["8/5", "11/10", r, w, "3/8", "5/8"]
    outside(list(map(point, X[:4])))
    for aux in ([-1] + list(range(4, 4 + k)) if k in (1, 2) else [-1]):
        for p in range(-1, 4):
            yield [i, k, label, p, aux], X


def matrix():
    for k, i, l in product((0, 1, 2, 3, 4), (1, 2), NAMES):
        yield from cases(k, i, l)


def ref(meta, X):
    i, k, l, p, aux = meta

    # Differentiate scalar expressions. No jet propagation; unit vectors and actual acos.
    def scalar(s, t, r, w, a, b, h1, h2):
        co = mp.mpf(3) / 5
        sn = mp.mpf(4) / 5
        y = sn * 5 / 13
        z = sn * 12 / 13

        def base(shear):
            mixed = k in (2, 3)
            z0 = w * a + h1 if shear and k == 1 else w
            theta = mp.atan(z0)
            c = mp.cos(theta)
            d = mp.sin(theta)
            X1, X2 = (co, y) if mixed else (co * c - y * d, co * d + y * c)
            if i == 2:
                X1, X2 = X2, X1
            rad = r if shear else r + h1
            qx, qy = (rad * c, rad * d) if i == 1 else (rad * d, rad * c)
            if shear and k == 2:
                qx, qy = a * qx + h1, b * qy + h2
            V = [X1 - qx, s * (X2 - qy), s * t * z]
            N = [X1, X2 / s, z / (s * t)]
            dot = mp.fdot(V, N)
            U = [v / mp.norm(V) for v in V]
            n = [v / mp.norm(N) for v in N]
            g = mp.fdot(U, n)
            f = mp.acos(g)
            if not shear:
                return dot * f * f / r
            B = dot * g * 2 * f / mp.sqrt(1 - g * g) * (U[0] * U[1] - n[0] * n[1])
            if k == 2:
                return B
            return (1 + w * w) * B / (r * r * (1 if k == 1 else w))

        return sn * base(scalar.shear)

    args = tuple(map(mp.mpf, X + ["0", "0"]))

    def term(shear):
        scalar.shear = shear
        bits = [int(j == p or j == aux) for j in range(6)] + [
            int(not shear or k in (1, 2)),
            int(shear and k == 2),
        ]
        return mp.diff(scalar, args, tuple(bits), method="step", addprec=35)

    A = term(True) if l != "R" else 0
    B = term(False) if l != "C" else 0
    return A + (-B if l == "C-R" else B)


def compare():
    mp.mp.dps = 80
    lines = list(matrix())
    data = "".join(" ".join(map(str, meta + X)) + "\n" for meta, X in lines)

    def execute(file, data=data):
        return list(
            map(
                json.loads,
                subprocess.check_output([file], text=True, input=data).splitlines(),
            )
        )

    old = execute(
        "build/old_field",
        "".join(s for s in data.splitlines(True) if int(s.split()[1]) < 3),
    )
    old += [None] * (len(lines) - len(old))
    new = execute("build/field")
    for (meta, X), a, b in zip(lines, old, new, strict=True):
        y = mp.nstr(ref(meta, X), 65)

        def test(v):
            lo, hi = span(v)
            return lo <= F(y) <= hi

        print(
            dump(
                dict(
                    meta=meta,
                    X=X,
                    reference=y,
                    old=a if meta[1] < 3 else None,
                    old_ok=test(a) if meta[1] < 3 else None,
                    new=b,
                    ok=test(b),
                )
            ),
            flush=True,
        )


if __name__ == "__main__":
    compare()
