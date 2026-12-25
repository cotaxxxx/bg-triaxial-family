"""Deterministic centre protocol. Yield complete units; None means discard and split."""

from bounds import *
from geometry import curve
from policy import gate


def verdict(v):
    for k in ("H", "e2", "Hu"):
        if k in v:
            l, h = iv(v[k])
            if h < 0 or (k == "H" and l > 0):
                return k


def leading(root, path, b, cache, n):
    key = (root[0], *b[:4], R, n)
    if key in cache:
        source, tickets, stop = cache[key]
        yield dict(
            method="reuse",
            source=source,
            tickets=tickets,
            stop=stop,
            axis=root[0],
            P=strings(b[:4]),
            R=str(R),
            pieces=n,
        )
        return tickets[-1]["after"] if tickets else {}
    tickets = []
    cache[key] = (path, tickets, "cut")
    box = strings((*b[:4], F(0), R))
    v = {}
    for q in (10, 14):
        data = yield dict(method="lead", n=q, axis=root[0], box=box, pieces=n)
        if data is None:
            return v
        z = assemble(data, root[0], b, q, n)
        value = iv(z["Hu"])
        if v:
            value = meet(value, iv(v["Hu"]))
        v = {"Hu": strings(value)}
        yield dict(method="result", n=q, details=z, after=v)
        tickets.append(
            dict(
                source=path,
                n=q,
                axis=root[0],
                P=box[:4],
                R=str(R),
                complete=True,
                pieces=n,
                after=v,
            )
        )
        if verdict(v):
            break
    cache[key] = (path, tickets, "finished")
    return v


def program(root, path, b, cache):
    hard = root[0] == 2 and root[1] >= 1 and root[2] == 7
    depth = len(path)
    if curve(root) and depth <= (14 if hard else 11):
        if depth not in (8, 11, 14):
            return {}
        return (yield from leading(root, path, b, cache, 8 if hard else 1))
    return (yield from normal(root, depth, b))


def floor(rec):
    a = rec["widths"]
    return F(a["angular"][1]), F(a["nodes"][1]) + F(a["fallback"][1])


def reached(pair):
    return pair[0] > 0 and pair[1] <= pair[0]


