**英語版の確認を完了し、新しいブランチに登録しました。**

- [REVIEW.md — 確認書全文](https://github.com/cotaxxxx/bg-triaxial-family/blob/39b1b1156db55cf5cdea3cfa632c7616d4500ff5/evidence/astra/2026-12-30/WAY_BACK_EN_REVIEW/REVIEW.md)
- ブランチ　`evidence/astra-way-back-en-review-20261230-05d0885`
- **commit　`39b1b1156db55cf5cdea3cfa632c7616d4500ff5`**

指定の commit から分岐し、確認書1ファイルだけが追加されていることと、登録後の全文一致を確認しました。原稿、PDF、指定された保護対象には変更を加えていません。

以下、指摘の全文です。

---

# 『The Way Back to the Ball』英語版確認書

2026年12月30日　設計担当 Codex

依頼書　`2d7167e4fcbd4ac4db5cf3af0cda46458289fd8e`  
対象　`05d0885f2bb913fc17f1104347d97a585fe9c94b`

英語版 Way_back_EN.md と同 PDF 全29頁を、日本語版 Way_back_draft_JA.md v0.21 と照合した。行番号は各 Markdown の先頭を1とし、空行を含む。頁番号は英語版 PDF による。

**判定　修正後の公開を推奨する。**

| 区分 | 件数 |
|---|---:|
| 直しが必要 | 7 |
| 直したほうがよい | 8 |
| 好み | 2 |
| 合計 | 17 |

同じ原因の複数箇所はまとめた。定理の結論を変える必要は見つからなかった。日英に共通する問題も区別して記す。

## 照合結果

- 独立した式49個は、英語の句読点と証明終了記号を除き一致した。式 (1)〜(13)、定理・命題・補題、図1〜4の参照先に番号の取り違えは見つからなかった。
- 行内の数式区切りは日本語516個、英語513個。英219行の \(f\)、395行の \(C,S\)、404・427行の \(C<0\) が通常文字になり、434行では日本語で省略された主語 \(C_i,S_i\) が明記された。差はこの5行で説明できる。添字、符号、指数、定数の転記ミスは見つからなかった。
- 本文の数学的な文の脱落や新しい定理の追加は見つからなかった。英5行の予約 DOI、675行末の翻訳担当、749行以降の日本語題・要旨が英語版固有の主な追加。末尾の日本語要旨は原文の4段落と一致する。英70行では文献 [1] を再掲している。文献19件は改行用の指定を除いて一致し、記録表の commit 13件も同じである。
- 英480行は日486行の端点による定義を保持している。第7節と付録Aでは、対が存在する区間の端での位置の極限を使う。v0.10で問題にした反対側の符号を追加で仮定する必要はない。定理5(b)の全過去での \(S_i<0\)、付録Aの四次元の係数 \(2/[R_0(R_0+1)]\) も保たれている。

## 直しが必要　7件

### A1　1頁、英10・24行、日24行。ページ番号と次元の注意書き

PDFでページ番号の「1」が最終行の “sense” に重なる。

また “read d as 3 throughout” は日本語にもあるが、第6節の平面と付録Aの \(d\ge4\) には使えない。

注を短くし、10行のページ拡張量も調整して再出力する。

**修正案**

> Here \(d\) is the number of dimensions. To follow the main result, picture an ordinary three-dimensional ellipsoid.

### A2　5・20・23頁、英99・559・601行、日99・565・607行。勾配と速度の符号

“along the gradient” は式 (4) と逆向きに読める。

\(\rho=0\) で “the force that moves the shape” と呼んだ式も勾配成分であり、速度はその負。原文にも曖昧さがある。

99行と601行は “along the negative gradient of \(\Phi\)” とし、559行は次のようにする。

**修正案**

> The \(i\)th component of the gradient is \(\pi_i-1/d=(A_i(0)-1)/d\), so the velocity is \(\dot a_i=1/d-\pi_i\).

### A3　6頁、英157行、日157行。幅の下限だけでは有界にならない

“the bounded set of shapes whose width is at least this limit” は下限だけで集合を指定している。

日本語の「有界な範囲」を、直前に得た初期幅による上限で明確にする。

**修正案**

> Write \(W(t)=a_d(t)-a_1(t)\). If its limit were \(w>0\), then \(g_d-g_1\) would have a positive minimum on the compact set of ordered \(a\in H\) with \(w\le a_d-a_1\le W(0)\).

### A4　19頁、英533行、日539行。図4の目盛りと出来事の番号

日本語の①②③が英語で “leaves at 1 … at 2 … at 3” となり、直前に定義した座標値と混同する。

右図の三点は全て \(z_2=2\) 上にある。“passes” には方向も付ける。

**修正案**

> An upward crossing of 1 marks a birth, and an upward crossing of 2 marks an exit. In the right panel, the labels 1, 2 and 3 mark successive crossings of \(z_2=2\). The pair exits, re-enters and exits again.

### A5　20・23頁、英559・617行、日565・623行。命題3の量化

“For the other axes” は他の軸の全てに例があるように読める。

付録冒頭の “ρ has an upper limit” では、上限があるのが非再帰性を保証する範囲だと分からず、三次元も含み得る。両箇所を次の範囲にそろえる。

**修正案**

> For each \(d\ge4\) and every sufficiently large \(\rho\), there is a trajectory on which the pair on the second-longest axis returns to the centre and vanishes. Whether such a bound exists for \(d=3\) remains open.

### A6　20頁、英561行、日567行。勾配差の比較対象

“a long and a short axis” を任意の二軸と読むと、右辺の \(\pi_d-\pi_i\) は一般に大きすぎる。

例えば \(\rho=0\)、\(l_i<l_j<l_d\) では

\[
\pi_j-\pi_i<\pi_d-\pi_i.
\]

545行の対象に合わせる。

**修正案**

> For the longest axis \(d\) and any shorter axis \(i\), the gradient components satisfy \(g_d^{(\rho)}-g_i^{(\rho)}\ge\pi_d-\pi_i\).

### A7　25〜26頁、英669・675行、日677・683行。設計担当の範囲と誤りのあった版

初期設計 `86f41043` の第7節は三次元の表面からの再入を二通りで示した。

現在の定理5の反例全体を設計担当に帰すと675行の分担と合わない。

また “in the same version” の直近は v0.7 だが、球近傍の符号の誤りは v0.2 にあり、v0.7 では修正済み。

669行の担当説明と675行の該当文を次のようにする。

**修正案**

> The design role proved Proposition 1, counted the possible event orders and proved their realisability. It also constructed the original three-dimensional examples of re-entry through the surface by changing either the potential or the metric.

> In draft v0.2, a condition from the design document was missing from the sign argument near the ball at the end of Section 4. The error had been corrected by v0.7.

## 直したほうがよい　8件

### B1　1頁、英10・16〜20行。学生向けの導入

図1の「1、3、5、3、1」は分かりやすい。

一方、停留点の説明は2頁までなく、“such a couple” と “Follow the way into the past” が不自然。実距離と割合の違いを図の直後に示したい。

**冒頭と箇条書きの短縮案**

> Imagine an ellipsoid changing shape at constant volume. At each interior point, we average a measure of how obliquely the lines of sight meet the surface. Where does this average have zero gradient? We call these places stationary points.
>
> Suppose \(d\ge3\) and the semi-axes have distinct lengths.
>
> 1. Stationary points other than the centre appear in pairs on opposite sides of the centre. Their distance from the centre, divided by the current semi-axis length, increases from 0 to 1.
> 2. Trace the full path, including its past. On each axis except the longest, one pair is born at the centre and exits through the surface exactly once. Once gone, it never returns.
> 3. Among these axes, longer axes come first in both the birth order and the exit order.

### B2　7頁、英176行。定理2の存在区間

“only between” は必要条件だけにも読める。327行の証明どおり、区間内で途切れず存在することを言い切る。

**修正案**

> A pair exists on axis \(i\) precisely for times strictly between these two events.

### B3　8頁、英203行。正なのは左辺

“It is also positive” が直前の下界を指すと、\(\dot a_i=0\) のとき下界は0である。後続の証明は正しい。

**修正案**

> If \(\dot a_i>0\), the lower bound is positive. If \(\dot a_i=0\) and the shape is not a ball, the inequality is strict, so \(\partial_t A_i(s)>0\) in this case too.

### B4　13〜14・18〜19・25頁、英393・427・505・527・651行。軸の番号と対数差

“from the longer side” は最長軸を含めて数えそうになる。“differences between axes” は実長差とも読める。

393・427行を次のようにし、後の三か所も “absolute differences between log semi-axis lengths” にそろえる。

**修正案**

> Exclude the longest axis and number the remaining axes in decreasing order of length. Axis \(j\) in this numbering is axis \(d-j\) in the original numbering. Its logarithmic gap from the longest axis is \(a_d-a_{d-j}=x_1+\cdots+x_j\).

### B5　16〜18頁、英480・503行。端点の左右と過去の区間

用語を定める箇所なので、どちらの端で何が起こるかを明記する。“on the side of the past” は連結成分を指定する表現に替える。

**修正案**

> At the left endpoint, the pair is born if it approaches the centre and re-enters if it approaches the surface. At the right endpoint, it vanishes if it approaches the centre and exits if it approaches the surface.

> Let \(\tau\) be the right endpoint of the connected component of \(\{t<0:S_i(t)<0\}\) containing all sufficiently negative times.

### B6　21頁、英575行、日581行。尤度の符号

[17] の要旨にも “convexity of log-likelihood functions” とある。一方、[18] の式 (3) は負号付きの規格化を明記する。原文に沿った訳だが、この論文で最小化する量を明記したい。点ごとの関数とその平均も区別できる。[ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0047259X04000193?utm_source=chatgpt.com)

**修正案**

> Auderset, Mazza and Ruh [17] studied maximum likelihood estimation for angular Gaussian distributions. In the convention of [18, Eqs. (3)–(4)], the objective to be minimised is a normalised negative log-likelihood. In the real case with \(r=1\) and uniform directional data, evaluating this objective at \(L^2\) and \(L^{-2}\) gives the two terms of \(\Phi\), in reverse order.

### B7　23頁、英597行。数え上げの対応

“the pair born first leaves first” は最初の一対だけの条件とも読める。

入れ子のない対応との一対一関係は、同時刻を除き、任意の二対で順序が保たれる場合である。

**修正案**

> When the event times are distinct, the orders in which every earlier-born pair exits before every later-born pair correspond exactly to nonnesting matchings of \(2n\) ordered points.

### B8　26頁、英675行。確認時点と独立性

v0.10 の確認時点では計量は第2節で、現在の付録Bに相当する。

“these are AIs of the same lineage” は直前の設計担当まで含むように読める。提案と最初の監査の関係を明示する。

**修正案**

> The proposal and its initial check came from separate Claude conversations. The design role then checked Theorem 5, Proposition 3 and the metric discussion in Section 2 of v0.10 (now Appendix B). These checks were internal. The paper has not undergone external peer review.

## 好み　2件

### C1　2〜3頁、英32・44・46行

題名の “the way back” は残し、数学的な道を指す文では “path” を使うと自然である。

**修正案**

> We extend this path both backwards and forwards in time.

### C2　14頁、英417行

“solving the actual way back” では解く対象が曖昧である。

**修正案**

> We obtained all five examples by numerically integrating the flow equation. The figure illustrates the result.

## 設計担当の記録と確認範囲

初期設計 `86f41043`、v0.2 の記録 `a76ab930`、v0.7 の記録 `691eef39`、v0.10 の確認 `506e715b` を照合した。

命題1、順序の数え上げと実現、命題2の原案と必要十分条件への強化、定理6の一族、v0.10の三項目の確認は設計担当の記録と合う。

定理6で異なる道が現れることの全次元証明は、英675行で確認担当に帰されている。相手の確認書は参照していない。モデルの厳密な版名は上記の数学記録から独立に認証できない。

B6 の照合先は文献17の要旨と文献18の式 (3)〜(4) および命題1。今回の確認は翻訳・表示・担当記録の照合であり、全引用文献の再査読や作図の再計算は含まない。原稿と PDF は変更していない。

---

**総評**

英語版は、数学的な骨格をよく保持しています。特に、命題2の必要十分条件、定理3の全順序の実現、定理5の二種類の反例、命題3の漸近評価は、英語版でも維持されています。

今回の修正で優先するのは、勾配の符号、命題3の適用範囲、図4の説明、AIの研究分担の正確さです。主定理を組み直す必要はありません。