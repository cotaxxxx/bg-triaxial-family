"""回転楕円体の中心の二階微分 A_ax, A_eq の零点（GeoEnclosure software 1.1.0 の試験）。

式の変形と誤差の補題は REGISTRATION.md にある。ここは式の木と頭書きと分類器だけ。"""
from fractions import Fraction
import sys

from geoenclosure import box, cover, enclose as en, expr as ex, ledger, roots1d

from glnodes import nodes

F = Fraction
CASES = {
    #        λ の範囲           n    r = ρ²      |κ| の上限（範囲の遠い端で最大）
    "ax": dict(lo=F(5, 16), hi=F(1), n=80, r=F(17, 10)),
    "eq": dict(lo=F(1), hi=F(6), n=160, r=F(13, 10)),
}
TERMS = 3            # θ→0 用の級数の項数
MAX_DEPTH = 12       # isolate の深さ
MAX_EVALS = 400      # isolate 一回の評価回数
TIGHTEN = 60         # 窓を半分にする回数の上限
OUTER_DEPTH = 3
BUDGET = 15
TOTAL_EVALS = 1200   # 一つの問題全体での関数評価の上限（記録と読み直しの分は含まない）
PREC = 128


def remainder(case, lam=None):
    """(E_A, E_dA)：Gauss 求積の誤差の上限。REGISTRATION.md の補題 2, 3。厳密な有理数。"""
    c = CASES[case]
    lo, hi = c["lo"], c["hi"]
    kap = max(abs(1 - v * v) / (1 + v * v) for v in (lo, hi))
    r, n = c["r"], c["n"]
    C = (r + 1 / r) / 2
    assert kap * C < 1
    delta = (1 - kap ** 2 * C ** 2) / (1 - kap ** 2)
    S, R, S1, R1 = 1 / delta, 1 / (3 * delta), 1 / (3 * delta ** 2), 1 / (5 * delta ** 2)
    Q = 1 / (1 - kap * C)
    U = (1 + C) / 2
    X = U if case == "ax" else U / 2
    T = (1 + C ** 2) / 4
    B, dB = Q + X * (3 * Q ** 2 + 4 * Q + 2), 1 + 4 * X + 6 * X * Q
    if case == "ax":     # λ ∈ [lo, 1]
        tl = 2 * T * (1 / lo - lo) * (1 + 1 / lo ** 2)
        ql = Q ** 2 * U * 2 / lo ** 3
    else:                # λ ∈ [1, hi]
        tl = 2 * T * (hi - 1 / hi) * 2
        ql = Q ** 2 * U * 2 * hi
    M = 2 * R * X * (Q + 1) ** 2 + 2 * S * B
    dM = (2 * X * R1 * tl * (Q + 1) ** 2 + 4 * X * R * (Q + 1) * ql
          + 2 * S1 * tl * B + 2 * S * dB * ql)
    tail = (2 + F(2, 4 * n * n - 1)) / (r ** n * (1 - 1 / r))
    return tuple(en.fraction(en.significant(m * tail, 20, "up")) for m in (M, dM))


def _rng(pair):
    return ex.rng(*pair)


def _out(x):
    """包みを 2^-124 の格子へ外向きに丸めた Fraction の組。"""
    a, b = x.bounds()
    return (en.fraction(en.dyadic(a, 124, "down")), en.fraction(en.dyadic(b, 124, "up")))


def series(x, off, extra=0):
    """∫ s^{off-1}/(1+x s²)^{1+extra} ds の級数（x ≥ 0 の全域で正しい剰余つき）。"""
    cs = [F((-1) ** k * (k + 1 if extra else 1), 2 * k + off) for k in range(TERMS)]
    top = F((TERMS + 1) if extra else 1, 2 * TERMS + off)
    cs.append(ex.rng(-top, 0) if TERMS % 2 else ex.rng(0, top))
    return ex.horner(x, *cs)


def s_pt(x):
    r = ex.sqrtp(x)
    return ex.clip_ok(ex.atan(r) / r, series(x, 1))


