"""登録の前の試し。登録した範囲の中では λ=1（値 4/3 と分かっている点）しか評価しない。
A_ax は λ>1、A_eq は λ<1（どちらも問題の範囲の外）で、普通の求積（mpmath なし、ふつうの float）と比べる。"""
import math, sys, time
from fractions import Fraction as F
from geoenclosure import enclose as en, ledger, roots1d, box
import problem as P


def plain(case, lam, N=20000):
    """依頼書の式そのまま（θ, P, Q）を float の中点則で。変形の検算用。"""
    s = 0.0
    for i in range(N):
        mu = (i + .5) / N
        a = 1 - mu * mu + lam * lam * mu * mu
        th = math.atan(abs(lam - 1 / lam) * mu * math.sqrt(1 - mu * mu))
        g = math.cos(th)
        Pf = 2 * th / math.sin(th); Q = 2 * (1 - th * g / math.sin(th)) / math.sin(th) ** 2
        X, l = (mu * mu, lam * lam) if case == "ax" else ((1 - mu * mu) / 2, 1.0)
        p2 = X * (l / a - 1) ** 2; m = -X - l / a + 2 * l * l * X / a ** 2; x = X * (l / a - 1)
        s += Q * g * g * p2 - Pf * g * (p2 + m) + 2 * Pf * g * x
    return s / N


def points(backend):
    far = {"ax": (F(3, 2), F(2)), "eq": (F(1, 2), F(3, 4))}
    for case in ("ax", "eq"):
        t = time.time(); h = P.make_header(case, backend=backend); nb = len(ledger.header_bytes(h))
        print(case, backend, "header bytes", nb, "build s %.1f" % (time.time() - t), "E", [float(v) for v in P.remainder(case)])
        p, dp, _ = ledger.scan_functions(h, "A", h.domain)
        with en.precision(P.PREC, backend=backend):
            for lam in (F(1),) + far[case]:
                x = en.point(en.exact(lam))
                t = time.time(); v = p(x); t1 = time.time(); d = dp(x); t2 = time.time()
                lo, hi = v.bounds()
                fd = (plain(case, float(lam) + 1e-4) - plain(case, float(lam) - 1e-4)) / 2e-4 if lam != 1 else float("nan")
                print(" λ=%s A=[%s, %s] w=%.1e plain=%s  A'=%.9f plain=%.9f  s %.2f %.2f" % (
                    lam, *en.decimals(v, 12), float(en.fraction(hi - lo)),
                    "4/3" if lam == 1 else "%.9f" % plain(case, float(lam)),
                    float(en.fraction(d.midpoint())), fd, t1 - t, t2 - t1), flush=True)


def pipeline(backend, out):
    """流れ全体の試し。範囲の外で、定数だけずらした関数（零点の位置は問題と無関係）。"""
    from geoenclosure import check, cover
    for case, dom, shift in (("ax", (F(1), F(2)), 2), ("eq", (F(1, 4), F(1)), F(29, 20))):
        h = P.make_header(case, domain=dom, backend=backend, shift=shift)
        log = []; t = time.time()
        s = cover.run(h, P.make_classify(h, log), out=f"{out}/{case}"); t1 = time.time()
        r = check.verify(f"{out}/{case}", leaves="all"); t2 = time.time()
        print(case, dom, "calls", s.calls, dict(s.breakdown), "covered", r.covered, "ruled", r.ruled_with_witness,
              "run s %.1f verify s %.1f" % (t1 - t, t2 - t1)); print(log, flush=True)


def contain(backend):
    """幅のある λ で、包みが点での値を全部含むか（範囲の外）。"""
    for case, a, b in (("ax", F(1), F(3)), ("eq", F(1, 5), F(1))):
        h = P.make_header(case, backend=backend); p, dp, _ = ledger.scan_functions(h, "A", h.domain)
        bad = 0
        with en.precision(P.PREC, backend=backend):
            for k in (1, 4, 16):
                for j in range(0, k, max(1, k // 4)):
                    lo, hi = a + (b - a) * j / k, a + (b - a) * (j + 1) / k
                    for f in (p, dp):
                        w = f(en.interval(en.exact(lo), en.exact(hi))).bounds()
                        for i in range(4):
                            v = f(en.point(en.exact(lo + (hi - lo) * i / 3))).bounds()
                            bad += not (w[0] <= v[0] and v[1] <= w[1])
        print(case, "containment failures", bad, flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "points":
        points(sys.argv[2])
    elif sys.argv[1] == "contain":
        contain(sys.argv[2])
    else:
        pipeline(sys.argv[2], sys.argv[3])
