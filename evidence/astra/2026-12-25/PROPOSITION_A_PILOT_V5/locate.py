"""Development only, REGISTER.md. No campaign."""

from geometry import *
import subprocess


def shape(n, s, t, x):
    a, _, b, *_ = geometry(x)
    u, v = F(11, 20 * n), F(5, 8 * n)
    a += ((s - a) // u) * u
    b += ((t - b) // v) * v
    return a, a + u, b, b + v


if __name__ == "__main__":
    s = F(512, 161)
    x = (2, 3, 7, 0)
    with open("dev/bracket.jsonl", "x") as log:

        def sign(t):
            for q in (14, 16):
                r = subprocess.run(
                    list(map(str, ["build/axis", 2, 0, q, s, s, t, t, 0, 0, "e2"])),
                    capture_output=True,
                    text=True,
                )
                print(
                    json.dumps([str(t), q, r.returncode, r.stdout, r.stderr]),
                    file=log,
                    flush=True,
                )
                a, b = map(F, json.loads(r.stdout)["e2"])
                print(t, q, float(a), float(b))
                if a > 0:
                    return 1
                if b < 0:
                    return -1
            raise ValueError("undecided")

        a, b = F(1511, 256), F(1519, 256)
        left = sign(a)
        assert left == -sign(b)
        for _ in range(12):
            if shape(32, s, a, x) == shape(32, s, b, x):
                break
            m = (a + b) / 2
            if sign(m) == left:
                a = m
            else:
                b = m
        print(a, b, shape(32, s, a, x), shape(32, s, b, x))
