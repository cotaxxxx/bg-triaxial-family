"""Compare the page's answers with (1) the expected answers from the curves and the table of Paper III, (2) the ledger read again with exact rationals,
(3) double-precision signs and positions.  Usage: python3 -I compare.py CASES.json PAGE_ANSWERS.json MAP_JSONL_GZ STRIPS_JSON UNCERTIFIED_TABLE OUT.json"""
import gzip, importlib.util, json, math, os, sys
from collections import Counter
from fractions import Fraction as F
cases, ans = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); out = {}
argv = sys.argv; sys.argv = ["", argv[4], os.devnull]
spec = importlib.util.spec_from_file_location("mc", os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_cases.py")); mc = importlib.util.module_from_spec(spec); spec.loader.exec_module(mc); sys.argv = argv
JA = {5: "停留点は5個。中心と、短い軸の上の一対と、中間の軸の上の一対。", (1, 0): "停留点は3個。中心と、短い軸の上の一対。", (0, 1): "停留点は3個。中心と、中間の軸の上の一対。", 1: "停留点は1個。中心だけ。", "circle": "停留点は、中心と、赤道の面の円一つ。円の上の点はすべて停留点。"}
CJ = {"min": "中心は極小", "i1": "中心は指数1の鞍点", "i2": "中心は指数2の鞍点"}; CE = {"min": "The centre is a minimum", "i1": "The centre is a saddle of index 1", "i2": "The centre is a saddle of index 2"}


def judge(a, e):                                  # e = (Ny, Nx, N, centre) or None where the curve's own strip contains the shape
    if a["status"] == "edge": return "near a boundary" if "境目の近く" == a["big_ja"] and "個。" not in a["ja"][0] else "WRONG"
    if a["status"] != "ok": return "WRONG"
    if e is None: return "answered inside a strip"
    ny, nx, n, c = e; circle = a["y"] == 1 and ny and nx; key = "circle" if circle else n if n != 3 else (ny, nx)
    ok = a["Ny"] == ny and a["Nx"] == nx and a["N"] == ("circle" if circle else n) and a["centre"] == c and a["ja"][0] == JA[key] and a["ja"][1].startswith(CJ[c]) and a["en"][1].startswith(CE[c])
    ok = ok and a["big_ja"] == ("中心と円" if circle else str(n)) and (circle or str(n) in a["en"][0]) and (circle or (("短い軸の対は指数1" in a["ja"][1]) == bool(ny) and ("中間の軸の対は指数2" in a["ja"][1]) == bool(nx)))
    return "right" if ok else "WRONG"


tab, wrong = {}, []
for c, a in zip(cases, ans["cases"]):
    r = judge(a, None if c["N"] is None else (c["Ny"], c["Nx"], c["N"], c["centre"])); g = c["group"] + (" / " + c["region"] if c["group"] == "region" else ""); tab.setdefault(g, Counter())[r] += 1
    if r == "WRONG" or ("must" in c and a["N"] != c["must"]): wrong.append([c, a])
out["shapes"] = {k: dict(v) for k, v in tab.items()}; out["rows_of_paper_III"] = [[c["y"], c["z"], a["N"], [abs(a["row"][k]) for k in ("Ay", "Ty", "Ax", "Tx")]] for c, a in zip(cases, ans["cases"]) if c["group"] == "row of Paper III"]
ft, runs = {}, {}
for a in ans["frames"]:
    s = mc.signs(a["y"], a["z"]); e = mc.TABLE.get(tuple(s[q] for q in mc.Q)); r = judge(a, e and e[1:]); ft.setdefault(a["path"], Counter())[r] += 1
    v = "edge" if a["status"] == "edge" else a["N"]; L = runs.setdefault(a["path"], [])
    if not L or L[-1][0] != v: L.append([v, 0])
    L[-1][1] += 1
    if r == "WRONG": wrong.append(a)
out["path_frames"] = {k: dict(v) for k, v in ft.items()}; out["path_sequences"] = runs; out["wrong"] = len(wrong); out["wrong_examples"] = wrong[:5]
# (2) the ledger again, exact rationals, independent of the page's lookup
dy = lambda s: F(int(s.split("@")[0]))*F(2)**int(s.split("@")[1]); B = {q: [] for q in mc.Q}
for no, l in enumerate(gzip.open(argv[3], "rt"), 1):
    r = json.loads(l)
    if r[3] == "sign": B[r[1]].append([float(dy(s)) for s in r[2]] + [r[4], no])          # coordinates have at most 17 bits: exact as float
bad = n = 0; near = Counter()
for a in ans["cases"] + ans["frames"]:
    for q, k in zip(mc.Q, ("Ay", "Ty", "Ax", "Tx")):
        hit = {b[4]*b[5] for b in B[q] if b[0] <= a["y"] <= b[1] and b[2] <= a["z"] <= b[3]}; n += 1; bad += (a["row"][k] not in hit) if hit else a["row"][k] != 0
out["ledger_lookups"] = dict(compared=n, different=bad)
# (3) double precision against the ledger, grid of D
mis, unread = [], Counter()
for g in ans["grid"]:
    for k in range(4):
        if g[2+k] == 0: unread[mc.Q[k]] += 1
        elif (g[6+k] > 0) != (g[2+k] > 0): mis.append([mc.Q[k], g[0], g[1], g[2+k], g[6+k]])
out["grid"] = dict(shapes=len(ans["grid"]), signs_not_read=dict(unread), numerical_sign_differs_from_ledger=mis[:50], number_of_differences=len(mis))
fl = [a for a in ans["cases"] + ans["frames"] if any(a[p] and a[p].get("flag") for p in ("py", "px"))]; out["positions_not_found"] = [[a["y"], a["z"], a["py"], a["px"]] for a in fl[:20]]; out["number_of_positions_not_found"] = len(fl)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
json.dump(out, open(argv[6], "w"), indent=1, ensure_ascii=False); print(json.dumps({k: v for k, v in out.items() if k != "path_sequences"}, indent=1, ensure_ascii=False)); print(runs)
