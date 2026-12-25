"""Only registered diagnostics. Existing files are never overwritten."""

from plan import *


def probes(x):
    a, b, c = dims(x)
    return [(0, 0, 0), (a // 2, b // 2, c // 4), (a - 1, b - 1, c // 2 - 1)]


def work(x):
    if x == DEV[0]:
        yield from indices(x)
        p, q, r, s, *_ = shape(x)
        for j, (u, v, w) in enumerate(
            [(0, 0, 0), (F(1, 3), -F(1, 3), F(1, 8)), (-F(1, 2), F(1, 2), F(1, 4))]
        ):
            yield (-1, j, -1, (p + q + (q - p) * u) / 2, (r + s + (s - r) * v) / 2, w)
    else:
        a, b, c = dims(x)
        for k in range(c // 2):
            yield a // 2, b // 2, k
        yield probes(x)[0]
        yield probes(x)[-1]
        yield a // 2, b // 2, -1, F(1, 8)


if __name__ == "__main__":
    (HOME / "dev/gate.json").open("x").write(json.dumps(gate(), sort_keys=True))
    for x in DEV[::-1]:
        path = HOME / f"dev/axis{x[0]}.jsonl"
        with path.open("x") as out, (HOME / f"dev/axis{x[0]}.err").open("x") as log:
            with subprocess.Popen(
                [HOME / "build/point"], stdin=-1, stdout=-1, stderr=log, text=True
            ) as p:
                print(*x, *dims(x), file=p.stdin)
                for j, task in enumerate(work(x)):
                    print(30, 90, *task, file=p.stdin, flush=True)
                    line = p.stdout.readline()
                    if not line:
                        print("aborted", task, p.wait(), file=log)
                        raise RuntimeError(task)
                    out.write(line)
                    out.flush()
                    if j % 100 == 0:
                        print(x, j, json.loads(line)["cpu"], flush=True)
                p.stdin.close()
                require(p.wait() == 0, "worker")
