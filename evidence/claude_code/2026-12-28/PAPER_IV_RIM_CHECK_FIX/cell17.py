"""The one record that stopped the frozen checker: comparison route, node (16,7,10), cell 17, psi direction.
Only the certification of this single cell is repeated; no integral.   python3 -B cell17.py BUNDLE_DIR OUT"""

import sys

sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
import json
from fractions import Fraction as F
from pathlib import Path
from flint import arb, acb, fmpq, ctx
import compare
import check_fixed as C

OUT = Path(sys.argv[2])
row = C.ticket(OUT, json.loads((OUT / "identity.json").read_text())["bundle"], "comp", 7, 10)[16]
assert row["point"] == ["node", 16, 7, 10]
leaf = next(c for c in row["cells"] if c[0] == "17")
print("ticket  :", leaf[:4])
ctx.prec = 80
S = compare.Shape(("node", 16, 7, 10))
h = F(1, 18)
cell = compare.Cell("17", 3 * h, h, 17 * h, h)  # 17 = 9*1 + 8: psi in [1,2]/9 of pi/2, phi in [8,9]/9 of pi
again = [compare.majorant(S, *cell.complex(d)) for d in (0, 1)]
same = [[compare.compact(v[0], 1), [compare.compact(x, -1) for x in v[1]]] for v in again]
print("repeated:", same)
assert [s[0] for s in same] == leaf[2] and [s[1] for s in same] == leaf[3]
g = again[0][1][2]
print("Re g lower end before rounding:", g.str(20, radius=False), "| above -1/2 by", (g + arb(1) / 2).str(6, radius=False), "| one step of the record: 2^-17 =", 2.0**-17)
assert g > -arb(1) / 2

# How low does Re g really get on this rectangle?  Our own subdivision of the same complex rectangle.
ctx.prec = 128
S = compare.Shape(("node", 16, 7, 10))
pi, q = arb.pi(), lambda x: arb(fmpq(x.numerator, x.denominator))


def real_g(psi, phi):
    sn, cs, s2, c2, sf, cf = psi.sin(), psi.cos(), (2 * psi).sin(), (2 * psi).cos(), phi.sin(), phi.cos()
    A, B, _ = compare.abm(S, (c2, s2 * cf), (-sn, cs * cf), s2 * sf, cs * sf)
    return (sn / (acb(A).sqrt() * acb(B).sqrt())).real


n, low, high = 24, None, None
for i in range(n):
    for j in range(n):
        for k in range(8):
            x, y, z = (F(2 * i + 1 - n, n) * F(5, 4), F(5, 4) / n), (F(2 * j + 1 - n, n) * F(3, 4), F(3, 4) / n), (F(2 * k + 1 - 8, 8), F(1, 8))
            part = lambda c, u, unit: (q(c + h * u[0]) + arb(0, q(h * u[1]).upper())) * unit
            v = real_g(acb(part(3 * h, x, pi / 2), part(F(0), y, pi / 2)), part(17 * h, z, pi))
            assert v.is_finite()
            low = v.lower() if low is None or v.lower() < low else low
            m = real_g(acb(q(3 * h + h * x[0]) * pi / 2, q(h * y[0]) * pi / 2), q(17 * h + h * z[0]) * pi)
            high = m.upper() if high is None or m.upper() < high else high
print("on the whole rectangle, %d pieces: Re g >= %s; smallest value at the piece centres %s" % (n * n * 8, low.str(6, radius=False), high.str(6, radius=False)))
assert low > -arb(1) / 2
