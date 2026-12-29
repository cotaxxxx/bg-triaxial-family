# 確認書：定理 6 と英語版（One More Dimension, Two More Points）

2026-12-29 ｜ 作成 Claude Code（実装・確認の担当）

- 依頼：commit fee81c49261636619ce4def9b23da2f638d7719e の `REQUEST_CHECK_THEOREM6_AND_EN.md`
- 対象：commit 0fbef29fff38b369178ab2f6fa3bc7c5c51b30d9 の `Paper_dim_draft_JA.md`（v0.13）、`en/Paper_dim_EN.md`、`en/Paper_dim_EN.pdf`（20 ページ、SHA-256 `e9060ebfc3fb1be2781d482597e1ce1b6fa742d57f6c2948cf3d64a15bcfd0d7`）

## 結論

**定理 6 は正しい。** 証明を一行ずつ導き直し、結論を変える所はなかった。英語版に、定理の意味を変える訳はなかった。

| 分類 | 定理 6 | 英語版ほか |
|---|---:|---:|
| 誤り | 0 | 1（回転楕円体の一文。日英とも。定理には影響しない） |
| 飛躍 | 1（一文で埋まる） | 0 |
| 直したほうがよい | 5 | 6 |
| 好み | 1 | 5 |

採否は決めていない。草稿は書き換えていない。

## A　定理 6

### A1　一行ずつの確認

| 所 | 結果 |
|---|---|
| 条件 (14) | i < d で C_i ≥ C₁、S_i ≤ S_{d−1}（補題 2 の 2）。だから「すべての i < d で C_i > 0 > S_i」と (14) は同値。正しい |
| 範囲 | 命題 1 から 1/T_C < l₁ ≤ l_{d−1} < 1/T_S。正しい |
| d = 2 | l₁ = l_{d−1} で、T_S = 1、T_C = 3、命題 1 は十分でもあるので、ちょうど (1/3, 1)。ℝ¹ と同相。正しい |
| T_S > 1（d ≥ 3） | T = 1 で S = (d−2)/(2(d−1)) > 0 なので正しい。これで l_{d−1} < 1 = l_d となり、軸の順序も保たれる |
| C₁ の単調性 | l_j/l₁ = 1 + hη_j/a は 1 < j < d で狭義に増え、l_d/l₁ = 1/a は動かない。d ≥ 3 なら動く軸が必ずあるので、C₁ は狭義に減る。正しい |
| S_{d−1} の単調性 | (a+hη_j)/(a+h) の h についての微分は a(η_j−1)/(a+h)² で、j < d−1 で負。l_d/l_{d−1} = 1/(a+h) も減る。だから S_{d−1} は狭義に増える。正しい |
| h = 0 の符号 | 形は (1,…,1,1/a) の相似で、T_S < 1/a < T_C から C₁ > 0 > S_{d−1}、E > 0。正しい |
| 右端の符号 | l_{d−1} = 1/T_S。ほかの短い軸もこの長さなら S_{d−1} = 0。実際には l₁,…,l_{d−2} がすべて短いので S_{d−1} > 0、E < 0。d = 3 でも l₁ = a < 1/T_S の一本が短いので成り立つ。正しい |
| 根 H | E は狭義に減るので、根は一つで、0 < H < 1/T_S − a。正しい |
| H の連続性 | E(h₀−ε) > 0 > E(h₀+ε) は (a, η) を少し動かしても保たれるので、H は連続。h₀±ε は h の範囲の内側に取れるので、範囲の右端が a で動くことも障りにならない。正しい（(a, η, h) について一まとめに連続なことを使う。A4 の 2） |
| 一対一と逆の連続性 | 逆は a = l₁、h = l_{d−1} − l₁、η_i = (l_i − l₁)/h、t = h/H(a, η)。d ≥ 3 では h > 0、H > 0 なので連続。命題 1 から a と h は決めた範囲に入り、𝓜_d の形はすべて覆われる。正しい |
| 次元 | 1 + (d−3) + 1 = d−1。Δ は開いた単体で ℝ^{d−3} と同相、d = 3 では一点。正しい |
| 道 | (a, η, t) の範囲は凸集合の積なので、凸。正しい |
| 体積 | 結論は正しい。証明の書き方は A3 |

