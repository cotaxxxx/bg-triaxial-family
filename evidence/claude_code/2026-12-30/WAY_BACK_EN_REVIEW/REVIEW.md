# 「球への帰り道」英語版の確認　2026-12-30

- 対象：commit `05d0885f2bb913fc17f1104347d97a585fe9c94b` の `evidence/chat/2026-12-29/WAY_BACK_DRAFT/en/`
  - `Way_back_EN.md`（SHA-256 `259e37fb0cb396c16f163a1649ae6ed82d44adcf7a7d58e14ae0a5d5846f4a98`）
  - `Way_back_EN.pdf`（29 ページ、SHA-256 `a9d8201f4ea71ff00846678a0187ca4a84edf89c38df4c8879b10cb267aeb757`）
- 比べた原文：同じ commit の `Way_back_draft_JA.md`（v0.21、SHA-256 `2ab277e7748f56348768e2962e8c8a83929a18ad774c8ba1c3d01f32652d0433`）
- 担当：Claude（Claude Code）。対象のファイルは書き換えていない。

## 0. この確認の立場

- この会話は、第 0.7 版を読んで計量の説明と定理 5 の拡張を提案し、第 0.9 版で定理 5 (b) の飛躍と命題 3 を示した会話であり、強めた命題 2 を確認した会話でもある。英訳はしていない。
- 今回の依頼のあと、`chat_checks`、名前に AUDIT のある文書、相手の確認書は開いていない。以前の確認の担当の報告書も開いていない（見たのは commit の日付、件名、末尾の行、ファイル名だけ）。
- 第 0.7 版の査読のとき（禁止の前）に、`chat_checks/NOTE_RHO_RANGE.md` と `JUDGE_DECISIONS.md` を開いている。

## 1. 結論と件数

| 種類 | 件数 |
|:--|:-:|
| 直しが必要 | 5 |
| 直したほうがよい | 11 |
| 好み | 10 |

**数学の意味、条件、主張の強さが変わった所は、定理、命題、補題、証明の中には見つからなかった。文の抜けも見つからなかった。** 「直しが必要」の 5 件は、図の説明の読み違え 1 件、進め方の節の事実 2 件、データの表 1 件、組版 1 件である。N2、N3 は日本語版にも同じ問題がある。N4 は、図 1 のコードについて日本語版にも当てはまる。

## 2. 直しが必要

**N1. 図 4 の説明の「1、2、3」が、目盛りの 1、2 と衝突している。**
同じ説明の中で、目盛りが 1 を越えると「生まれる」、2 を越えると「抜ける」と書いたあとに、"The pair on the middle axis leaves at 1, returns from the surface at 2, and leaves again at 3." とある。日本語版は ①②③ で区別していた。英語では「目盛り 1 で抜ける」と読め、直前の文と逆になる。
案："The pair on the middle axis leaves at the first marked point, returns from the surface at the second, and leaves again at the third (the numbers beside these points give their order; they are not values of the scale)."
図の中の "1 leaves"、"2 returns"、"3 leaves" は、(i)、(ii)、(iii) などに替えると、なおよい。

**N2. 強めた命題 2 を確かめた担当の書き方が、事実と合わない。**
本文は、強めた命題 2 を確かめたのを "The checking role"、第 0.7 版と第 0.9 版を読んだのを "A Claude (Anthropic) in another conversation" と、別の担当のように書いている。実際は同じ会話である。`bde58e111b5f…` と `fb55a86c6ae1…` の commit は、末尾の Claude-Session の行が同じで、この会話のものである。以前の確認の担当の commit は、別の会話のものである。なお「命題 2 は提案していない」「前の版でこの証明を読んでいた」の二つは、正しい。
案（"The checking role, which had not proposed it, … earlier version." を消し、"… supplied both the way to close it and Proposition 3." の次に置く）："The same conversation also checked the strengthened Proposition 2, which it had not proposed: it proved the part on the sign by another route and checked the proof in the manuscript line by line. It had, however, read this proof in an earlier version."
表の行 `bde58e1…` も "check of the stronger Proposition 2 by the same Claude in another conversation" とし、`fb55a86…` の行の次に置く。

**N3. "in the same version" が、違う版を指してしまう。**
"The end of Section 4 in the same version contained an error about signs near the ball" の直前に出てくる版は、第 0.7 版と "an earlier version" である。誤りがあったのは第 0.2 版で、草稿の履歴では、第 0.2 版の文に成分の順の条件がなく、第 0.3 版で直っている。日本語版の「同じ版」も、第 0.8 版で文を差し込んだときから、指す先がずれている。
案："The end of Section 4 in version 0.2 contained an error about signs near the ball: …"（日本語版は「第 0.2 版の第 4 節の終わりには」）

