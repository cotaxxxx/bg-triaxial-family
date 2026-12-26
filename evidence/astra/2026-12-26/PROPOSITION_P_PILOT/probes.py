"""Single-component probes on off-sample shapes; no pilot scheduling."""

from worker import *


def probe(x, k, m, p, d, box, which, q, lab="C"):
    outside(x)
    key = [0, 0, 1, k, m]
    a = clock()
    row = [p, d, encode(box)]
    text = " ".join([str(p), str(d)] + [v for pair in row[2] for v in pair]) + "\n"
    z = subprocess.run(
        [HOME / "build/p", str(q), "1", str(route(key)), lab, str(int(k == 5)), "6"],
        input=text,
        capture_output=True,
        text=True,
        timeout=30,
    )
    elapsed = [(v - u) / NS for v, u in zip(clock(), a)]
    need(z.returncode in (0, 75), z.stderr)
    print(
        dump(
            dict(
                input=row,
                key=key,
                q=q,
                lab=lab,
                component=which,
                cpu_wall=elapsed,
                raw=json.loads(z.stdout) if not z.returncode else "timeout",
            )
        ),
        flush=True,
    )


if __name__ == "__main__":
    for r, w, k in [("1/8", "1/3", 1), ("3/10", "1/32", 2)]:
        X = list(map(point, ("101/100", "101/100", r, w)))
        for p, d in [(-1, -1), (-1, 4), (3, 4)]:
            A = next(
                a
                for l, weight, z, a in tasks(X, [0, 0, 1, k, 0], "C", True)
                if (l, z) == (p, d)
            )
            probe(X, k, 0, p, d, A, "first subcell", 6)