### A2　数値（`theorem6_check.py`、浮動小数の補助で、証明ではない）

d = 3、4、5、6、8 で調べた。

- C₁ と S_{d−1} の h についての単調性と、E の両端の符号：各次元 60 本の乱数の線で、違反なし。
- 所属の判定：各次元 300 形で、「すべての短い軸で C_i > 0 > S_i」と「0 < h < H(a, η)」が、すべて一致した。𝓜_d に入った形は、順に 135、65、18、17、4 個。
- 変形の道：各次元 25 組で、(a, η, t) の線分の上の 9 点が、すべて 2d − 1 個の形だった。体積をそろえた形でも同じ。

### A3　飛躍

1. **体積をそろえた場合。** 定理は「同相」まで同じだと言うが、証明の最後の文は、道についてしか言っていない。
   → 日：「l を l/(l₁⋯l_d)^{1/d} に移す拡大、縮小は、$l_d=1$ とした形の全体から、体積をそろえた形の全体への同相写像で、停留点の個数を変えない。だから、体積をそろえても同じである。」
   → 英：*The rescaling $l\mapsto l/(l_1\cdots l_d)^{1/d}$ is a homeomorphism from the shapes with $l_d=1$ onto the shapes with normalised volume, and it does not change the number of stationary points. So the same holds when the volume is normalised.*

### A4　直したほうがよい

1. **日本語の「(14) が成り立つのは、ちょうど 0 < h < H のとき」。** 文字どおりには合わない。h = 0 でも E > 0 で、(14) は成り立つ。英語は *holds with all semi-axes different exactly for* で正しく、日英で条件が違う。
   → 「半軸がすべて違い、しかも (14) が成り立つのは、ちょうど $0<h<H(a,\eta)$ のときである（h = 0 でも (14) は成り立つが、半軸がすべて違う形にならない）。」
2. **E の連続性。** H の連続性には、(a, η, h) について一まとめに連続なことが要る。根拠は定理 3 の証明の初めにある。
   → 「(12) の C_i、S_i は半軸について連続なので、E は (a, η, h) について連続である。」／ *Since the $C_i$ and $S_i$ are continuous in the semi-axes, E is jointly continuous in (a, η, h); as it is also strictly decreasing in h, H is continuous.*
3. **S_{d−1} の単調性の根拠。** h とともに l_{d−1} 自身も動く。補題 2 の 4 は l_i を止めて l_j を動かす文なので、そのままは当たらない。
   → 「(11) は比 l_j/l_i だけで決まるので」を足す。／ *Since (11) depends only on the ratios $l_j/l_i$, …*
4. **T_S > 1 の理由。** 第 7 節の初めには 1 ≤ T_S としかない。
   → 「T = 1 で S = (d−2)/(2(d−1)) > 0 だから」。／ *since S = (d − 2)/(2(d − 1)) > 0 at T = 1.* 定理 5 を引いてもよい。
5. **「二つの形を結ぶ線分」。** 半軸の空間の線分とも読めるが、示しているのは (a, η, t) の線分である。
   → 「二つの形の (a, η, t) を結ぶ線分が、変形の道を与える。」／ *so the segment joining the parameters (a, η, t) of two shapes gives a path of deformation.*

### A5　好み

1. 逆写像（A1 の a、h、η、t の式）を一行書くと、「行きも帰りも連続」がその場で確かめられる。

## B　英語版

### B1　照合

| 項目 | 結果 |
|---|---|
| 独立した行の式 37 個 | 空白を除いて比べ、違いは「定数」「かつ」の訳だけ |
| $ で囲んだ行の中の式 | 節ごとに機械で比べた。違いは「q の長さが 1 より小さい」の書き方、「定数」の訳、文の組み方による繰り返しだけ |
| 式の番号、補題と定理の番号、文献の番号 | 違いなし |
| 付録の日本語の要旨 | 日本語版と同じ |
| 意味、条件、言い切りの強さ | 目で読んだ。違いは A4 の 1 だけ。落ちた文はない。増えたのは「進め方」の節の英訳についての一文だけ |
| 表の commit 7 個 | すべてリポジトリにある |

### B2　誤り

