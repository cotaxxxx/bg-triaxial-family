"""chat の監査用：曲率の積分 K_s・K_t（kernel の which=5,6）と、検証済みの H の経路の突き合わせ。

DIAGNOSTIC_ONLY / NOT_EVIDENCE。E1〜E3 と同じ機会に、研究 PC で Astra の束の build/kernel を使って流す。
E2 の点は形の幅が零なので K を通らない。そこで K の式 (8)(9) の実装を、別の経路で確かめる。

各点 m＝(s, t, q1, q2, a) と方向 σ について、刻み d で
  二階差分  Δ = h(σ−d) + h(σ+d) − 2 h(σ)  （h は which=−1, a_order=2 の H。既存の経路）
を取る。h が C⁴ なら次の二つが成り立つ。
  (R) 厳密：Δ / d² ∈ K_σ([σ−d, σ+d] × {m})        … 区間が交わること（包含の必要条件）
  (D) 診断：Δ / d² と K_σ({m}) の差は d²·h⁗/12 程度 … 符号の誤りや係数の誤りを検出する
(R) が交わらなければ FAIL（K か H のどちらかが包含を壊している）。
(D) は許容差 TOL を超えたら FLAG（数学の判定ではなく、Judge と chat への報告）。

使い方：python3 -I curvature_consistency.py <build/kernel のパス> [並列数]
"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F

D = F(1, 8)      # 刻み（固定。結果を見て変えない）
TOL = F(1, 20)   # (D) の許容差（固定）
# 形：E4 の四つのタイルの中心。位置：E4 で共通のセル (27,7,0) の中心。
TILES = [(0, 0), (1, 3), (2, 5), (3, 7)]
POS = (F(27, 32) + F(1, 64), F(7, 32) + F(1, 64), F(1, 64))


def tile_centre(i, j):
    return 1 + F(11, 20) * i + F(11, 40), 1 + F(5, 8) * j + F(5, 16)


def run(kernel, which, box):
    args = [kernel, "0", "2", str(which)] + [str(x) for lo_hi in box for x in lo_hi]
    out = subprocess.run(args, capture_output=True, text=True, timeout=3600, check=True).stdout
    row = [json.loads(l) for l in out.splitlines() if l.startswith("{")][-1]
    if row["panels"] != 2048:
        raise RuntimeError("stage 3 not reached")
    return tuple(F(int(m)) * F(2) ** e for m, e in row["interval"])


def main():
    kernel = sys.argv[1]
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    jobs = {}
    for (i, j) in TILES:
        s, t = tile_centre(i, j)
        pos = tuple((x, x) for x in POS)
        for k, sig in ((0, "s"), (1, "t")):
            c = (s, t)
            def shape(v, w=None):
                lo_hi = [(c[0], c[0]), (c[1], c[1])]
                lo_hi[k] = (v, v if w is None else w)
                return tuple(lo_hi) + pos
            key = (i, j, sig)
            jobs[key + ("h-",)] = (-1, shape(c[k] - D))
            jobs[key + ("h0",)] = (-1, shape(c[k]))
            jobs[key + ("h+",)] = (-1, shape(c[k] + D))
            jobs[key + ("Kpt",)] = (5 + k, shape(c[k]))
            jobs[key + ("KS",)] = (5 + k, shape(c[k] - D, c[k] + D))
    with ThreadPoolExecutor(workers) as ex:
        res = dict(zip(jobs, ex.map(lambda a: run(kernel, *a), jobs.values())))
    fail = flag = 0
    for (i, j) in TILES:
        for sig in ("s", "t"):
            g = lambda n: res[(i, j, sig, n)]
            hm, h0, hp = g("h-"), g("h0"), g("h+")
            q = ((hm[0] + hp[0] - 2 * h0[1]) / D**2, (hm[1] + hp[1] - 2 * h0[0]) / D**2)
            ks, kp = g("KS"), g("Kpt")
            r_ok = max(q[0], ks[0]) <= min(q[1], ks[1])
            gap = max(F(0), kp[0] - q[1], q[0] - kp[1])
            d_ok = gap <= TOL
            fail += not r_ok
            flag += not d_ok
            print(f"tile ({i},{j}) {sig}: Δ/d² [{float(q[0]):.5f}, {float(q[1]):.5f}]  "
                  f"K(m) [{float(kp[0]):.5f}, {float(kp[1]):.5f}]  K(S) [{float(ks[0]):.4g}, {float(ks[1]):.4g}]  "
                  f"(R) {'PASS' if r_ok else 'FAIL'}  (D) {'ok' if d_ok else 'FLAG'} gap {float(gap):.2e}")
    print(f"SUMMARY: (R) FAIL {fail} / 8, (D) FLAG {flag} / 8  [DIAGNOSTIC_ONLY]")
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
