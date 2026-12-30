**既知と見るべきもの：** R1 の対数核の Mellin 係数（cos 因子の部分）、R2 の「境界を通過する／境界で対が生成・消滅する」という分岐類型。R4 にも多面体の面関数の対数特異性という既知の構造がある。R1〜R6 全体と一致する既知定理は確認していない。  
**近いものがある結果：** R1・R4 の平らな点での切断面積の指数、R2・R3 の非滑らかな分岐、R4 の多面体の Guillemin ポテンシャルおよび超平面配置、R5・R6 の同じ超楕円体族を使う表面安定性研究。  
**この検索範囲で見つからなかったもの：** 角エネルギー F 自体に対する R1 の両側漸近定理、R2 の閾値 p=4（一般次元の 2(d−1)）、R3 の両側距離比と速度、R4 の F の特異性の係数・外部全平面での主張、R5・R6 の停留点数と臨界指数・数値。

# Dig 文献調査報告 — 表面で生まれて、中と外に分かれる

2026-12-30 (JST)／依頼者：Judge・監査担当／対象：REQUEST_DIG_LITERATURE.md の R1〜R6、問い1〜6。

## 調査の扱い

- 文献調査に限定。提示された F または R1〜R6 の証明・検算・妥当性判定は行っていない。研究PCの実行、原稿の作成もしていない。
- まず Q1〜3、次いで Q4〜6 を探索。既知リストの6報は新規候補として重複報告しない（引用の経路としてのみ言及）。英語を中心に、日本語・ドイツ語・フランス語・ロシア語の検索語も補助的に使用。Perplexity との直接連携は使用していない。
- DOI または arXiv の識別子で書誌を照合したものを中心に掲載。DOI のリダイレクト自体が取得できない場合も、同じ DOI が付いた出版社のページまたは公開版・著者版の本文で書誌を確認したものはその取得先を記す。公式の変換表など DOI のない資料は別種の参考資料と明記。「本文」は該当する節・式を読んだ意味であり、論文全体の逐語精読とは限らない。
- 引用の優先度：「必ず」＝該当部分を論文で先行研究として位置づける場合の優先候補。「できれば」＝類例や背景。「不要」＝調査の枝として有用だが、本稿の直接の先行研究として採用する必要は薄い。研究の正誤・新規性を判定するものではない。
- p は依頼書の平らさ・超楕円体の指数。文献内で別の記号、別の指数を使う場合は区別する。重力や他のポテンシャルの平衡点を F の停留点と同一視しない。

## 問1　平らさの次数による分岐型の変化／閾値4

