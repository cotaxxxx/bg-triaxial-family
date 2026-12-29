# 論文 v0.4 の最後の確認（Claude Code）

- 対象：commit c147d11 の `v0_4/Outside_in_draft_JA.md`、`v0_4/en/Outside_in_EN.md`。英語版の PDF は、図のある 4 ページ（1、6、11、12）だけを画像で見た。
- 行番号は、JA が日本語版、EN が英語版の .md のもの。
- push するまで、もう一方の担当の枝、`v0_3/RESPONSE_TO_REVIEWS.md`、chat_checks、AUDIT の文書は開いていない。
- 数の確認：`check_v0_4.py`、`check_v0_4.log`。

## 1. 結論

- 前の「必ず直す」七つは、**すべて直った**。
- 新しい「必ず直す」は**一つ**（第 9 節の Hobson の文。定理には関わらない）。
- 定理、命題、系と、その証明に、誤りは見つからなかった。英語版の仮定と結論は、日本語版と同じである。

## 2. 前の「必ず直す」

| 前の番号 | 今の場所 | 結果 |
|---|---|---|
| 必1 E のなめらかさの理由 | 第 4 節、定理 2 (a) の証明（JA 164）と式 (5) | 直った |
| 必2 等しい軸の平面の停留点 | 第 4 節の終わり（JA 176） | 直った |
| 必3 「一度だけ」 | 一枚目の 3（JA 20）。球を潰すときに限って、第 6 節で理由つきで述べている（JA 329） | 直った |
| 必4 平面と四次元以上 | 要旨（JA 32）、第 8 節の表と ※、平面の証明、「定理 3 が成り立つ」、止まらない条件（JA 349〜367） | 直った |
| 必5 中間軸 | 第 7 節（JA 347）、第 10 節（JA 386） | 直った |
| 必6 一つに決まる理由 | 第 9 節（JA 377） | 直った |
| 必7 確認の状態と commit | 進め方（JA 394〜400）、表（JA 410〜423） | 直った |

## 3. 新しく足した所

| 所 | 結果 |
|---|---|
| 定理 1、(d − 1)/2 階の積分（JA 86） | 通る。指数は m − (d−1)/2 − 1 > −1 で可積分。順序を替えるとベータ関数の定数が出て、(T − v)^{m−1} になる。G は e(0) = 0 から v = 1 でも連続 |
| 式 (5) と E′ の連続（JA 119、164） | 通る。d = 2 の密度 (1 − t²)^{−1/2} でも、一様に可積分 |
| 命題 1 の証明の補い（JA 148、156） | 通る。d = 2 の連続性の理由も正しい |
| 三つの形の例（JA 174） | 1 個、3 個、5 個を再計算して合った。対の位置は 1.500（1:1.1:1.35）、1.221 と 5.897（1:1.1:1.5）で、どれも境界外。「3 より小さければ谷」は正しいが、理由がない（直2） |
| (9) の証明の、K の動く範囲（JA 229） | 通る |
| 定理 3 (c) の端の議論（JA 280） | 通る |
| 定理 4 の、\|K − 1\| ≤ \|s² − 1\| x による評価（JA 321） | 通る。前の版の、二階微分を使う言い方より簡単でよい |
| 補足、s\* ≠ 1 で f″ < 0（JA 331） | 通る。根号の微分の式は正しい。四つの形（境界内と境界外）で、差分と 8 桁合った |
| 「止まるのは t₀ だけ」「一度だけ」（JA 329） | 通る。∂_t f′ が (s, t) について連続なので、t₀ の近くで 0 にならない。球を潰すときは ∂f′/∂R < 0 がどの s でも成り立つ |
| 第 7 節の系（JA 345） | 通る。一か所、半文足すとよい（直3） |
| 第 8 節の平面（JA 363） | 通る。a の定め方の言葉が足りない（直4）。1 < R < 3 も合う |
| Hobson（JA 375） | 式の中身は合う。文が一か所誤り（必1） |
| Carrillo ほか（JA 375） | 合う。arXiv 版 1703.07013 で見た。勾配の内外の式が (3.6)、(3.7)、ポテンシャル自身は注 4.1 にある、と本文にある。等方の対数の場合（α = 0）をふくむ |

## 4. 必ず直す

