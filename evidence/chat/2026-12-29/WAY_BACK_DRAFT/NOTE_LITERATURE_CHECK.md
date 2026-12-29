# 文献の照合（監査の担当）　2026-12-29

報告：LITERATURE_PERPLEXITY_AS_RECEIVED.txt。書誌は Crossref の記録で照らした。中身は、要旨までのものが多い。

使ったもの（題、著者、誌名、巻、頁が合う）：Tyler 1987（Ann. Statist.）、Furstenberg 1963、Osborn 1945、Di Fratta 2016、Andrews 1996、Huisken 1984、Domokos 2015、Chung–Ombao 2021、Stanley 2015。Angenent 1988 は、記録に著者名がなく、題、誌名、頁だけを照らした。監査の担当が足したもの：Tyler 1987（Biometrika 74、角度中心ガウス分布）。

報告の誤り：
- "Volume Preserving Centro-Affine Normal Flows" の著者は R. McCoy ではなく M. N. Ivaki と A. Stancu、頁は 671–685。本文では使わなかった。
- Proc. R. Soc. A 472, 20160197 の著者は G. Di Fratta（報告では不明とされた）。
- リンクの多くが、別の文献のものだった。DOI だけを使った。
- 「Furstenberg：E log‖Lξ‖ は一つの行列の最大 Lyapunov 指数」は不正確。独立な回転をはさんだ積の指数である。
- 「Kullback–Leibler 型の量とは一致しない」は、ガウス分布どうしの場合の話。**向きの分布**で見ると、dΦ は、一様分布と角度中心ガウス分布の、対称にした相対エントロピーに、ちょうど等しい。

新しく本文に入れた二つの等式（監査の担当の手計算。独立の確認はまだない）：
1. dΦ = KL(ACG‖一様) + KL(一様‖ACG)。
2. Φ = λ_1 − λ_d（積 LO_n…LO_1 の最大と最小のリアプノフ指数の差）。
数値：半軸 (0.5, 1.1, 2.3) で、1 は 1.2962 と 1.2968（乱数 400 万点）、2 は 0.4321 と 0.4294（6 万回の積）。