1. **第 6 節の終わり、回転楕円体（日英とも）。** *For spheroids in three dimensions, the corresponding set was a circle* は、細長い回転楕円体（等しい二本が短い）に限る。平たい回転楕円体では、等しい二本が最長の組なので、定理 4 から円は現れない。
   → *For prolate spheroids in three dimensions, the corresponding set, when present, was a circle in the equatorial plane, strictly inside the body.*
   → 「三次元の細長い回転楕円体では、現れるときは、赤道面の中の、内部の円だった。」

### B3　直したほうがよい

1. **式 (8) の定数（日英とも）。** 直前で「定数は d だけで決まる」と言うが、(8) の定数は E log|LN| を含み、半軸にもよる。証明には影響しない。
   → *(the constant here does not depend on q)* ／「（この定数は q によらない）」
2. **定理 6 の *all shapes with different semi-axes*。** 「互いに違う形」とも読める。
   → *The set $\mathcal M_d$ of all shapes whose semi-axes all have different lengths and which have 2d − 1 stationary points*
3. **定理 6 の *if the volume is normalised instead of the size*。** 体積も大きさなので、対比にならない。
   → *if the volume is fixed instead of the longest semi-axis*
4. **第 5 節の *without equality*（二か所）。** 数学の英語では strict を使う。
   → *Now all the required strict inequalities hold.* ／ *All the conditions used are strict inequalities.*
5. ***goes down to fourth order*（定理 2 の 4 の証明、第 6 節）。** 「四次まで下がる」と読める。
   → *so the value decreases at fourth order there* ／ *F decreases at fourth order in every direction of that group*
6. **「進め方」と表。** 定理 6 は *verified by the audit role* とだけある。この確認書のあとは、次のように書ける。
   → *and verified by the audit role and, line by line, by the checking role*。表にも、この確認書の commit を足す。日本語も同じ。

### B4　好み

1. Plan の *how these shapes hang together* → *and shows that they form a connected set*
2. 定理 6 の証明の *the smallest $C_i$ in this range* → *among these axes, the smallest $C_i$*
3. 定理 2 の 2 の *The numbers of the axes with pairs* は、本数とも読める → *The labels of the axes with pairs*
4. *Order the semi-axes by length* → *Order the semi-axes from the shortest to the longest*（日本語の「短い順に」）
5. PDF で「2d / − 1」が行で割れる所がある（第 9 節の What is shown など）。式全体を割れない組み方にする。

### B5　「進め方」の節、確認の担当についての記述

このリポジトリの確認の担当の記録と照らした。事実に反する記述はない。

| 記述 | 記録 |
|---|---|
| 設計書を開く前に自分の答えを出し、式 (3) がその中にあった | 1aab777 の `PRE_READ.md` (d) にある。設計の確認 368cac5 より前の commit。開いていなかったこと自体は、commit からは確かめられない |
| v0.2 を読んだ | ef7cd08 |
| 命題 1 は確認の担当の指摘による | ef7cd08 の指摘 6。主張だけでなく短い証明も出している。*goes back to a remark* は控えめだが、誤りではない |
| 定理 5 の極限を計算して予想した | ef7cd08。「誤差の評価はしていない」と断っている |
| 定理 5 の証明を一行ずつ確かめた | a733793 |
| 英語版を設計と確認の担当が読んだ | 確認の担当については、この確認書の登録で事実になる。それまでの記録はなかった |

最長軸を除く軸の長さがそろうことは、a733793 の「書き方」の指摘 3 にもある。Gemini の指摘との前後は調べていない。

## C　独立性と、見ていないこと

- この確認は、上の記録を作った会話とは別の会話で行った。前の確認の内容は、B5 のために記録を読んで知った。
- 前の英語版（41d3681）は、著者が会話に添付した PDF で先に読み、結果を会話で報告した。定理 1〜5 の手での確認は、そのときのものである。
- 開かないよう指定された文書は開いていない。ただし、41d3681、be7910b、0fbef29 の間の草稿の差分は見たので、設計の担当の指摘が反映された後の文は知っている。
- PDF は、第 7 節の途中から「進め方」までの 4 ページを画像で見た。ほかのページは md で読んだ。
- 先行研究の内容と、文献の書誌（巻、ページ）は確かめていない。
