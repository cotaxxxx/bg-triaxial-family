"""Interpolation polynomial of the dyadic node centres, and the sign tree of section 3.3.

Coefficients are integers over UNIT.  Everything lost in the conversion is collected in `loss` (also over UNIT) and is part
of every enclosure.  No coefficient is dropped."""

from functools import lru_cache
from flint import arb, arb_mat, fmpq, ctx
from config import F, SIZE, LINE, DEPTH, BOXES, EPS, UNIT, OFF, need

PREC = 160


def q(x):
    x = F(x)
    return arb(fmpq(x.numerator, x.denominator))


def cosines(n):
    """Row k: the functional 'k-th Chebyshev coefficient' on values at cos((2i+1) pi/(2n))."""
    return arb_mat(
        [[arb.cos_pi_fmpq(fmpq(k * (2 * i + 1), 2 * n)) * (2 if k else 1) / n for i in range(n)] for k in range(n)]
    )


def coefficients(mids):
    """mids[i][j][k] over UNIT; transform in the order t, s, c."""
    ctx.prec = PREC
    a, b, c = SIZE
    X = arb_mat([[arb(v) for v in row] for plane in mids for row in plane])  # (ab) x c
    X = (X * cosines(c).transpose()).tolist()
    M = cosines(b)
    X = [M * arb_mat(X[b * i : b * i + b]) for i in range(a)]
    X = (cosines(a) * arb_mat([[v for row in m.tolist() for v in row] for m in X])).tolist()
    out, loss = [], arb(0)
    for row in X:
        for v in row:
            n = int((v.mid() + arb(0.5)).floor().unique_fmpz())
            out.append(n)
            loss += abs(v - n).upper()
    return dict(size=list(SIZE), coef=out, loss=int(loss.upper().ceil().unique_fmpz()))


@lru_cache(1 << 14)
def basis(n, lo, hi):
    """Enclosures of T_0..T_(n-1) on [lo, hi] inside [-1, 1]: end values and every interior extremum."""
    x, y = q(lo), q(hi)
    s, t = x.acos(), y.acos()
    out = [arb(1)]
    for k in range(1, n):
        v = (k * s).cos().union((k * t).cos())
        for m in range(1, k):
            e = arb.cos_pi_fmpq(fmpq(m, k))
            if not (e < x or e > y):
                v = v.union(arb(-1 if m % 2 else 1))
        out.append(v.intersection(arb(0, 1)))
    return out


class Poly:
    def __init__(s, table):
        need(table["size"] == list(SIZE) and len(table["coef"]) == SIZE[0] * SIZE[1] * SIZE[2], "table size")
        ctx.prec = PREC
        a, b, c = SIZE
        v = [arb(x) for x in table["coef"]]
        s.rows = arb_mat([v[c * i : c * i + c] for i in range(a * b)])
        s.loss = table["loss"]

    def contract(s, factors):
        """Sum of products, contracted in the order t, s, c."""
        a, b, c = SIZE
        fc, fs, ft = factors
        v = [r[0] for r in (s.rows * arb_mat([[x] for x in ft])).tolist()]
        v = [r[0] for r in (arb_mat([v[b * i : b * i + b] for i in range(a)]) * arb_mat([[x] for x in fs])).tolist()]
        return sum(x * y for x, y in zip(v, fc))

    def range(s, box):
        ctx.prec = PREC
        v = s.contract([basis(n, *b) for n, b in zip(SIZE, box)])
        return int(v.lower().floor().unique_fmpz()) - s.loss, int(v.upper().ceil().unique_fmpz()) + s.loss

    def at(s, point):
        """Enclosure at a point outside the table (group, y, z, c)."""
        ctx.prec = PREC
        _, y, z, c = point
        xs = q(c), -2 * q(y).log() / q(F(16, 5)).log() - 1, 2 * q(z).log() / arb(6).log() - 1
        v = s.contract([[x.chebyshev_t(k) for k in range(n)] for n, x in zip(SIZE, xs)])
        return int(v.lower().floor().unique_fmpz()) - s.loss, int(v.upper().ceil().unique_fmpz()) + s.loss


def split(box, depth):
    d = depth % 3
    m = (box[d][0] + box[d][1]) / 2
    return [box[:d] + ((x, y),) + box[d + 1 :] for x, y in ((box[d][0], m), (m, box[d][1]))]


ROOT = ((F(-1), F(1)),) * 3


def tree(poly, tick=lambda: None, cap=BOXES):
    """Depth first, lower child first.  Rows [path, lower, upper, status].

    PASS: upper < -1/128.  ABOVE: even lower - eps is >= 0, i.e. the lemma would be false there (reported, never hidden).
    OPEN: a limit was reached.  SPLIT: both children follow."""
    line, eps = LINE * UNIT, EPS * UNIT
    todo, rows, made = [("", ROOT)], [], 1
    while todo:
        tick()
        path, box = todo.pop()
        lo, hi = poly.range(box)
        if hi < line:
            state = "PASS"
        elif lo - eps >= 0:
            state = "ABOVE"
        elif len(path) == DEPTH or made + 2 > cap:
            state = "OPEN"
        else:
            state = "SPLIT"
            made += 2
            a, b = split(box, len(path))
            todo += [(path + "1", b), (path + "0", a)]
        rows.append([path, lo, hi, state])
    return rows


def off_table(poly, records):
    """Direct intervals of the 12 points against the polynomial widened by eps."""
    eps = -((-EPS * UNIT).__floor__())
    out = []
    for p, rec in zip(OFF, records):
        lo, hi = poly.at(p)
        lo, hi = lo - eps, hi + eps
        out.append([list(p), lo, hi, all(max(lo, r["lo"]) <= min(hi, r["hi"]) for r in rec)])
    return out