**N4. データの表の "code of the figures" の commit に、この英語版の図のコードがない。**
`5c660677b2d5…` の `figures.py` は日本語の図のコードで、図 1 を描く部分も、まだない。英語版の図は `en/figures_en.py` で描かれ、これは `fbe80107643892ffe2302974c3c1ba7b5c2a2de0` で入った。
案：`| code of the figures (en/figures_en.py) | fbe80107643892ffe2302974c3c1ba7b5c2a2de0 |`。日本語版は、図 1 のコードが入った `928586631a609f23cad3a96d4d71a2613c332ae2` にする。

**N5. PDF の 1 ページ目で、ページ番号が Note の最後の行に重なっている。**
"makes sense" の "sense" の上に "1" が印字されている。`\enlargethispage{3\baselineskip}` で本文が下の余白まで伸びたためである。ほかの 28 ページに重なりはない。
案：題の上の空きを詰める（`titling` の `\droptitle` など）。日付の行を短くして "(reserved)" の折り返しをなくすと、さらに一行空く。いちばん小さな直しは、1 ページ目を `\thispagestyle{empty}` にすること。

## 3. 直したほうがよい

**R1. 第 2 節 (4) の前と第 9 節 "along the gradient of Φ"。** (4) は −∇Φ で、第 7 節と付録 A は "negative gradient" と書いている。英語の "along the gradient" は、増える向きに読まれやすい。
案："along the negative gradient of Φ with respect to the ordinary inner product"、第 9 節は "the way back along the negative gradient of the central value Φ"。

**R2. 1 ページ目の 3 と要旨 "Both the births and the exits begin with the longer axes"。** 「長い軸から順に」が「長い軸で始まる」に弱まり、最短軸まで順に進むことが伝わりにくい。
案："Births and exits both proceed in order from the longer axes to the shorter ones."

**R3. 1 ページ目の 2 "is born only once and leaves only once"。** "only once" は「多くて一度」とも読める。要旨と定理 2 は "exactly once" である。
案："a pair is born exactly once and leaves exactly once"。第 1 節の Plan と第 9 節の "only once" も同じ。

**R4. 1 ページ目の Note "Everything then makes sense as a story about ordinary ellipsoids."** 日本語版に「すべて」はない。命題 3 は d ≥ 4、定理 4 は d = 2 なので、"Everything" は言い過ぎになる。
案："The text then reads as a story about ordinary ellipsoids."

**R5. 1 ページ目に、停留点の説明がない。** 学生は最初の問いの "stationary points" で止まりやすい。説明は第 1 節まで出てこない（日本語版も同じ）。
案（最初の段落の終わりに）："(Give each interior point a number, the average obliqueness of the lines of sight to the surface. The stationary points are the valley floors and passes of the landscape formed by these numbers.)" 1 ページに収めるには、N5 の直しと一緒に行う。

**R6. 定理 3 の前置き "The possible orders are as many as stated below, and every one of them does occur."** 英語として不自然で、数が後ろで決まることが読み取りにくい。
案："The number of possible orders is given below, and every one of them does occur."

**R7. 定理 3 の 2 "When simultaneous events are counted as different orders"。** 「出来事を並び方として数える」と読める。数えるのは、同時の出来事を含む並び方である。
案："When orders with simultaneous events are counted as separate orders, there are at most …"

**R8. 第 5 節の (13)。** "From $|\dot D_i|\le2$ and (7)," のあとに主語と動詞がなく、式の終わりの句点もない。
案："From $|\dot D_i|\le2$ and (7) we get" とし、(13) の終わりに "." を付ける。

**R9. 第 7 節 "the island with the largest number"。** 何の個数か分からず、island もこの論文では説明していない。
案："the island (connected region of shapes, in the sense of [1]) with the largest number of stationary points"。[1] での意味と合うかは、著者が確かめてほしい。

**R10. 第 7 節 "Is the rule of this paper the only special one? It is not."** 「特別なものの中で唯一か」と読め、問いがずれる。
案："Is the rule of this paper, then, the only one without return? It is not."

**R11. 進め方の節の最後。** 訳した担当だけが書かれている。この確認を載せるなら、担当を N2 と同じ呼び方にする。
案（"… by the audit role." の次に）："It was checked against the Japanese text by the Claude in another conversation mentioned above."