def r_pt(x):
    return ex.clip_ok((1 - s_pt(x)) / x, series(x, 3))


def s1_pt(x):
    return ex.clip_ok((s_pt(x) - 1 / (1 + x)) / (2 * x), series(x, 3, 1))


def r1_pt(x):
    return ex.clip_ok((r_pt(x) - s1_pt(x)) / x, series(x, 5, 1))


def dec(f, t):
    """減少関数 f の区間 t での像：両端の値の hull。"""
    return ex.hull(f(ex.hi(t)), f(ex.lo(t)))


def trees(case, lam, nw):
    """(A の木, A' の木)。"""
    A, dA = [], []
    for xr, w in nw:
        x = en.interval(en.exact(xr[0]), en.exact(xr[1]))
        one = en.point(1)
        u = en.sq(x)
        v = one - u
        U, V, W = _rng(_out(u)), _rng(_out(v)), _rng(w)
        X = u if case == "ax" else v / en.point(2)
        X0 = _rng(_out(X))
        X4 = _rng(_out(one + en.point(4) * X))
        m2X = _rng(_out(en.point(-2) * X))
        m3X = _rng(_out(en.point(-3) * X))
        m6X = _rng(_out(en.point(-6) * X))
        T = _rng(_out(u * v))
        T2 = _rng(_out(en.point(2) * u * v))
        t = T * ex.sq(lam - 1 / lam)
        tl = T2 * (lam - 1 / lam) * (1 + 1 / ex.sq(lam))
        if case == "ax":
            q = 1 / (U + V / ex.sq(lam))
            ql = ex.sq(q) * V * 2 / lam ** 3
        else:
            q = 1 / (V + U * ex.sq(lam))
            ql = -(ex.sq(q) * U * 2 * lam)
        B = ex.poly_mv(q, m2X, X4, m3X)
        dB = X4 + m6X * q
        S, R, S1, R1 = dec(s_pt, t), dec(r_pt, t), dec(s1_pt, t), dec(r1_pt, t)
        f = 2 * (X0 * R * ex.sq(q - 1) + S * B)
        g = 2 * ((2 * X0 * R * (q - 1) + S * dB) * ql - (X0 * R1 * ex.sq(q - 1) + S1 * B) * tl)
        A.append(W * f)
        dA.append(W * g)
    return A, dA


def total(items):
    """二分木の和（台帳の式の入れ子を浅くするため）。"""
    while len(items) > 1:
        items = [items[i] + items[i + 1] if i + 1 < len(items) else items[i]
                 for i in range(0, len(items), 2)]
    return items[0]


