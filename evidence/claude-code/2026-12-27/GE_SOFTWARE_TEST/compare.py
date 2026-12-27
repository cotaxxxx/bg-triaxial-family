"""本計算が終わった後にだけ使う照合。既知の値は依頼書（監査の求積、第1論文と一致）のもの。"""
import json
from fractions import Fraction as F
from pathlib import Path

KNOWN = {"ax": ("c_o", "0.40795886030"), "eq": ("c_p", "4.72438340")}
here = Path(__file__).resolve().parent
for case, (name, text) in KNOWN.items():
    r = json.loads((here / f"result_{case}.json").read_text())
    half = F(1, 2 * 10 ** len(text.split(".")[1]))
    for w in r["roots"]:
        lo, hi = map(F, w["exact"])
        ok = lo <= F(text) + half and F(text) - half <= hi
        print(name, w["decimal"], "width %.1e" % w["width"], "known", text, "±", float(half),
              "AGREE" if ok else "DISAGREE")