## 4. 好み

- **P1.** 第 1 節 "That there is no turning back is not a matter of course." → "It is not obvious that there is no turning back."
- **P2.** 第 1 節 "What is proved are the theorems, the propositions and the lemmas." → "The theorems, propositions and lemmas are proved."
- **P3.** 図 1 "The dots are the stationary points" → "The marks are …"。最短軸の対は四角である（日本語版も「点」）。
- **P4.** 第 2 節 "Both sum to 1." → "Each family of shares sums to 1."
- **P5.** 1 ページ目と第 1 節 "Take three or more dimensions, and let all semi-axes have different lengths." → "In three or more dimensions, suppose that all semi-axes have different lengths."
- **P6.** 命題 2 の証明 "no other way can arrive at b = 0 in finite time" → "no other path can reach b = 0 in finite time"。"no other way" は「ほかに方法がない」と読める。
- **P7.** 第 5 節 "On one and the same shape" → "For any given shape"。第 6 節 "a long, thin spheroid" → "a prolate spheroid"（あとに "long and thin" を添えてもよい）。
- **P8.** 第 8 節 "A study of the number of critical points while the shape moves is Domokos [5]." → "Domokos [5] studied how the number of critical points changes while the shape moves."
- **P9.** 第 8 節 "So $\bar\pi_i$ is the second derivative in the direction of the i-th axis with the sign reversed." → "… is minus the second derivative of $\mathcal N$ in the direction of the i-th axis."
- **P10.** 組版。図 1 と図 4 が左に寄っているので、中央にそろえる。データの表は、二行以上の項目の間に空きがなく、区切りが見えにくいので、行間を少し足す。

## 5. 確かめたこと

| 項目 | 結果 |
|:--|:--|
| 本文の読み比べ | 全文を日本語版と並べて読んだ。文の抜けは見つからなかった |
| 別行の式 | 49 対 49。違いは、文末の句読点と証明の終わりの印だけ |
| 文中の `$…$` の式 | 機械で比べた。違いは書き方だけ（補題 1 の f、第 5 節の C、S、C < 0） |
| `$` の外の式と数 | 機械で比べ、違いの出た所は目で見た。写し間違いは見つからなかった |
| 定理、命題、補題、図、節、式の番号 | 食い違いなし。数の差は "Theorems 1 and 2" のような複数形による |
| 文献の番号 | 本文での引用に食い違いなし |
| commit の番号 | 13 個とも日本語版と同じ（中身が合わないものは N4） |
| DOI | 文献の 18 個は doi.org で解決する。本論文の `10.5281/zenodo.25768527` は、まだ解決しない（予約中なので当然。公開後に確かめる） |
| PDF | 29 ページ。フォントはすべて埋め込み。重なりは 1 ページ目だけ（N5） |
| 終わりの日本語の題と要旨 | 要旨は日本語版と一字も違わない |

日本語版より正確になった所：要旨の "at most one pair on each axis"（日本語版は「一対ずつ」）、第 4 節の "is not shrinking"（ȧ_i ≥ 0。日本語版は「伸びている」）。どちらも英語のままでよい。

## 6. 私の役割についての記述

| 記述 | 結果 |
|:--|:--|
| 第 0.7 版を読み、計量の説明と、定理 5 を全次元と中心の側へ広げることを提案した | 正しい |
| 第 0.9 版を読み、定理 5 (b) の飛躍を一つ見つけ、埋め方と命題 3 を示した | 正しい |
| 強めた命題 2 を、提案していない立場で、符号を別の道筋で証明し、一行ずつ確かめた。前の版で読んだあとである | 内容は正しい。担当の呼び方が違う（N2） |
| 設計を開く前の答え、設計の確認、第 0.2 版、第 0.3 版、第 0.6 版第 8 節の確認、定理 6 の「違う道」の証明、[4]、[5]、[13] を読んだこと | 別の会話の仕事で、私は請け合えない。commit があることだけを見た |
| 監査、設計、文献、外の読み手についての記述 | 私の役割の外なので、日本語版と同じ内容であることだけを見た |

参考：以前の確認の担当の commit も、Claude-Session の行が二つに分かれる（`1c5252b…`、`17de6a1…`、`e9a2619…` と、`9c33517…`、`25b15dd…`）。「確認の担当」が一続きの会話だったかは、著者が確かめてほしい。