def normal(root, depth, b):
    a, h = b[4:]
    ext = (*b[:4], F(0), h)
    halves = [(*b[:4], F(0), h / 2), (*b[:4], a / 2, h)]
    u = (a * a, h * h)
    acc = {}
    pts = {}
    terms = {}
    flags = {}
    qfloor = {}
    mid_q = {}
    gradient_q = {}
    A = I4 = None

    def put(k, x):
        acc[k] = strings(meet(iv(acc[k]), x) if k in acc else x)

    def slope():
        if a and "e2" in acc and "H" in acc:
            put(
                "Hu",
                mul(
                    sub(iv(acc["e2"]), iv(acc["H"])), (1 / (2 * h * h), 1 / (2 * a * a))
                ),
            )

    def expansion(d):
        nonlocal A, I4
        for k, tag in [("A", "zero_e2"), ("I4", "center_e4")]:
            qfloor[k] = floor(d["_integrals"][tag])
        A = meet(A, iv(d["A"])) if A else iv(d["A"])
        I4 = meet(I4, iv(d["I4"])) if I4 else iv(d["I4"])
        put("Hu", scale(I4, F(1, 6)))
        put("H", add(A, mul(u, scale(I4, F(1, 6)))))
        put("e2", add(A, mul(u, scale(I4, F(1, 2)))))
        put("H", add(A, mul((0, h * h), scale(I4, F(1, 2)))))

    def update(label, x, d, point=False):
        for k in (("H", "e2") if label == "C1" else ("e2",)):
            index = (label, k)
            tag = "center_g" if k == "H" else "center_e2"
            rec = d["_integrals"][tag]
            m = (x[4] + x[5]) / 2
            factor = 1 / m if k == "H" else F(1)
            p = scale(iv(rec["value"]), factor)
            pts[index] = meet(pts[index], p) if index in pts else p
            mid_q[index] = q
            if not point:
                gradient_q[index] = q
                terms[index] = [iv(d[k + "_" + j + "_term"]) for j in "str"]
            ang, nodes = floor(rec)
            flags[index] = (
                ang * factor,
                nodes * factor + sum(map(width, terms[index])),
            )
            if label == "C1":
                put(k, value(label, k))
        if label == "E":
            put("H", value("E"))
            put("e2", value("E"))

    def value(label, k="e2"):
        return add(pts[label, k], *terms[label, k])

    def two():
        L = [meet(value(t), value("E")) for t in ("L", "M")]
        put("H", scale(add(*L), F(1, 2)))
        put("e2", L[1])

    def active():
        return [
            t for t in ("C1", "E", "two") if (("L" if t == "two" else t), "e2") in flags
        ]

    def want(t):
        if t == "two":
            return reached(scale_pair(flags["L", "e2"], flags["M", "e2"]))
        return any(reached(pair) for (name, _), pair in flags.items() if name == t)

    def scale_pair(x, y):
        return tuple((u + v) / 2 for u, v in zip(x, y))

    def request(method, boxes):
        return dict(method=method, n=q, axis=root[0], boxes=[strings(x) for x in boxes])

    actions = ["direct"]
    for q, nextq in [(6, 10), (10, 14), (14, 16), (16, None)]:
        before = acc.copy()
        for name in actions:
            if name == "two":
                if F(acc["e2"][0]) <= 0:
                    continue
                s, t, r = map(width, terms["E", "e2"])
                if r <= s + t or r <= flags["E", "e2"][0]:
                    continue
            boxes = {
                "E": [ext],
                "two": halves if a else halves[:1],
                "point-E": [ext],
                "point-two": halves if a else halves[:1],
            }.get(name, [b])
            # At a=0 the second half is the extension. Only reuse same-q receipts.
            share = name == "point-two" and not a and "point-E" in actions
            if name == "point-two" and not a and not share:
                boxes = halves
            rows = yield request(name, boxes)
            if rows is None:
                return acc
            d = rows[0]
            if name in ("direct", "C1"):
                for k in ("H", "e2", "Hu"):
                    if k in d:
                        put(k, iv(d[k]))
            if name in ("direct", "Q"):
                expansion(d)
            if name in ("C1", "point-C1", "E", "point-E"):
                update(name.split("-")[-1], boxes[0], d, name.startswith("point"))
                if name in ("E", "point-E"):
                    extended = d
            if name in ("two", "point-two"):
                for l, x, row in zip(
                    ("L", "M"), halves, rows if len(rows) == 2 else [d, extended]
                ):
                    update(l, x, row, name == "point-two")
                two()
            if name != "direct":
                slope()
            yield dict(
                method="result",
                n=q,
                after=acc.copy(),
                details=dict(
                    A=strings(A),
                    I4=strings(I4),
                    floors={k: strings(v) for k, v in qfloor.items()},
                    c1={
                        l
                        + "."
                        + k: dict(
                            mid_q=mid_q[l, k],
                            gradient_q=gradient_q[l, k],
                            mid=strings(pts[l, k]),
                            terms=list(map(strings, terms[l, k])),
                            widths=strings(flags[l, k]),
                        )
                        for l, k in flags
                    },
                    halves=(
                        [["0", "1/2"], ["1/2", "1"]]
                        if name in ("two", "point-two")
                        else []
                    ),
                    reuse_E=len(rows) == 1 and name in ("two", "point-two"),
                ),
            )
            if verdict(acc):
                return acc
        if q == 6:
            actions = ["E"] + (["C1"] if a else []) + ["Q", "two"]
        elif nextq:
            tests = gate(q, b, before, acc, {})["tests"]
            near = tests["Hu"][3]
            old = any(x[3] and x[4] for k, x in tests.items() if root[3] or k != "Hu")
            last = depth == 24
            deep = root[3] == 0 and depth >= (12 if nextq == 14 else 18)
            Q = last or any(map(reached, qfloor.values())) or near or deep
            full = a > 0 and (last or (old and (root[3] > 0 or depth >= 6)))
            actions = (
                (["Q"] if Q else [])
                + ["point-" + t for t in active() if last or want(t)]
                + (["C1"] if full else [])
            )
            yield dict(
                method="gate",
                n=q,
                tests=tests,
                actions=actions,
                deep=deep,
                last=last,
                near=near,
                point_floor=[t for t in active() if want(t)],
            )
            if not actions:
                break
    return acc