**必1．第 9 節、Hobson の文（JA 375、EN 371）。** べき p のポテンシャル E[1/r^p] を微分して、そのまま p → 0 とすると、**0 になる**（r^{−p} → 1 なので）。(6) が出るのは、−p で割ってからである。英語版は、そのうえ「反比例する」が落ちていて、距離の正のべきと読める。

数値では、|q| = 1.39 の点で p = 0.001 のとき、割らない値は −0.00024、−p で割った値は 0.24282、(6) は 0.24294 だった。

> JA「その式を微分し、べきを 0 に近づけると、(6) が出る（設計の担当による照合）。」
> →「べきを p とすると、その式を微分して −p で割り、p を 0 に近づければ、(6) が出る（設計の担当による照合）。」

> EN "wrote the potentials of ellipsoids for powers of the distance as single integrals, both inside and outside. Differentiating his formula and letting the power tend to 0 gives (6)"
> → "wrote the potentials of ellipsoids for inverse powers of the distance as single integrals, both inside and outside. If the power is p, differentiating his formula, dividing by −p and letting p tend to 0 gives (6)"

（Hobson の本文は見ていない。べき p の一重積分は自分で導き、p = 1 と 0.5 で、境界内と境界外の点についてモンテカルロと比べて合うことを確かめた。）

## 5. 直すとよい

**直1．第 4 節、定理 2 (b)（JA 162、EN 160）。** 境界の上も数えることを、定理の文に入れる。証明の中には書いてある。
> JA「停留点の個数は、境界の上と境界外もふくめて、1、3、5 のどれかである。」
> EN "The number of stationary points, with the boundary and the outside included, is 1, 3 or 5."

**直2．第 4 節、三つの形（JA 174、EN 172）。**「3 より小さければ谷」に理由がない。
> JA「（κ は a、b について狭義に減り、a = b = 3 でも $\frac{3\sqrt6}4\log(\sqrt3+\sqrt2)-\frac{11}6>0$ である。だから、二乗の比が 3 より小さければ、中心はどの軸に沿っても谷である）」
> EN "(κ is strictly decreasing in a and b, and even for a = b = 3 it equals $\frac{3\sqrt6}4\log(\sqrt3+\sqrt2)-\frac{11}6>0$; so if the ratios of the squares are less than 3, the centre is a valley along every axis)"

**直3．第 7 節、系の証明（JA 345、EN 341）。** 生まれるときに a + b > 8/3 であることを言うと、閉じる。英語の最後の文 "What follows is (a)." は、意味が取りにくい。
> JA「a + b は 2 に近づくので、ただ一度 8/3 を通る。」→「a + b ≤ 8/3 なら κ > 0 なので、生まれるとき（κ = 0）の a + b は 8/3 より大きい。a + b は狭義に減って 2 に近づくので、そのあと、ただ一度 8/3 を通る。」
> EN "Since a + b tends to 2, it passes through 8/3 exactly once." → "If a + b ≤ 8/3 then κ > 0, so at the birth of the pair, where κ = 0, a + b is greater than 8/3. Since a + b strictly decreases and tends to 2, it then passes through 8/3 exactly once."
> EN "What follows is (a)." → "After that, (a) applies."

**直4．第 8 節、平面の証明（JA 363、EN 359）。**「この軸」が何かを、先に言う。
> JA「d = 2 とし、ほかの一本の比の二乗を a とする。」→「d = 2 とし、二本の軸のどちらか一本の上で考える。ほかの一本の、この軸に対する長さの比の二乗を a とする。」
> EN "Let d = 2 and let a be the square of the ratio of the other axis to this one." → "Let d = 2 and consider either of the two axes. Let a be the square of the ratio of the length of the other axis to that of this one."

**直5．英語版の "agreement"（EN 28 ほか、全体で 16 か所）。** agreement は「合意」や「一致」と読まれやすい。"Agreement 1" は、何かと何かが一致したことにも見える。数学の文では **convention** がふつうで、「選んだもの」という JA 88 の趣旨にも合う。
> "Agreement 1 / 2" → "Convention 1 / 2"
> EN 28 "We make two agreements." → "We adopt two conventions."
> EN 90 "With other agreements the story changes." → "With other conventions the story changes."
> EN 373 "make both agreements" → "adopt both conventions"
> EN 387 "made the two agreements" → "chose the two conventions"
> 残りは "agreement(s)" → "convention(s)" でよい。

