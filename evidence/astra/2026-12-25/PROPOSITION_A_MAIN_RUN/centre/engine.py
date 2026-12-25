"""Shape ledger. The unit of coverage is a complete three-dimensional shape slab."""

import time, resource
from plan import shape, dims, errors, indices, F, require
import polynomial as p


def cpu():
    return sum(
        u.ru_utime + u.ru_stime
        for u in (
            resource.getrusage(resource.RUSAGE_SELF),
            resource.getrusage(resource.RUSAGE_CHILDREN),
        )
    )


def record_shape(x, source, emit, watch, timeout, identity):
    start = time.monotonic()
    sz = dims(x)
    rows = []
    stack = [("", shape(x), None, None)]
    counts = {"SPLIT": 0, "UNRESOLVED": 0, "COVERED": 0, "COUNTEREXAMPLE_CANDIDATE": 0}
    fallback = 0
    flags = []
    times = {}
    cpu0 = cpu()
    costs = {}
    stage = "integrals"
    tic = start
    emit(
        dict(
            type="begin",
            shape=x,
            identity=identity,
            box=list(map(str, shape(x))),
            dims=sz,
            scale=p.UNIT,
            grade="DIAGNOSTIC_ONLY",
        )
    )
    try:
        with source as request:
            for idx in indices(x):
                watch()
                row = request(idx)
                watch()
                require(
                    row["index"] == list(idx)
                    and row["complete"]
                    and row["q"] == 16
                    and F(row["radius"][0]) > 0,
                    "invalid receipt",
                )
                require(F(row["value"][0]) <= F(row["value"][1]), "empty value")
                emit(dict(type="node", shape=x, row=row))
                rows.append(row)
                fallback += row["fallback_panels"]
                if F(row["value"][0]) >= 0:
                    flags.append(idx)
                    raise timeout
        times[stage] = time.monotonic() - tic
        costs[stage] = cpu() - cpu0
        cpu0 = cpu()
        stage = "interpolation"
        tic = time.monotonic()
        watch()
        poly, eps, delta = p.interpolate(x, rows, watch)
        watch()
        emit(
            dict(
                type="coefficients",
                shape=x,
                values=poly,
                errors=list(map(str, errors(x))),
                delta=str(delta),
                epsilon=str(eps),
            )
        )
        times[stage] = time.monotonic() - tic
        costs[stage] = cpu() - cpu0
        cpu0 = cpu()
        stage = "U"
        tic = time.monotonic()
        root = p.convert(poly, sz, watch)
        watch()
        emit(dict(type="U", shape=x, values=root))
        times[stage] = time.monotonic() - tic
        costs[stage] = cpu() - cpu0
        cpu0 = cpu()
        stage = "tree"
        tic = time.monotonic()
        while stack:
            watch()
            path, box, parent, old = stack[-1]
            depth = len(path)
            co = (
                root
                if not path
                else p.restrict(
                    parent, sz, (depth - 1) % 2, 1 if path[-1] == "1" else -1, watch
                )
            )
            bounds, d = p.enclosure(co, eps, old)
            status = p.classify(bounds, depth)
            watch()
            emit(
                dict(
                    type="box",
                    path=path,
                    source=path[:-1] if path else "U",
                    box=list(map(str, box)),
                    values=co if path else None,
                    tail=str(d),
                    U=list(map(str, bounds)),
                    status=status,
                )
            )
            stack.pop()
            counts[status] += 1
            if status == "SPLIT":
                for bit, side in [("1", 1), ("0", -1)]:
                    stack.append(
                        (path + bit, p.split(box, depth % 2, side), co, bounds)
                    )
            elif status == "COUNTEREXAMPLE_CANDIDATE":
                break
        watch()
        state = (
            "COUNTEREXAMPLE_CANDIDATE"
            if counts["COUNTEREXAMPLE_CANDIDATE"]
            else "UNRESOLVED" if counts["UNRESOLVED"] else "COVERED"
        )
    except timeout:
        state = "COUNTEREXAMPLE_CANDIDATE" if flags or counts["COUNTEREXAMPLE_CANDIDATE"] else "BUDGET"
    times[stage] = time.monotonic() - tic
    costs[stage] = cpu() - cpu0
    result = dict(
        cpu_by_stage=costs,
        type="end",
        shape=x,
        state=state,
        parents=[[*x, k] for k in range(4)] if state == "COVERED" else [],
        stage=stage,
        wall=times,
        nodes=len(rows),
        counts=counts,
        fallback_panels=fallback,
        delta_max=str(max((F(r["delta"]) for r in rows), default=F(0))),
        fourth_candidates=flags,
        frontier=[v[0] for v in reversed(stack)],
    )
    emit(result)
    return result