| 文献（DOI・リンク） | 読んだ深さと箇所 | 同じ所 | 違う所 | 引用 |
|---|---|---|---|---|
| Luca Brandolini, Leonardo Colzani, Bianca Gariboldi, Giacomo Gigante, Giancarlo Travaglini, *Discrepancy for convex bodies with isolated flat points*, Rev. Mat. Iberoam. **36** (2020), 1597–1626. [DOI 10.4171/RMI/1177](https://doi.org/10.4171/RMI/1177), [出版社](https://ems.press/journals/rmi/articles/16742), [arXiv:1807.07059](https://arxiv.org/abs/1807.07059) | 本文、arXiv版 Theorem 4（pp.3–4）、Proposition 13（p.13）、Proposition 15（pp.15–16） | 平坦次数 γ の点で、横断面積を S(t)=t^((d−1)/γ) G(t^(1/γ)) とする型が明記され、Prop.15 では G(0) が正定値二次形式で定まる楕円体の (d−1) 次元体積となる。R1の 2/p に対応する指数を扱う。丸い点の曲率依存にも近い。 | 対象は固定方向で切った断面積と指示関数の Fourier 変換・格子点誤差。本件は動く接平面からの符号付き距離の対数積分。Theorem 4 の境界 γ=d+1 は3次元で数値4になるが、一般の 2(d−1) とは別であり、停留点分岐の定理ではない。 | **必ず** |
| Michael Greenblatt, *Convexity, Fourier transforms, and lattice point discrepancy*, J. Funct. Anal. **289** (2025), 111109. [DOI 10.1016/j.jfa.2025.111109](https://doi.org/10.1016/j.jfa.2025.111109), [arXiv:2402.16636](https://arxiv.org/abs/2402.16636) | 本文、arXiv版 Theorems 1.3–1.4, (1.7)–(1.8), pp.4–6 | 凸曲面上の薄い slab の面積評価と Fourier 減衰指数 0<α<1 の対応を扱う。R1の面積指数から積分漸近に移る着想に関連。 | 対数核、内外の cos 比、平衡点の個数を扱っていない。 | できれば |
| Yves Colin de Verdière, *Nombre de points entiers dans une famille homothétique de domaines de Rⁿ*, Ann. Sci. École Norm. Sup. (4) **10** (1977), 559–575. [DOI 10.24033/asens.1337](https://doi.org/10.24033/asens.1337), [Numdam原本・書誌](https://www.numdam.org/item/ASENS_1977_4_10_4_559_0/) | 本文、§3.A, Prop.3.1 | 曲率の零点の最大次数 k により、指示関数の Fourier 変換の減衰 τ^(−1−1/(k+2)) などを評価する。フランス語の先行研究。 | 主題は格子点誤差。曲率の零点次数 k と本件の平らさ p を同じ記号・意味で扱わない。停留点の分岐ではない。 | できれば |

**判定（文献の近さ）：** 面積・断面積のべき指数は先行研究がある。閾値4による通過と対生成の切替えを述べた文献は見つからなかった。Brandolini らの γ=d+1 と本件の数値4の一致は、量と次元依存性が異なるので同じ定理としては引用しない。

## 問2　対数核の両側漸近、cos(πα)

| 文献（DOI・リンク） | 読んだ深さと箇所 | 同じ所 | 違う所 | 引用 |
|---|---|---|---|---|
| NIST Digital Library of Mathematical Functions（F. W. J. Olver ら編）, Chapter 1, §1.14 *Integral Transforms*, [Table 1.14.5 Mellin transforms](https://dlmf.nist.gov/1.14#T5)（オンライン公式表、DOI/arXiv なし） | 本文、表1.14.5 | 今回の内外対数核と直接対応する ln(1+x)、ln&#124;(1+x)/(1−x)&#124; の Mellin 変換が載る。cos(πα) を生む三角関数の係数の部分は古典公式の範囲。 | 表は純粋な核の積分公式で、m(v) の漸近からの移行や F の幾何学的漸近を定理化したものではない。 | **必ず** |
| Nicholas H. Bingham, Akihiko Inoue, *Extension of the Drasin-Shea-Jordan theorem*, J. Math. Soc. Japan **52** (2000), 545–559. [DOI 10.2969/jmsj/05230545](https://doi.org/10.2969/jmsj/05230545), [J-STAGE](https://www.jstage.jst.go.jp/article/jmath1948/52/3/52_3_545/_article/-char/en), [本文](https://www.jstage.jst.go.jp/article/jmath1948/52/3/52_3_545/_pdf/-char/en) | 本文、§1、pp.545–546、(1.1)–(1.4) | 正則変動する f の Mellin 畳込みで、適切な条件下で漸近係数が核の Mellin 変換値になるという Abel 型の背景を明記。符号変化する核も研究対象になる。 | 論文の主結果は逆向きの Mercerian 問題を拡張するもの。今回の対数核をそのまま扱った定理ではなく、適用条件の照合は別途必要。 | **必ず**（正則変動の説明に） |
| N. H. Bingham, C. M. Goldie, J. L. Teugels, *Regular Variation*, Cambridge UP, Encyclopedia of Mathematics and its Applications 27 (1987). [DOI 10.1017/CBO9780511721434](https://doi.org/10.1017/CBO9780511721434) | 出版社の書誌・目次（Ch.4, pp.193–258; Ch.5, pp.259–283）、上記 Bingham–Inoue §1 の引用を確認。定理本文への直接アクセスは未確認。 | Abel 型・Tauber 型の一般論の標準参照先。 | 本書の個別定理が今回の外側対数特異点を含む条件で適用可能かは、本文未確認なので断定しない。 | できれば（本文を確認してから） |
| Matthias Langer, Harald Woracek, *Karamata’s theorem for regularized Cauchy transforms*, Proc. Royal Soc. Edinburgh A **155** (2025), 1431–1491（online 2024）. [DOI 10.1017/prm.2023.128](https://doi.org/10.1017/prm.2023.128), [出版社本文](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/karamatas-theorem-for-regularized-cauchy-transforms/ABA8623327863300AD92FA45C94E2CC5) | 本文、§1 の (1.1)–(1.2) と定理5.1の説明 | 測度の分布関数の正則変動と正則化 Cauchy 変換の漸近を Abel/Tauber 定理で結ぶ。 | 主結果は無限遠への半平面内・非接線的な漸近。実軸の対数核の特異点を横切った値を、m(v) の単なる漸近だけから評価する定理としては確認していない。 | できれば |
| Serge Colombo, Jean Lavoine, *Transformations de Laplace et de Mellin. Formulaires. Mode d'utilisation*, Mémorial des sciences mathématiques **169** (1972). [Numdam原本](https://www.numdam.org/item/MSM_1972__169__1_0/)（DOI/arXiv 未確認、公式アーカイブ ID で実在確認） | 本文、Mellin 変換表の対数関数欄（印刷頁142付近） | 対数関数・対数比の積分変換の古典表。フランス語の資料。 | 幾何学的な F や停止点に関する議論ではない。 | できれば（歴史的補助） |

**最も引用に適した一つ：NIST DLMF Table 1.14.5。** 当該表には Mellin 変換の定義 ∫ x^(s−1)f(x) dx に対して、ln(1+x) の変換 π csc(πs)/s（−1<Re s<0）、ln&#124;(1+x)/(1−x)&#124; の変換 π tan(πs/2)/s（−1<Re s<1）が明記されている。純粋な内外の核の係数としての cos(πα) はこの既知の対数核の組と同じ構造である。幾何学的漸近の定理を引用するなら、これとは別に Bingham–Inoue (1.1)–(1.4) が近い。

**重要な区別：** 正則変動の一般定理には核の可積分条件などがある。m(v) が漸近形を持つという記述だけで、実軸上の外側対数特異点における局所的な積分の制御まで保証されるという記載は確認できなかった。α=1/2 のように主係数がゼロとなる場合の次項も、上の変換表だけで与えられるわけではない。これは文献の適用範囲についての留保であって、R1 の検算ではない。

## 問3　動く基点に対する ∫h log h dS、外への拡張

特に近い別分野：トーリック幾何学の **Guillemin symplectic potential（標準シンプレクティック・ポテンシャル）**。多面体の面を定義する正のアフィン関数の和に h log h と同じ形が現れる。

| 文献（DOI・リンク） | 読んだ深さと箇所 | 同じ所 | 違う所 | 引用 |
|---|---|---|---|---|
| Victor Guillemin, *Kaehler structures on toric varieties*, J. Differential Geometry **40** (1994), 285–309. [DOI 10.4310/jdg/1214455538](https://doi.org/10.4310/jdg/1214455538), [DOI付き公開本文](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-40/issue-2/Kaehler-structures-on-toric-varieties/10.4310/jdg/1214455538.pdf) | 本文、§3 の (3.13)・Theorem 3.4、§4 の (4.19) 付近で G=(1/2)Σ l_k log l_k、§5 冒頭の G の微分 | 同じアフィンな面の距離関数に l log l を施し、基点を動かすポテンシャルとして使う。勾配の各項も log l。面境界の特異性の最も近い先行例。 | Delzant 多面体の内部での原始格子法線を持つ面関数。今回の面積重みを指定した積分ではない。外部に l log&#124; l&#124; を延長して全空間の停留点を数える論文ではない。 | **必ず** |
| Miguel Abreu, *Kähler geometry of toric manifolds in symplectic coordinates*, 2003（プレプリント2000）. [arXiv:math/0004122](https://arxiv.org/abs/math/0004122), [著者版本文](https://www.math.ist.utl.pt/~mabreu/preprints/symp-coords.pdf)（DOI 未確認） | 本文、§2.3, (2.7)–(2.8), Theorem 2.5 (Guillemin), Theorem 2.8 | Guillemin の面関数 l_r と標準ポテンシャルを明示。h log h と同型の多面体内部の量を直接参照できる。 | 内部の正値・Hessian の正定値条件のもとに使う。外部の符号付き面積重みおよび F 全体ではない。 | **必ず**（Guillemin 原典とどちらか／併記） |
| K. J. Böröczky, E. Lutwak, D. Yang, G. Zhang, *The log-Brunn–Minkowski inequality*, Adv. Math. **231** (2012), 1974–1997. [DOI 10.1016/j.aim.2012.07.015](https://doi.org/10.1016/j.aim.2012.07.015), [出版社本文](https://www.sciencedirect.com/science/article/pii/S0001870812002654), [著者版](https://www.renyi.hu/~carlos/log-brunn-minkowski-planar-pub.pdf) | 本文、(1.5), (2.5), (2.6), (2.8), Theorem 1.4 | 正規化錐体積測度による log(h_L/h_K) の平均。同じ正の支持関数の対数と錐体積重みの組合せで、L が単位球なら −log h_K の平均を含む。 | 2体の比較の不等式（原点対称の仮定、平面での証明）が中心。外部基点、符号付き拡張、F の停留点の研究ではない。 | **必ず** |
| Zhongwen Tang, Jin Li, Gangsong Leng, *SL(n) contravariant function-valued valuations on polytopes*, Adv. Appl. Math. **157** (2024), 102693. [DOI 10.1016/j.aam.2024.102693](https://doi.org/10.1016/j.aam.2024.102693), [arXiv:2403.12890](https://arxiv.org/abs/2403.12890) | 本文、arXiv版 p.2（錐体積測度の定義）、pp.2–3 の関数値 valuation の式 | 原点を含まない多面体 P を許し、dV_P=(1/n)h_P dS_P が signed measure になると明記。外部基点の重みの定義に直接一致する。 | 主題は valuation の分類。Q3 の ∫h log&#124; h&#124; dS を外部点の関数として解析する定理は当該箇所では確認していない。 | **必ず** |
| Pengfei Guan, Lei Ni, *Entropy and a convergence theorem for Gauss curvature flow in high dimension*, J. Eur. Math. Soc. **19** (2017), 3735–3761. [DOI 10.4171/JEMS/752](https://doi.org/10.4171/JEMS/752), [arXiv:1306.0625](https://arxiv.org/abs/1306.0625), [出版社本文](https://ems.press/content/serial-article-files/32260) | 本文、Lemma 2.1–2.2, (2.2), p.3740 | 基点を動かした支持関数の log の球面平均を最大にする一意の内部 entropy point を定義し、その停留条件を与える。 | 測度は球面の一様測度で h を掛けない。基点の定義域は内部。F の停留点と同じものではない。 | **必ず** |
| Nicolas J. Cerf, Anaelle Hertz, Zacharie Van Herstraeten, *Complex-valued Wigner entropy of a quantum state*, Quantum Stud. Math. Found. **11** (2024), 331–362. [DOI 10.1007/s40509-024-00325-8](https://doi.org/10.1007/s40509-024-00325-8), [arXiv:2310.19296](https://arxiv.org/abs/2310.19296) | 本文、§IV.1, (29)–(31)、とくに式(30)（[arXiv v2 HTML](https://arxiv.org/html/2310.19296v2) と出版社版） | 負をとる Wigner 関数に Shannon 型 entropy の実部として −∫W log&#124; W&#124; を使う。符号付き log の integrand 自体が同型。 | 位相空間の準確率分布を対象とした量で、支持関数・凸体外の基点の関数ではない。 | できれば |
| Sébastien Bubeck, Ronen Eldan, *The Entropic Barrier: Exponential Families, Log-Concave Geometry, and Self-Concordance*, Math. Oper. Res. **44** (2019), 264–276. [DOI 10.1287/moor.2017.0923](https://doi.org/10.1287/moor.2017.0923), [arXiv:1412.1587](https://arxiv.org/abs/1412.1587)（プレプリント題名は *The entropic barrier: a simple and optimal universal self-concordant barrier*） | 本文、arXiv版 Introduction と主定理 | 凸体内の点に対するエントロピー型の障壁関数を扱う。 | 一様体積測度の log-Laplace 変換の Fenchel 双対（Cramér変換）が定義であり h log h ではない。universal barrier も別の障壁。外部延長は主題でない。 | 不要（比較なら可） |

問い3の結論：**正の側の多面体近縁量、符号付き錐体積測度、負を許す h log&#124; h&#124; 型のエントロピーはそれぞれ先行する。** ただし今回と同じ面積重みで、符号付き支持関数 entropy を基点の全空間で解析した定理は見つからなかった。Guillemin の式は内容上とくに近いので、単にログ障壁を引用するより優先したい。

## 問4　Hölder 型のとがりを持つ分岐

| 文献（DOI・リンク） | 読んだ深さと箇所 | 同じ所 | 違う所 | 引用 |
|---|---|---|---|---|
| D. J. W. Simpson, *A general framework for boundary equilibrium bifurcations of Filippov systems*, Chaos **28** (2018), 103114. [DOI 10.1063/1.5037947](https://doi.org/10.1063/1.5037947), [arXiv:1804.11036](https://arxiv.org/abs/1804.11036) | 本文、§3, (10)–(11), Lemma 3, Fig. 3, arXiv版 p.5 | α_L α_S の符号で persistence と nonsmooth fold を分類する。境界に接する解の枝を admissible/virtual に分ける枠組みは R2 に極めて近い。 | 片側が sliding 上の擬平衡点で、枝の展開はパラメータ一次のもの。F の勾配の非 Lipschitz 型 &#124;e&#124;^a（0<a<1）と両側係数 cos(πα)、内外距離比は含まれない。 | **必ず**（既知の Simpson 2025 と区別して） |
| M. di Bernardo, C. J. Budd, A. R. Champneys, *Normal form maps for grazing bifurcations in n-dimensional piecewise-smooth dynamical systems*, Physica D **160** (2001), 222–254. [DOI 10.1016/S0167-2789(01)00349-9](https://doi.org/10.1016/S0167-2789(01)00349-9), [出版社](https://www.sciencedirect.com/science/article/pii/S0167278901003499) | 要旨・出版社の結論の抜粋。詳細な定理本文は未確認。 | 境界に接する周期軌道の局所写像に平方根または3/2乗の特異性が現れる。分岐問題に非整数のべきが現れる例。 | 周期軌道の grazing と離散写像の研究。平衡点を求める静的な F の勾配の両側べき型ではない。 | できれば |
| A. B. Nordmark, *Non-periodic motion caused by grazing incidence in an impact oscillator*, J. Sound Vib. **145** (1991), 279–297. [DOI 10.1016/0022-460X(91)90592-8](https://doi.org/10.1016/0022-460X(91)90592-8), [出版社](https://www.sciencedirect.com/science/article/pii/0022460X91905928) | 要旨のみ。 | 剛体制約に接する周期運動の grazing で特別な分岐が起こる例。 | 停留点の両側生成ではなく衝突振動子の周期運動。指数や比について原論文本文は確認できない。 | 不要 |

問い4の結論：一般の通過と対生成の分類は既知（依頼書の Simpson 2025 も含む）。しかし任意 0<a<1 の Hölder 型について、R2–R3 と同一の両側係数と距離比を定理化した文献は、この検索範囲で見つからなかった。

## 問5　面の延長平面全体の特異性

| 文献（DOI・リンク） | 読んだ深さと箇所 | 同じ所 | 違う所 | 引用 |
|---|---|---|---|---|
| Guillemin (1994) および Abreu (2000/2003) — Q3参照 | 本文、Guillemin §4, Abreu (2.7)–(2.8) | 面関数を引数とする l log l 型のポテンシャル。面関数の零集合と対数特異性が結びつく。 | 定義は多面体内部であり、外の延長平面全体を含む主張ではない。 | **必ず** |
| Daniel C. Cohen, Graham Denham, Michael Falk, Alexander Varchenko, *Critical Points and Resonance of Hyperplane Arrangements*, Canad. J. Math. **63** (2011), 1038–1057. [DOI 10.4153/CJM-2011-028-8](https://doi.org/10.4153/CJM-2011-028-8), [arXiv:0907.0896](https://arxiv.org/abs/0907.0896) | 本文、Introduction, (1.1)–(1.2) | 超平面を定める線形関数 f_j について、master function の対数微分が Σ λ_j df_j/f_j となる。特異集合は各超平面そのもので、有限な面片に限定されない。実線形関数での critical-point 研究への引用もある。 | 対数 master function の微分は逆数の極、R4 の勾配は log 距離型。複素超平面配置を主題とするので F の多面体定理ではない。 | できれば |
| Alexander Varchenko, *Critical points of the product of powers of linear functions and families of bases of singular vectors*, Compositio Math. **97** (1995), 385–401. [Numdam原本・書誌](https://www.numdam.org/item/CM_1995__97_3_385_0/)（DOI/arXiv 未確認、原本による補助資料） | 本文、Theorem (1.2.1), Lemma (1.2.6), pp.388–389 | 実超平面の補集合で S=Σλ_j log&#124;f_j&#124; の停留点を扱い、正の重みでは有界成分に一つずつ非退化停留点があると述べる。全超平面を境界とする実対数ポテンシャルの先行例。 | log の和そのものであって h log&#124;h&#124; の和ではない。Fの停留点数とは異なる。 | できれば |

問い5は「似た構造のポテンシャルの例」が見つかった。特に Q3 の Guillemin の式と併記すれば、形状の面関数と全超平面の特異性の関連を位置づけられる。ただし F の勾配の外部全平面での無限大、交差する平面を含む全点での主張、停留点の接近排除まで先行文献が保証するとはしない。

## 問6　l^p 球、superellipsoid での停留点数

| 文献（DOI・リンク） | 読んだ深さと箇所 | 同じ所 | 違う所 | 引用 |
|---|---|---|---|---|
| Manuel Pérez Molina, Adriano Campo Bagatin, *Characterization of asteroid shapes and stability on their surface using super-ellipsoids*, Celest. Mech. Dyn. Astron. **137** (2025), article 31. [DOI 10.1007/s10569-025-10261-3](https://doi.org/10.1007/s10569-025-10261-3), [DOI付き公開本文](https://d-nb.info/1385150505/34) | 本文、§2 式(1)・Fig.1、§4–5 とくに pp.16–17 | 同じ絶対値のべきの超楕円体族を使用。半軸を等しくすれば依頼書の l^p 球と一致。指数1が八面体、2が通常の楕円体、2を越えると箱型という変化を扱い、形と表面の安定性を調べる。 | 回転重力の表面での物質の剥離・摩擦・滑りの安定性を評価する。空間内の F の停留点数、p=5.2634…、p=1.2554、立方体の停留点高さは主題でない。 | **必ず**（同じ形の族の関連研究） |
| B. Y. Ni, I. Elishakoff, C. Jiang, C. M. Fu, X. Han, *Generalization of the super ellipsoid concept and its application in mechanics*, Appl. Math. Modelling **40** (2016), 9427–9444. [DOI 10.1016/j.apm.2016.06.011](https://doi.org/10.1016/j.apm.2016.06.011), [出版社](https://www.sciencedirect.com/science/article/pii/S0307904X16303225) | 要旨・書誌 | 上記論文の引用元。超楕円体のべきパラメータの一般化。 | 機械工学の不確かさのモデル化。F の停留点や分岐閾値の研究ではない。 | 不要 |

R5の p=5.2634… の生成、その一回性、高さ0.9269と1.0650、R6の遠方から来る枝および p=1.2554 での通過については、数値の完全一致を含め、この検索語の範囲では文献を確認できなかった。

## 引用・被引用を一段たどった記録

- Q1：Brandolini らの Theorem 4 周辺の引用 [8] → Colin de Verdière (1977) の Numdam 原本 Prop.3.1 を確認し、finite line type と cap/slab 面積の方向へ探索。Greenblatt の導入・参考文献 [BNW] は Bruna–Nagel–Wainger の *Convex hypersurfaces and Fourier transforms*（Ann. Math. 127, 1988）を明示してその拡張を述べる。BNW の原論文の式までは未確認（下欄）。Brandolini 論文を引用する論文の検索もしたが、本調査で新しい直接一致の論文は得られなかった。
- Q2：Bingham–Inoue (2000), §1 → Bingham–Goldie–Teugels (1987), Ch.4–5 への引用を確認。J-STAGE の cited-by 欄は最新情報の取得不可と表示されたため、標題検索も実施した。後続の正則変動・Cauchy変換について Langer–Woracek を調べた（Bingham–Inoue からの直接被引用関係は主張しない）。
- Q3：Guillemin (1994) → Abreu (2000/2003) の §2.3, Theorem 2.5 という明示的な被引用の経路を確認。Guan–Ni → Ben Andrews, Pengfei Guan, Lei Ni, *Flow by powers of the Gauss curvature*, [DOI 10.1016/j.aim.2016.05.008](https://doi.org/10.1016/j.aim.2016.05.008), Adv. Math. (2016) の[著者版](https://maths-people.anu.edu.au/~andrews/GCF-alpha.pdf) Ref.[20] も確認。後者では支持関数のべき型 entropy point に一般化している（本文、§2 と p.16 の entropy point の議論）。しかし外部の符号付き entropy への拡張ではない。Tang–Li–Leng の参考文献 [10]（Li の affine function-valued valuations）も追跡対象としたが、該当する log の外部基点定理は確認できなかった。
- Q4：依頼書の既知 Simpson (2025), arXiv:2406.04587 の Ref.[26] → Simpson (2018) Lemma 3 を確認。grazing 系統の Nordmark (1991) と di Bernardo–Budd–Champneys (2001) を標題と要旨で確認。
- Q5：Cohen ら (2011) の Introduction は Varchenko (1995) と Orlik–Terao (1995) を master function の停留点数に関して引用している。Varchenko の Numdam 原本で Theorem (1.2.1) と Lemma (1.2.6) を確認した。Orlik–Terao の原典の該当箇所は未確認。Guillemin → Abreu の引用関係も上記。
- Q6：Pérez Molina–Campo Bagatin (2025) 式(1) および末尾文献 → Ni ら (2016) の同じ形状族の引用元を確認。出版社・標題による前方引用検索も実施したが、F の停留点数を扱う後続論文は確認できなかった。

これは引用関係の一段の追跡であり、全引用網の網羅を意味しない。取得できない cited-by 情報や原論文本文は未確認とした。

## 検索語ログ（問い別、代表的な実入力）

各問いを3種類以上の言い方で検索。標題・DOI・著者の照合や PDF 内の式・定理検索も追加した。

- **Q1:** flat point convex body asymptotics; convex body isolated flat points cross sectional area Fourier transform; contact order boundary critical points bifurcation; flat point bifurcation potential; convex body finite type “2(d−1)”; flatness convex body Fourier decay exponent; 凸体 平坦点 フーリエ変換 漸近 接触次数; konvexer Körper Abflachung Fourier Transformation Flachpunkt kritische Punkte; corps convexe point plat potentiel logarithmique asymptotique; выпуклое тело плоская точка логарифмический потенциал асимптотика.
- **Q2:** principal value logarithm asymptotic cos(pi alpha); Mellin transform log(1+x) log absolute 1-x; Abelian theorem Mellin convolution regular variation kernel integrability; logarithmic potentials regularly varying measures near origin boundary values real axis logarithm power asymptotics; logarithmic potential regular variation zero asymptotic measure boundary; logarithmic potential endpoint power density Hilbert transform cotangent endpoint asymptotic Muskhelishvili; Bingham Goldie Teugels Regular Variation Mellin; Karamata regularized Cauchy transforms; transformations de Laplace et de Mellin Colombo Lavoine.
- **Q3:** cone-volume measure entropy base point; entropy point convex body Guan Ni; signed cone volume measure exterior point; support function entropy log Minkowski; entropy logarithmic barrier convex body; signed measure entropy Wigner; Guillemin symplectic potential weighted facet l log l polytope boundary formula Abreu; Guillemin symplectic potential polytope absolute value exterior; symplectic potential log absolute value hyperplane; logarithmic Hessian potential affine hyperplanes entropy polytope.
- **Q4:** boundary equilibrium bifurcation Hölder non-Lipschitz; non-Lipschitz boundary equilibrium bifurcation Hölder cusp crossing fold nonsmooth equilibrium; non-Lipschitz bifurcation saddle-node Hölder vector field equilibrium; non-Lipschitz fold bifurcation equilibrium; Hölder grazing bifurcation square root map; square-root grazing Nordmark discontinuity map di Bernardo DOI; boundary equilibrium bifurcations continuous piecewise smooth persistence nonsmooth fold Simpson classification 2018.
- **Q5:** polyhedral gravitational potential singularity infinite plane face logarithmic potential Werner Scheeres plane solid angle; logarithmic potential supporting hyperplanes polytope barrier absolute value; hyperplane arrangement logarithmic master function real chambers critical points log absolute Varchenko; critical points product of powers of linear functions Varchenko hyperplane arrangements; symplectic potential log absolute exterior; Guillemin potential outside polytope extension absolute; logarithmic potential hyperplane arrangement entropy linear forms.
- **Q6:** superball superellipsoid equilibrium points potential; superellipsoid equilibrium convex body stable unstable static equilibrium geometry shape exponent; superellipsoid superquadric critical points potential gravitational dynamics; superellipsoid gravitational potential equilibrium rotating homogeneous superellipsoid; lp ball equilibrium points potential critical points shape parameter; superball 5.2634 equilibrium; superellipsoid 1.2554 equilibrium potential; angle energy superellipsoid stationary points; 超楕円体 停留点 ポテンシャル 平衡点 指数; Superellipsoid Gleichgewichtspunkte Exponent Potential; superellipsoïde points critiques potentiel exposant; суперэллипсоид точки равновесия потенциал показатель степени.

## 未確認・採用保留の文献／不足している確認

- Bruna–Nagel–Wainger (1988), *Convex hypersurfaces and Fourier transforms*: [Annals 巻号目次](https://annals.math.princeton.edu/1988/127-2) および Greenblatt の引用で実在と題名を確認したが、原論文の DOI・該当定理本文の直接確認が完了していない。頁末の表記にも差があるため、表には採らなかった。
- BGT の個別 Abelian 定理番号：本体の DOI と章は確認したが、個別の定理本文・仮定は未確認。番号を推測して特定しない。
- Muskhelishvili の singular integral equations 系統：端点特異性に関する候補はあったが、今回の両側 log 漸近の比を直接扱う版・定理・ページを特定できず、引用候補に採らない。
- Varchenko (1995)：Numdam 原本で実在と本文を確認したが DOI/arXiv 未確認のため、Q5の補助資料として区別した。Orlik–Terao (1995)：Cohen らの参考文献・導入で関連を確認したが、原典の DOI と該当本文までの照合は未完了。
- 重力の多面体ポテンシャルの閉形式は、今回の全支持平面の対数特異性と同じであることを確認できなかったので採用しない。
- 多言語の追加探索からは、上記フランス語の変換表・Colin de Verdière の格子点論文以外に本稿へ直接採るべき関連論文を得られなかった。
- 本調査で引用した文献には、それぞれの対象・仮定が違うものが多い。それらを組み合わせれば R1〜R6 全体が直ちに既知定理の特殊例になる、と確認したわけではない。別担当による数学的照合を代替しない。

## Judge 向け優先参照

R1：DLMF Table 1.14.5（核の係数）、Bingham–Inoue (2000) §1（一般枠組み）、Brandolini ら Prop.13/15（幾何学的指数）。
R2：Simpson (2018) Lemma 3（既知の分岐類型）、Brandolini ら Theorem 4（同じ数字4が出るが別の閾値）。
R3：Simpson (2018) (10)–(11)（解枝の符号分類、ただし一次展開で距離比は別）。
R4：Guillemin (1994), Abreu (2.8)、Cohen ら (1.1)–(1.2) と Varchenko (1.2.1)（多面体・超平面特異性の近縁例）、Brandolini ら Prop.15（曲率と断面積）。
R5・R6：Pérez Molina–Campo Bagatin (2025) 式(1), §5（同じ形状族、異なる物理量）。

調査の結末：**R1 の積分核と R2 の分岐の基本類型、R4 の近縁の多面体ポテンシャルは既存研究を明示的に参照すべきである。F における R1〜R6 の完全一致については、この検索範囲では確認できなかった。**
