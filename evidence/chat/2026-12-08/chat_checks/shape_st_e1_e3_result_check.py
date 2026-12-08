"""chat audit of the shape s,t E1-E3 PC result (889b0f0). Exact rationals; python3 -I.
usage: shape_st_e1_e3_result_check.py OLD_RESULT_DIR NEW_RESULT_DIR E2_REFERENCE_RESULTS_DIR
Checks: completeness (stage 3 finite, ordered), E2 containment of the 110-digit references (88),
80/110 agreement < 1e-55, E2c parent boxes, comparison of final widths with the previous kernel,
widths by tile, and the E1 record."""
import json, sys, statistics
from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec = 130
O, N, R = sys.argv[1:4]
v = lambda x: F(int(x[0])) * F(2) ** x[1]
def load(d, f): return {r['id']: r for r in map(json.loads, open(f'{d}/{f}_stages.jsonl'))}
def fin(r): s = r['stages'][-1]['interval']; return v(s[0]), v(s[1])
bad = 0; counts = {}
new = {f: load(N, f) for f in ('E1', 'H', 'Haa', 'E2c')}; old = {f: load(O, f) for f in ('E1', 'H', 'Haa', 'E2c')}
for f, d in new.items():
    counts[f] = len(d); assert set(d) == set(old[f]), f
    for i, r in d.items():
        assert r['box'] == old[f][i]['box'], (f, i)
        assert [s['panels'] for s in r['stages']] == [128, 512, 2048], (f, i)
        prev = None
        for s in r['stages']:
            lo, hi = v(s['interval'][0]), v(s['interval'][1])
            if not lo <= hi: bad += 1
            if prev and not (prev[0] <= lo and hi <= prev[1]): bad += 1   # stages are intersected, so nested
            prev = (lo, hi)
print('cases', counts, 'total', sum(counts.values()), '| stage/ordering/nesting violations', bad)
def ref(k, i, dps):
    o = json.load(open(f'{R}/reference_{k}_{i}_{dps}.json'))
    if 'mpf_binary' in o: a, e = o['mpf_binary']; return F(int(a)) * F(2) ** e
    return F(Decimal(o['value']))
HAA = [11, 62, 60, 8, 53, 29, 42, 43]; ok = 0; agree = 0; marg = []; parent_ok = 0
items = [('H', i) for i in range(72)] + [('Haa', i) for i in HAA] + [('contact', i) for i in range(8)]
for k, i in items:
    b80, b110 = ref(k, i, 80), ref(k, i, 110); agree += abs(b80 - b110) < F(1, 10**55)
    f, key = {'H': ('H', 'V62_'), 'Haa': ('Haa', 'Haa_'), 'contact': ('E2c', 'E2c_point_')}[k]; lo, hi = fin(new[f][key + str(i)])
    g = lo <= b110 <= hi
    if k == 'contact':
        plo, phi = fin(new['E2c']['E2c_box_' + str(i // 2)]); p = plo <= b110 <= phi and plo <= phi; parent_ok += p; g = g and p
    ok += g; marg.append((float(min(b110 - lo, hi - b110) / (hi - lo)) if hi > lo else 0.0, key + str(i)))
marg.sort()
print('E2: 80/110 agree <1e-55:', agree, '/ 88 | 110-digit reference inside new final interval:', ok, '/ 88 | contact refs inside parent boxes:', parent_ok, '/ 8')
print('    smallest relative margins', [(round(m, 4), k) for m, k in marg[:4]])
rat = []
for f in ('H', 'Haa', 'E2c', 'E1'):
    for i, r in new[f].items():
        (a, b), (c, d) = fin(old[f][i]), fin(r)
        if b > a: rat.append((float((d - c) / (b - a)), f, i))
        assert max(a, c) <= min(b, d), ('old and new final intervals disjoint', f, i)
rs = sorted(x[0] for x in rat)
print('final width new/old over', len(rat), 'cases: min %.4f median %.4f max %.4f ; old and new intersect in all' % (rs[0], statistics.median(rs), rs[-1]))
A = [json.loads(l) for l in open(f'{N}/E3_ASTRA_ENDPOINTS.jsonl')]; assert len(A) == 92
tiles = [(0, 0), (1, 3), (2, 5), (3, 7)]
for t in range(4):
    rows = A[t * 18:(t + 1) * 18]; W = sorted(float(v(a['interval'][1]) - v(a['interval'][0])) for a in rows)
    print('  points tile', tiles[t], 'width min %.3g median %.3g max %.3g ; positive lower end %d/18' % (W[0], statistics.median(W), W[-1], sum(v(a['interval'][0]) > 0 for a in rows)))
bx = A[72:]; print('  20 boxes: positive lower end', sum(v(a['interval'][0]) > 0 for a in bx), '/20 ; negative upper end', sum(v(a['interval'][1]) < 0 for a in A), '/92')
Ao = [json.loads(l) for l in open(f'{O}/E3_ASTRA_ENDPOINTS.jsonl')]
print('  previous kernel: points positive', sum(v(a['interval'][0]) > 0 for a in Ao[:72]), '/72 ; boxes positive', sum(v(a['interval'][0]) > 0 for a in Ao[72:]), '/20')
for a, o in zip(bx, Ao[72:]):
    assert a['id'] == o['id']; print('   box', a['id'], 'new [%.4f, %.4f] w %.3g | old [%.4f, %.4f] w %.3g' % (float(v(a['interval'][0])), float(v(a['interval'][1])), float(v(a['interval'][1]) - v(a['interval'][0])), float(v(o['interval'][0])), float(v(o['interval'][1])), float(v(o['interval'][1]) - v(o['interval'][0]))))
for i, r in new['E1'].items():
    print('  E1', i, [(s['panels'], '%.3g' % float(v(s['interval'][1]) - v(s['interval'][0]))) for s in r['stages']], '| old', [('%.3g' % float(v(s['interval'][1]) - v(s['interval'][0]))) for s in old['E1'][i]['stages']])