**直6．英語版の第 1 節（EN 40）。** "one pair on an axis" は、全体で一対しかないと読める。
> "there may be, besides the centre, one pair on an axis, on either side of the centre [1], [2]" → "there may be, besides the centre, pairs of stationary points on the axes, at most one pair on each axis, its two points lying on either side of the centre [1], [2]"

**直7．英語版の第 5 節（EN 284）。** 四つの数は数値解なので、"explicitly" は強い。日本語は「はっきり出る」。
> "can be given explicitly" → "can be seen clearly"

**直8．「軸の長さで割って」（JA 20、30、335、EN 20、30、331）。** s は半軸で割った値である。英語の "the length of the axis" は、端から端までの長さと読める。
> JA「軸の長さで割って」→「半軸の長さで割って」
> EN "the length of the axis" → "the length of the semi-axis"

**直9．確認の担当が読んだ文献（JA 404、EN 400）。** 実際より少なく書かれている。[7]、[8]、[13] の引用した箇所も、arXiv 版の本文で見た（[7] は 2403.12890、[8] は 2310.19296、[13] は 1703.07013）。三つとも、第 9 節の書き方と合う。
> JA「[5] を確認の担当も読んだ。」→「[5]、[7]、[8]、[13] を確認の担当も読んだ（[7]、[8]、[13] は arXiv の版）。」
> EN "and by the checking role for [5]" → "and by the checking role for [5], [7], [8] and [13] (for [7], [8] and [13], in the arXiv versions)"

## 6. 好み

- 要旨（JA 32、EN 32）：四次元以上について「九次元以上の証明には、独立な確認がまだない」を足すと、要旨だけの読み手にも伝わる。第 8 節の ※ にはっきり書いてあるので、なくても公開の妨げにはならない。
 > EN "(for nine and more dimensions the proof has not yet been checked independently)"
- 第 6 節（JA 321）：「a、b は正の数より大きい」→「a、b は、ある正の数より大きい」。英語は "bounded below by a positive number" で、そのままでよい。
- 第 2 節（EN 90）："only the surface with positive k is counted" → "only the part of the surface where k is positive is counted"
- 要旨（EN 30）："8/3 times the square of that semi-axis" → "8/3 times the square of the semi-axis on that axis"
- 第 6 節（EN 329）："the curvature of the top becomes infinitely sharp" → "the curvature at the top becomes infinite"
- 図 3：左端の輪が、下の文字にほとんど触れている。
- 文献 [12]：検索で出た目録（MaRDI）では、発行の年が 1896 になっている。第 27 巻は 1895〜96 年の会期の巻なので、どちらもありうる。年をもう一度見るとよい。
- 表紙の「草稿」「未公開」、"Draft for checking"、"unpublished" は、公開のときに直す。

## 7. 日本語版と英語版の照合

- 別行の式 20 個、文中の数式、式番号の引用、小数、commit 12 個とその順は、機械で比べて同じだった。英語版の終わりの日本語の要旨は、日本語版の要旨と一字も違わない。
- 定理 1〜4、命題 1、系の仮定と結論、「そのときに限る」（if and only if）、「狭義」（strict / strictly）は、落ちても強まってもいない。
- 意味がずれているのは、必1、直6、直7 だけである。
- 英語版だけにある文（監査の担当が翻訳した、EN 398）は、そのままでよい。

## 8. 自分の担当の書き方

事実と合っている。定理 1〜4 と命題 1 の証明、(9)（前の版の (8)）の級数を使わない証明、系、平面、八次元までの証明、8/3 を定理 1 の課題で自分で出したこと（依頼文に値はなかった）、定理 3 の課題では知っていたこと、表面での二階微分の誤りを見つけたこと、のどれも、自分の commit の中身と合う。足りないのは直9 だけである。

## 9. 要旨と一枚目

証明したことより強く言っている所はない。

## 10. 公開してよいか

**必1 を直せば、日本語版も英語版も、公開してよいと考える。** 英語版は、直5 と直6 も直すことを勧める。これは内部の確認で、査読の代わりにはならない。

## 11. できなかったこと

- Hobson [12] の本文の確認。[6]、[9]、[10]、[11] の原文の確認。[5] の訂正の本文の確認。
- 公開された [1]〜[4] の本文の確認。[4] の定理 1、2、4 は、草稿 v0.23 で見た。
- 四次元以上の、設計の担当の証明の確認。
- 表の commit のうち、ほかの担当のもの 6 個の確認（枝を開かない約束のため）。自分のもの 6 個は、正しい。
