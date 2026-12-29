"""d=4, 5 の例: 設計書の判定(11)と, 定義だけからの停留点探索の照合。引数 = 例の番号"""
import sys, itertools, numpy as np
from scipy.optimize import brentq
from definition import Def
from check_design import G, CS, build
def search(D, starts, rng):
    out = []; esc = 0; other = 0
    for _ in range(starts):
        q = rng.normal(size=D.d); q *= .9*rng.uniform()**(1/D.d)/np.linalg.norm(q)
        if rng.uniform() < .5: q[-1] /= D.l[-1]           # 半分は最長軸の成分を小さくして始める
        ok = False
        for _ in range(40):
            st = np.linalg.solve(D.hess(q), D.g(q)); st *= min(1, .1/np.linalg.norm(st)); q = q-st
            if np.linalg.norm(q) > .95: break
            if np.linalg.norm(st) < 1e-10: ok = True; break
        if not ok: esc += np.linalg.norm(q) > .95; other += np.linalg.norm(q) <= .95; continue
        if not any(np.linalg.norm(abs(q)-p) < 1e-5 for p in out): out.append(abs(q))
    return out, esc, other
def report(l, n, npol, starts, seed):
    l = np.asarray(l, float); d = len(l); a = CS(l); J = [i for i in range(d) if a[i, 0] > 0 > a[i, 1]]; D = Def(l, n, npol); D2 = Def(l, n-4, npol-8)
    print("l =", np.round(l, 4), " 判定(11): 軸", [i+1 for i in J], " 個数", 1+2*len(J)); print("  C =", np.round(a[:, 0], 4), " S =", np.round(a[:, 1], 4))
    for i in J:
        q = np.zeros(d); q[i] = r = np.sqrt(brentq(lambda s: G(l, i, s), 1e-9, 1-1e-9)); ev = np.linalg.eigvalsh(D.hess(q))
        print("  軸%d |q|=%.6f  定義の勾配 %.1e (粗い求積 %.1e)  固有値 %s  指数 %d" % (i+1, r, np.linalg.norm(D.g(q)), np.linalg.norm(D2.g(q)), np.round(ev, 4), sum(ev < 0)))
    f, esc, other = search(D, starts, np.random.default_rng(seed)); f.sort(key=np.linalg.norm)
    n_all = sum(2**sum(abs(p) > 1e-7) for p in f)
    print("  定義だけの探索: 出発 %d, |q|>0.95 へ出た %d, 未収束 %d; 符号を除く停留点 %d 個 (符号込み %d 個), |q| = %s, 軸からのずれ <= %.0e" % (starts, esc, other, len(f), n_all, np.round([np.linalg.norm(p) for p in f], 6), max(np.sort(p)[-2] for p in f)))
if __name__ == "__main__":
    k = int(sys.argv[1])
    if k == 0: report(build(4, 1, 3)[0], 22, 60, 150, 1)
    if k == 1: report(build(4, 2, 3)[0], 22, 60, 150, 2); report((.9, 1, 1.05, 1.15), 22, 44, 60, 3)
    if k == 2: report(build(5, 1, 4)[0], 14, 60, 60, 4)
    if k in (5, 6, 7): report(build(5, 1, 4)[0], 14, 60, 70, 10+k)      # 例2の続き, 別の乱数
    if k == 8:
        e1 = e2 = 0; rng = np.random.default_rng(8)
        for l in ((.8, 1, 1.3, 2), (.7, .9, 1, 1.2, 1.9)):
            D = Def(l, 16, 30); d = D.d; I = np.eye(d); q = rng.normal(size=d); q *= .5/np.linalg.norm(q)
            e1 = max(e1, abs(D.g(q)-[(D.F(q+1e-5*e)-D.F(q-1e-5*e))/2e-5 for e in I]).max()); e2 = max(e2, abs(D.hess(q)-np.array([(D.g(q+1e-5*e)-D.g(q-1e-5*e))/2e-5 for e in I])).max())
        print("definition.py: 勾配 vs F の差分 %.1e, ヘッセ vs 勾配の差分 %.1e" % (e1, e2))
    if k == 3: report(build(5, 2, 3)[0], 16, 50, 40, 5)
    if k == 4:
        T0 = build(4, 1, 3)[1]; l = np.array([1, 1, 1, 1+.7*(T0-1)]); r = np.sqrt(brentq(lambda s: G(l, 0, s), 1e-9, 1-1e-9)); D = Def(l, 26, 60); m = 0; rng = np.random.default_rng(6)
        for _ in range(8):
            q = np.r_[rng.normal(size=3), 0]; q *= r/np.linalg.norm(q); m = max(m, np.linalg.norm(D.g(q)))
        print("等しい半軸 (15): l =", np.round(l, 4), " |q|=%.6f の S^2 上の8点で勾配 <= %.1e, 固有値 %s" % (r, m, np.round(np.linalg.eigvalsh(D.hess(q)), 6)))
