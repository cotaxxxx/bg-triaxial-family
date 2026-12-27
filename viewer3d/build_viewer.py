"""Build the linked 3D ellipsoid viewer (one self-contained HTML file).  Deterministic, standard library only.

Usage:  python3 -I build_viewer.py MAP_JSONL_GZ STRIPS_EXACT_JSON TEMPLATE_HTML OUT_HTML OUT_CHECKS_JSON

Inputs (cotaxxxx/bg-triaxial-family), SHA-256 checked before anything is written:
  map.jsonl.gz       sign ledger of A_y, T_y, A_x, T_x: commit 197bd7d, evidence/astra/2026-12-09/PROPOSITION_A_BUNDLE_V2/inputs/
  strips_exact.json  certified strips of the four curves in chain order: commit b79b8e4, viewer/data/

The numbers, axes and types on the screen come from the "sign" boxes of the ledger and the theorems of Paper III.
Boxes are stored as integers in units of 2^-14, so the lookup in the page is exact (no rounding).
"""
import gzip, hashlib, json, re, sys
from fractions import Fraction as F

MAP_SHA = "546966a596c773799f7f04447772ae62c8a1561c2af13e854ffd8e1dd85974bc"
STRIPS_SHA = "3e9626cd893202921b5300a40793ac953574781ff1e87d018a2e674b240a6d50"
MAP_COMMIT = "197bd7d34b270e788cf435500c47fe96e0112f7d"
STRIPS_COMMIT = "b79b8e4b2efecd1327baa2d674e970f889d385a8"
Q = ("Z1", "D1", "Z2", "D2")                      # signs of A_y, T_y, A_x, T_x
UNIT = 1 << 14
D = (F(5, 16), F(1), F(1), F(6))
MARKS = dict(co="0.40795886", bo="0.64354577", bp="2.06538229", cp="4.72438340")   # Paper I, reference decimals

src_map, src_strips, template, out_html, out_checks = sys.argv[1:6]
sha = lambda b: hashlib.sha256(b).hexdigest()
raw, strips_raw = open(src_map, "rb").read(), open(src_strips, "rb").read()
assert sha(raw) == MAP_SHA, "map.jsonl.gz is not the fixed input"
assert sha(strips_raw) == STRIPS_SHA, "strips_exact.json is not the fixed input"


def dy(s):
    n, e = s.split("@"); return F(int(n))*F(2)**int(e)


def unit(v):
    w = v*UNIT; assert w.denominator == 1; return int(w)


sign, kinds = {q: [] for q in Q}, {}
for no, line in enumerate(gzip.decompress(raw).decode().splitlines(), 1):
    r = json.loads(line); kinds[r[1] + "." + r[3]] = kinds.get(r[1] + "." + r[3], 0) + 1
    if r[3] != "sign": continue                   # strips ("curve", "extended") carry no sign: a shape only there is "near a boundary"
    b = [dy(s) for s in r[2]]; assert r[4] in (1, -1)
    if b[0] <= D[1] and b[1] >= D[0] and b[2] <= D[3] and b[3] >= D[2]: sign[r[1]].append([unit(v) for v in b] + [r[4], no])

checks = dict(ledger_rows=kinds, sign_boxes_meeting_D={q: len(sign[q]) for q in Q})
# closed sign boxes of opposite sign never meet
clash = {}
for q in Q:
    P, M = [b for b in sign[q] if b[4] > 0], [b for b in sign[q] if b[4] < 0]
    clash[q] = sum(a[0] <= b[1] and b[0] <= a[1] and a[2] <= b[3] and b[2] <= a[3] for a in P for b in M)
checks["opposite_sign_boxes_that_meet"] = clash
assert not any(clash.values())

S = json.loads(strips_raw); line, arcs = {}, {}
ends = dict(Z1=[(F(MARKS["co"]), F(1)), (F(1), F(MARKS["cp"]))], D1=[(F(MARKS["bo"]), F(1)), (F(1), F(MARKS["bp"]))],
            Z2=[None, (F(1), F(MARKS["cp"]))], D2=[None, (F(1), F(MARKS["bp"]))])
for q in Q:
    B = [[F(v) for v in s["box"]] for s in S[q]]
    mid = [((b[0] + b[1])/2, (b[2] + b[3])/2) for b in B]
    line[q] = [p for p in [ends[q][0]] + mid + [ends[q][1]] if p]
    arcs[q] = [[round(float(a), 6), round(float(b), 6)] for a, b in line[q]]
# every strip is where the ledger gives no sign, or the sign changes across it: the centre lies in no sign box
checks["strip_centres_inside_a_sign_box"] = {q: sum(any(b[0] <= p[0]*UNIT <= b[1] and b[2] <= p[1]*UNIT <= b[3] for b in sign[q]) for p in line[q][1:-1]) for q in Q}
cross = [[float(F(v)) for v in S["crossing"][k]] for k in ("y", "z")]

data = dict(
    # box: [y0, width, z0, height, sign * line number in the decompressed ledger], unit 2^-14
    ledger={q: [v for b in sorted(sign[q], key=lambda b: b[5]) for v in (b[0], b[1] - b[0], b[2], b[3] - b[2], b[4]*b[5])] for q in Q},
    arcs=arcs, marks={k: float(v) for k, v in MARKS.items()}, cross=[sum(c)/2 for c in cross],
    flow=None,                                    # stage 2 (Paper IV): see README, "flow layer"
    meta=dict(repo="cotaxxxx/bg-triaxial-family", map_commit=MAP_COMMIT, map_sha256=MAP_SHA, strips_commit=STRIPS_COMMIT, strips_sha256=STRIPS_SHA))
html = open(template, encoding="utf-8").read(); assert html.count("__DATA__") == 1
html = html.replace("__DATA__", json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False))
checks["external_references_in_html"] = re.findall(r"""(?:src|href)\s*=\s*["'](?:https?:)?//[^"']+|url\(\s*["']?https?:|@import|<link\b|<script[^>]*\bsrc=|fetch\(|XMLHttpRequest|WebSocket|importScripts|new Image|<img\b|<iframe\b""", html)
blob = html.encode("utf-8"); open(out_html, "wb").write(blob)
checks["html_bytes"], checks["html_sha256"] = len(blob), sha(blob)
json.dump(checks, open(out_checks, "w"), sort_keys=True, indent=1); print(json.dumps(checks, sort_keys=True, indent=1))
