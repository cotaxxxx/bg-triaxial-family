"""Test shapes and the expected answer, WITHOUT using the sign boxes of the ledger.
Expected region: position relative to the four curves (certified strips in chain order), then the table of Paper III, Section 3.
A quantity is None where the shape lies inside a strip of its curve (the curve passes through that box).
Usage: python3 -I make_cases.py STRIPS_EXACT_JSON OUT.json"""
import json, math, random, sys
from fractions import Fraction as F
S = json.load(open(sys.argv[1])); Q = ("Z1", "D1", "Z2", "D2")
box = {q: [[F(v) for v in s["box"]] for s in S[q]] for q in Q}
END = dict(Z1=[(.40795886, 1), (1, 4.72438340)], D1=[(.64354577, 1), (1, 2.06538229)], Z2=[None, (1, 4.72438340)], D2=[None, (1, 2.06538229)])
line = {q: [p for p in [END[q][0]] + [(float(b[0] + b[1])/2, float(b[2] + b[3])/2) for b in box[q]] + [END[q][1]] if p] for q in Q}


def at(q, u, k):                                  # the other coordinate on the drawn curve where coordinate k is u
    for a, b in zip(line[q], line[q][1:]):
        if min(a[k], b[k]) <= u <= max(a[k], b[k]) and a[k] != b[k]: return a[1-k] + (u - a[k])*(b[1-k] - a[1-k])/(b[k] - a[k])
    return None


def signs(y, z):
    s = {}
    for q in Q:
        if any(b[0] <= F(y) <= b[1] and b[2] <= F(z) <= b[3] for b in box[q]): s[q] = None; continue
        if q in ("Z1", "D1"): c = at(q, z, 1); s[q] = -1 if c is None else (1 if y > c else -1)      # to the right: A_y, T_y > 0; above c_p, b_p: negative
        else: c = at(q, y, 0); s[q] = 1 if z < c else -1                                             # below: A_x, T_x > 0
    return s


TABLE = {(1, 1, 1, 1): ("lower right", 0, 0, 1, "min"), (1, -1, 1, 1): ("bottom", 1, 0, 3, "min"), (-1, -1, 1, 1): ("lower left", 0, 0, 1, "i1"),
         (1, -1, 1, -1): ("right", 1, 1, 5, "min"), (-1, -1, 1, -1): ("left", 0, 1, 3, "i1"), (-1, -1, -1, -1): ("top", 0, 0, 1, "i2")}
cases = []


def add(group, y, z, **k):
    s = signs(y, z); t = tuple(s[q] for q in Q); e = TABLE.get(t); assert None in t or e, (group, y, z, t)
    cases.append(dict(group=group, y=y, z=z, signs=s, region=e and e[0], Ny=e and e[1], Nx=e and e[2], N=e and e[3], centre=e and e[4], **k))


rnd = random.Random(20261228); got = {v[0]: 0 for v in TABLE.values()}
while min(got.values()) < 60:
    y, z = rnd.uniform(5/16, .9999), rnd.uniform(1.0001, 6); s = signs(y, z); t = tuple(s[q] for q in Q)
    if None in t or got[TABLE[t][0]] >= 60: continue
    got[TABLE[t][0]] += 1; add("region", y, z)
for q in Q:
    P = [p for p in line[q][1:-1] if p[0] >= 5/16]
    for i in range(30):
        y, z = P[i*(len(P) - 1)//29]
        for d in (.002, .01, .03):
            for sg in (1, -1):
                u, v = (y + sg*d, z) if q in ("Z1", "D1") else (y, z + sg*8*d)
                if 5/16 <= u <= 1 and 1 <= v <= 6: add("side of " + q, u, v)
for i in range(201):
    t = i/200; add("edge z=1", 5/16 + 11/16*t, 1.0); add("edge y=1", 1.0, 1 + 5*t); add("edge y=5/16", 5/16, 1 + 5*t); add("edge z=6", 5/16 + 11/16*t, 6.0)
for y in (5/16, 1.0):
    for z in (1.0, 6.0): add("corner", y, z)
for y, n in ((.9, 5), (.63, 3), (.5, 1), (.32, 3)): add("row of Paper III", y, 2.31, must=n)
json.dump(cases, open(sys.argv[2], "w")); print(len(cases), got)