def make_header(case, domain=None, backend="arb", shift=0):
    """domain と shift は登録前の試し（devtest.py）専用。本計算では使わない。"""
    c = CASES[case]
    lo, hi = domain or (c["lo"], c["hi"])
    with en.precision(256, backend=backend):
        nw = nodes(c["n"], backend)
        EA, ED = remainder(case)
        A, dA = trees(case, ex.var(), nw)
    fA = total(A) + ex.rng(-EA, EA)
    if shift:
        fA = fA - shift
    fD = total(dA) + ex.rng(-ED, ED)
    dirname = {"ax": "軸の向き X=μ², ℓ=λ²", "eq": "赤道の向き X=(1−μ²)/2, ℓ=1"}[case]
    formula = (f"A_{case}(λ)（{dirname}）= Σ_k w_k f(μ_k,λ) + [−E,E]，"
               "f = 2R(τ)X(q−1)² + 2S(τ)(q−X(3q²−4q+2))，q=ℓ/a，a=1−μ²+λ²μ²，τ=(λ−1/λ)²μ²(1−μ²)，"
               "S=∫₀¹ds/(1+τs²)=atan(√τ)/√τ，R=∫₀¹s²ds/(1+τs²)=(1−S)/τ。"
               f"μ_k, w_k は {c['n']} 点 Gauss-Legendre の正の節点と重み。"
               f"E_A={EA}, E_dA={ED}。変形と誤差の補題は REGISTRATION.md。")
    axis = ex.axis(0)
    problem = ledger.Problem(
        f"spheroid centre second derivative A_{case}", ["λ"], formula,
        ex.trees(axis, ex.hi(ex.wit(0)) - ex.lo(ex.wit(0)), ex.hi(ex.wit(1)) - ex.lo(ex.wit(1))),
        witnesses=[ledger.Witness("root_window_0", "A の一つ目の零点の窓"),
                   ledger.Witness("root_window_1", "A の二つ目の零点の窓（二つあったときだけ）")],
        rules=[ledger.Rule("DECIDED", "roots=1", (), counts=((0, 1),)),
               ledger.Rule("DECIDED", "roots=2", (), counts=((0, 2),)),
               ledger.Rule("NO_SOLUTION", None, (), counts=((0, 0),))],
        scans=[ledger.Scan("A", f"箱の λ の範囲での A_{case}(λ)。変数は λ そのもの",
                           fA.tree, fD.tree, start=ex.lo(axis).tree, end=ex.hi(axis).tree,
                           roots=(0, 1))])
    return ledger.Header(
        problem=problem,
        domain=box.Box([(en_exact(lo, backend), en_exact(hi, backend))], backend=backend),
        claim=f"λ ∈ [{lo}, {hi}] での A_{case} の零点の個数（単純零点）と、その窓",
        excluded="なし",
        conventions=ledger.Conventions(
            "両端を含む。箱の端と窓の端では A の符号が狭義。箱の面に零点が来たら未決",
            "θ=0（λ=1）の 0/0 は、S と R の級数（剰余つき）で受ける。除外しない"),
        budget=BUDGET,
        limits=(f"isolate: max_depth={MAX_DEPTH}, max_evals={MAX_EVALS}, tighten={TIGHTEN}; "
                f"外側の深さ {OUTER_DEPTH}; 一つの問題での関数評価の合計 {TOTAL_EVALS}"),
        precision_bits=PREC, format=ledger.FORMAT5)


def en_exact(q, backend):
    with en.precision(PREC, backend=backend):
        return en.exact(q)


def make_classify(header, log=None):
    lo0, hi0 = header.domain.bounds[0]
    used = [0]

    def classify(tile):
        lo, hi = tile.bounds[0]
        depth = int((hi0 - lo0) / (hi - lo)).bit_length() - 1
        left = min(MAX_EVALS, TOTAL_EVALS - used[0])
        if left < 1:
            return cover.UNDECIDED("INNER_LIMIT", note="total evaluations used up")
        p, dp, _ = ledger.scan_functions(header, "A", tile)
        r = roots1d.isolate(lo, hi, p, dp, max_depth=MAX_DEPTH, max_evals=left, tighten=TIGHTEN)
        used[0] += r.evals
        if log is not None:
            log.append(dict(box=[str(lo), str(hi)], evals=r.evals, complete=r.complete,
                            reason=r.reason, detail=r.detail, windows=len(r.windows),
                            trail=len(r.trail)))
        if not r.complete:
            if depth < OUTER_DEPTH:
                return cover.SPLIT(0)
            return cover.UNDECIDED(r.reason, note=r.detail)
        k = len(r.windows)
        if k > 2:
            return cover.UNDECIDED("INCOMPLETE", note=f"{k} windows; only 0, 1, 2 are declared")
        pieces = roots1d.to_cover(r, list(range(k)))
        if k == 0:
            return cover.no_solution(cover={"A": pieces})
        wit = [(w.lo, w.hi) for w in r.windows] + [None] * (2 - k)
        return cover.DECIDED(f"roots={k}", witness=wit, cover={"A": pieces})

    return classify


if __name__ == "__main__":       # 頭書きを書き出す：python problem.py ax OUT
    with open(sys.argv[2], "xb") as f:
        f.write(ledger.header_bytes(make_header(sys.argv[1])))
