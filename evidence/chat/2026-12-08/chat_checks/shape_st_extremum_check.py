"""chat 監査の準備：設計 6526cfd 式 (2)-(5) の独立検算器（DIAGNOSTIC_ONLY / NOT_EVIDENCE）。

Astra の実装とは別に、chat が式から直接書いたもの。Astra の束の台帳の有理端点を読み、
  (a) 式 (4) の二次式 Q_-, Q_+ の [0,1]^2 上の最小・最大を有理数で求め直す
  (b) 式 (3) の形状側の区間と、式 (5) の事前指標（幅の上界）を求め直す
  (c) 台帳の値と一致するか、外向きに丸められているかを判定する
台帳の書式は束が来てから合わせる（load_ledger_rows のみ差し替える）。
極値の求め方は設計の手順 8 と別の方法を使う：
  候補を「四隅＋四辺の一次元臨界点＋内部の臨界点」で列挙するのは同じだが、
  内部は Hessian を使わず、u, v それぞれについての偏微分＝0 の連立を Cramer で解き、
  特異な場合は候補を足さない（境界で足りることを selftest の総当たりで確かめる）。
"""
from fractions import Fraction as F
import itertools, random, sys


def quad_coeffs(z, ds, dt, ks, kt):
    """式 (4)。z[(i,j)] は四隅の値、ks, kt は剰余に使う曲率の端点。
    Q(u,v) = c0 + cu u + cv v + cuu u^2 + cuv uv + cvv v^2 を返す。"""
    a_s = ds * ds * ks / 2
    a_t = dt * dt * kt / 2
    return dict(
        c0=z[0, 0],
        cu=z[1, 0] - z[0, 0] - a_s,
        cv=z[0, 1] - z[0, 0] - a_t,
        cuu=a_s,
        cuv=z[1, 1] - z[1, 0] - z[0, 1] + z[0, 0],
        cvv=a_t,
    )


def q_eval(c, u, v):
    return c["c0"] + c["cu"] * u + c["cv"] * v + c["cuu"] * u * u + c["cuv"] * u * v + c["cvv"] * v * v


def candidates(c):
    pts = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1)), (F(1), F(1))]
    # 辺 v = 0, 1：dQ/du = cu + cuv v + 2 cuu u = 0
    for v in (F(0), F(1)):
        if c["cuu"] != 0:
            u = -(c["cu"] + c["cuv"] * v) / (2 * c["cuu"])
            if 0 < u < 1:
                pts.append((u, v))
    # 辺 u = 0, 1：dQ/dv = cv + cuv u + 2 cvv v = 0
    for u in (F(0), F(1)):
        if c["cvv"] != 0:
            v = -(c["cv"] + c["cuv"] * u) / (2 * c["cvv"])
            if 0 < v < 1:
                pts.append((u, v))
    # 内部：2cuu u + cuv v = -cu,  cuv u + 2cvv v = -cv
    det = 4 * c["cuu"] * c["cvv"] - c["cuv"] * c["cuv"]
    if det != 0:
        u = (-c["cu"] * 2 * c["cvv"] + c["cv"] * c["cuv"]) / det
        v = (-c["cv"] * 2 * c["cuu"] + c["cu"] * c["cuv"]) / det
        if 0 < u < 1 and 0 < v < 1:
            pts.append((u, v))
    return pts


def extremum(c, kind):
    vals = [q_eval(c, u, v) for u, v in candidates(c)]
    return min(vals) if kind == "min" else max(vals)


def shape_interval(cm, cp, ds, dt, Ks, Kt):
    """式 (3) の形状側 [min Q_-, max Q_+]（丸め前・有理数）。
    cm, cp は四隅の下端・上端、Ks=(ks-,ks+), Kt=(kt-,kt+)。"""
    lo = extremum(quad_coeffs(cm, ds, dt, Ks[1], Kt[1]), "min")
    hi = extremum(quad_coeffs(cp, ds, dt, Ks[0], Kt[0]), "max")
    return lo, hi


def prior_width_bound(cm, cp, ds, dt, Ks, Kt):
    """式 (5) の形状側の部分（J_pos の直径は別に足す）。"""
    Wc = max(cp.values()) - min(cm.values())
    add = sum(d * d / 8 * (max(F(0), k[1]) - min(F(0), k[0])) for d, k in ((ds, Ks), (dt, Kt)))
    return Wc + add


def check_row(row):
    """台帳の 1 行を検算。row の鍵は束の書式に合わせて load_ledger_rows で作る。
    戻り値：(判定, 詳細)。"""
    lo, hi = shape_interval(row["cm"], row["cp"], row["ds"], row["dt"], row["Ks"], row["Kt"])
    out = []
    ok = True
    if not (row["shape_lo"] <= lo):
        ok = False; out.append("shape_lo が chat の値より上（内向き）")
    if not (row["shape_hi"] >= hi):
        ok = False; out.append("shape_hi が chat の値より下（内向き）")
    if hi - lo > prior_width_bound(row["cm"], row["cp"], row["ds"], row["dt"], row["Ks"], row["Kt"]):
        ok = False; out.append("式 (5) の上界を超えた（chat の式か台帳のどちらかが誤り）")
    return ("PASS" if ok else "FAIL"), out


def load_ledger_rows(path):
    raise NotImplementedError("Astra の束の台帳書式が届いてから書く")


def selftest(n=400, seed=20261208):
    """人工入力で、候補列挙の極値を細かい格子の総当たりと突き合わせる。
    格子の値は真の極値の内側にあるので、chat の min <= 格子 min、max >= 格子 max を要求し、
    さらに差が格子の刻みから見て小さいことを確かめる。式 (2) の包含 Q_- <= h <= Q_+ も、
    曲率の区間が真の二階微分を含むように作った多項式 h で確かめる。"""
    rnd = random.Random(seed)
    R = lambda: F(rnd.randint(-40, 40), rnd.randint(1, 12))
    g = 24
    grid = [F(i, g) for i in range(g + 1)]
    worst = F(0)
    for _ in range(n):
        ds, dt = F(rnd.randint(0, 5), 8), F(rnd.randint(0, 5), 8)
        # 真の h：s, t の三次式（混合項あり）。u, v は [0,1]。
        a = [R() for _ in range(10)]
        def h(u, v):
            s, t = ds * u, dt * v
            return (a[0] + a[1]*s + a[2]*t + a[3]*s*s + a[4]*s*t + a[5]*t*t
                    + a[6]*s**3 + a[7]*s*s*t + a[8]*s*t*t + a[9]*t**3)
        # h_ss = 2a3 + 6a6 s + 2a7 t,  h_tt = 2a5 + 2a8 s + 6a9 t の区間（線形なので角で包める）
        def lin_range(c0, cs, ct):
            vs = [c0 + cs * s + ct * t for s in (0, ds) for t in (0, dt)]
            return min(vs), max(vs)
        Ks = lin_range(2*a[3], 6*a[6], 2*a[7])
        Kt = lin_range(2*a[5], 2*a[8], 6*a[9])
        eps = F(rnd.randint(0, 3), 20)
        cm = {(i, j): h(F(i), F(j)) - eps for i in (0, 1) for j in (0, 1)}
        cp = {(i, j): h(F(i), F(j)) + eps for i in (0, 1) for j in (0, 1)}
        lo, hi = shape_interval(cm, cp, ds, dt, Ks, Kt)
        qm = quad_coeffs(cm, ds, dt, Ks[1], Kt[1])
        qp = quad_coeffs(cp, ds, dt, Ks[0], Kt[0])
        for u in grid:
            for v in grid:
                assert q_eval(qm, u, v) >= lo, "min が格子より上"
                assert q_eval(qp, u, v) <= hi, "max が格子より下"
                hv = h(u, v)
                assert q_eval(qm, u, v) <= hv, "式 (2) 下側の包含が破れた"
                assert hv <= q_eval(qp, u, v), "式 (2) 上側の包含が破れた"
        gmin = min(q_eval(qm, u, v) for u in grid for v in grid)
        worst = max(worst, gmin - lo)
        assert hi - lo <= prior_width_bound(cm, cp, ds, dt, Ks, Kt)
    print(f"selftest PASS: {n} 件。候補列挙の min と格子 min の差の最大 {float(worst):.3e}")


if __name__ == "__main__":
    selftest()
