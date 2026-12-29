# 文献調査報告：外部基点を含む楕円体の角エネルギー

**調査日：2026年12月30日**

依頼に従い、提示された結果1〜3の証明や評価は行わず、関連する既存文献を調査します。

既に把握されている文献は、原則として報告対象から除外しています。文献との近さは、定義・数式・研究対象の一致度を表し、研究の新規性を判定するものではありません。

## 問1　外部基点における符号つき錐体積測度

### 文献1【定義が直接一致】

- **著者：** Zhongwen Tang, Jin Li, Gangsong Leng
- **題名：** *SL(n) contravariant function-valued valuations on polytopes*
- **雑誌：** Advances in Applied Mathematics, 157, 102693 (2024)
- **DOI：** [10.1016/j.aam.2024.102693](https://doi.org/10.1016/j.aam.2024.102693)
- **全文：** [arXiv:2403.12890](https://arxiv.org/pdf/2403.12890)

**該当箇所：** arXiv版2頁、序論。

この論文では多面体 \(P\) の支持関数 \(h_P\) と表面積測度 \(S_P\) を使い、錐体積測度を

\[
dV_P=\frac1n h_P\,dS_P
\]

と定義しています。

さらに、原点が多面体の外部にある場合も許し、そのとき \(V_P\) は符号つき測度になることを明示しています。[arxiv.org](https://arxiv.org/pdf/2403.12890?utm_source=chatgpt.com)

**読んだ範囲：** 本文の該当箇所、掲載誌情報。

**近さ：同じ（多面体の場合）。**

DAYBREAKの符号つき錐体積測度に対応する定義です。ただし、対象は多面体であり、角エネルギーやその停留点を扱った論文ではありません。

この文献は、問1と結果1に関わる重要な参照先です。

## 問2　位置ベクトルと法線の角度を錐体積で平均する量

### 文献2【角度の対数コストが一致】

- **著者：** Jérôme Bertrand
- **題名：** *On the Gauss Image Problem*
- **年：** 2023
- **arXiv：** [2308.15810](https://arxiv.org/abs/2308.15810)
- **DOI：** [10.48550/arXiv.2308.15810](https://doi.org/10.48550/arXiv.2308.15810)

**該当箇所：** 4頁、Definition 2.1、式 (7) および最適輸送問題の定式化。

単位方向 \(u\) と単位法線 \(n\) に対し、次の輸送コストを定義しています。

\[
c(n,u)=
\begin{cases}
-\log(n\cdot u),&n\cdot u>0,\\
+\infty,&n\cdot u\leq 0.
\end{cases}
\]

すなわち、内積が正である範囲では、まさに \(-\log\cos\theta\) です。[math.univ-toulouse.fr](https://www.math.univ-toulouse.fr/~bertrand/GGaussImageP.pdf?utm_source=chatgpt.com#page=4)

**読んだ範囲：** 本文の定義と最適輸送に関する箇所。

**近さ：一部が同じ。**

内部基点における角度の関数は一致します。ただし、負の内積を許容せず、外部基点への符号つき拡張は扱っていません。

### 文献3【錐体積測度とエントロピー】

- **著者：** Grigoris Paouris, Elisabeth M. Werner
- **題名：** *Relative Entropy of Cone Measures and \(L_p\) Centroid Bodies*
- **雑誌：** Proceedings of the London Mathematical Society, 104(2), 253–286 (2012)
- **DOI：** [10.1112/plms/pdr030](https://doi.org/10.1112/plms/pdr030)
- **全文：** [arXiv:0909.4361](https://arxiv.org/abs/0909.4361)

**該当箇所：** 第3節、式 (3.6)、(3.8)、(3.11)、命題3.7、3.8。

凸体とその極体に対応する錐体積測度を使い、相対エントロピーを定義しています。

\[
D_{\mathrm{KL}}(P\Vert Q)
=\int p\log\frac pq\,d\mu.
\]

特に、一方の測度の密度は

\[
q(x)=\frac{\langle x,N_K(x)\rangle}{n|K|}
\]

であり、今回の中心を基点とする正規化された重みと一致します。[case.edu](https://case.edu/artsci/math/werner/publications/ProcLondonMathSoc2011Paourisplmspdr030.pdf?utm_source=chatgpt.com#page=13)

**読んだ範囲：** 本文。

**近さ：一部が同じ。**

錐体積による平均とエントロピーの組合せは共通していますが、比較するのは凸体と極体の正の測度であり、基点の移動による符号つきエントロピーではありません。

### 問2の検索結果

角度の関数と錐体積測度は、それぞれ既存の研究で確認できました。しかし、両者を今回の \(F(p)\) と同じ形で組み合わせ、基点について停留点を調べる文献は見つかりませんでした。

主な検索語：

- `angle between position vector and normal cone volume`
- `cone-volume measure logarithmic cost Gauss map`
- `cone measure log cos angle`
- `centro-affine entropy radial Gauss map`
- `logarithmic angular energy convex body`

---

## 問3　外部への拡張の一意性

### 文献4【絶対値つき対数の一意性】

- **編者：** G. Szász, L. Gehér, I. Kovács, L. Pintér
- **題名：** *Contests in Higher Mathematics: Hungary, 1949–1961, In Memoriam Miklós Schweitzer*
- **出版社：** Akadémiai Kiadó, Budapest (1968)
- **DOI：** 確認できず
- **全文：** [ハンガリー科学アカデミー所蔵資料](https://real-eod.mtak.hu/14558/1/AkademiaiKiado_007070.pdf#page=134)

**該当箇所：** 130–131頁、Problem 13(a)。

ゼロでない実数全体における連続関数について、関数方程式

\[
f(xyz)=f(x)+f(y)+f(z)
\]

の解を求め、その一般解が

\[
f(x)=C\log|x|
\]

となることを記載しています。[real-eod.mtak.hu](https://real-eod.mtak.hu/14558/1/AkademiaiKiado_007070.pdf?utm_source=chatgpt.com#page=134)

**読んだ範囲：** 本文、問題と解答。

**近さ：一部が同じ。**

負の実数まで定義域を広げ、積に対する加法性を保つ対数関数を定める部分は、結果1の対数についての条件と直接関係します。

ただし、錐体積測度の保存条件と組み合わせた拡張の一意性は、この文献の対象ではありません。

### 問3の検索結果

結果1全体、すなわち、

- 錐体積の合計を保存すること
- 積の対数を和にすること
- 外部基点について重みと角度関数の双方を一意に定めること

を一つの定理として扱った文献は見つかりませんでした。

主な検索語：

- `logarithmic functional equation nonzero real numbers`
- `logarithmic Cauchy equation absolute value`
- `unique logarithm extension negative real numbers`
- `unique extension signed cone volume measure`

---

## 問4　一様な楕円体の外部対数ポテンシャル

### 文献5【二次元では同じ対数ポテンシャル】

- **著者：** José A. Carrillo, Joan Mateu, Maria Giovanna Mora, Luca Rondi, Lucia Scardia, Joan Verdera
- **題名：** *The Ellipse Law: Kirchhoff Meets Dislocations*
- **雑誌：** Communications in Mathematical Physics, 373, 507–524 (2020)
- **DOI：** [10.1007/s00220-019-03368-w](https://doi.org/10.1007/s00220-019-03368-w)
- **全文：** [出版社PDF](https://link.springer.com/content/pdf/10.1007/s00220-019-03368-w.pdf)

**該当箇所：** 第4.1節、式 (4.1) と直後の外部表示 \(H(x)\)、式 (4.4)。

半軸 \(a,b\) の一様な楕円について、

\[
\Phi_{a,b}(p)=
-\frac{1}{\pi ab}
\int_{\Omega(a,b)}\log|p-x|\,dx
\]

を扱っています。

楕円の内部と外部を分け、外部についても複素変数による明示式を与えています。[link.springer.com](https://link.springer.com/content/pdf/10.1007/s00220-019-03368-w.pdf?utm_source=chatgpt.com#page=11)

**読んだ範囲：** 本文の該当節。

**近さ：同じ（二次元、全体の符号を除く）。**

今回の体積全体で平均した対数距離ポテンシャルに直接対応します。

### 文献6【フランス語・1916年】

- **著者：** B. Globa-Mikhaïlenko
- **題名：** *Sur quelques nouvelles figures d'équilibre d'une masse fluide en rotation*
- **雑誌：** Journal de Mathématiques Pures et Appliquées, 7e série, 2, 1–78 (1916)
- **DOI：** 確認できず
- **全文：** [Numdam収録原論文](https://www.numdam.org/item/JMPA_1916_7_2__1_0/)

**該当箇所：** 第10節、19–20頁。

一様な楕円領域の対数ポテンシャルについて、内部と外部の表示および偏微分を扱っています。その後、無限に長い楕円柱の重力ポテンシャルへ応用しています。[numdam.org](https://www.numdam.org/item/JMPA_1916_7_2__1_0.pdf?utm_source=chatgpt.com#page=16)

**読んだ範囲：** フランス語原文の該当節。

**近さ：同じ（二次元、規格化の違いを除く）。**

楕円の内外の対数ポテンシャルは、少なくとも1916年の文献までさかのぼることができました。

### 文献7【ロシア語・1951年】

- **著者：** В. И. Левин, Ю. И. Гросберг
- **題名：** *Дифференциальные уравнения математической физики*（数理物理学の微分方程式）
- **年：** 1951
- **DOI：** 確認できず
- **本文：** [ロシア語電子化資料](https://ru.djvu.online/file/Iu0UM3scwWjFF)

**該当箇所：** 第15節、例2、182–188頁。

楕円の内部と外部の対数ポテンシャルを求める例題があり、187頁付近に外部の表示があります。遠方での振る舞いも取り上げています。[1951](https://ru.djvu.online/file/Iu0UM3scwWjFF?utm_source=chatgpt.com)

**読んだ範囲：** 電子化されたロシア語本文。数式の一部はOCRの精度が低いため、式の直接引用は控えます。

**近さ：同じ（二次元の場合）。**

### 文献8【長軸上の内外の式と微分】

- **著者：** Gérard Ben Arous, Yan V. Fyodorov, Boris A. Khoruzhenko
- **題名：** *Counting Equilibria of Large Complex Systems by Instability Index*
- **雑誌：** Proceedings of the National Academy of Sciences, 118(34) (2021)
- **DOI：** [10.1073/pnas.2023719118](https://doi.org/10.1073/pnas.2023719118)
- **全文：** [arXiv:2008.00690](https://arxiv.org/pdf/2008.00690)

**該当箇所：** arXiv版補足資料、式 (56)–(60)。

半軸 \(1+\tau,\ 1-\tau\) の楕円上の一様分布について、対数ポテンシャルと、その長軸上の微分を求めています。内部と外部の式を区別し、境界における連続性にも言及しています。[arxiv.org](https://arxiv.org/pdf/2008.00690?utm_source=chatgpt.com)

**読んだ範囲：** 本文の補足資料。

**近さ：同じ（二次元の長軸上の対数ポテンシャル）。**

今回の軸上の停留点の研究と関連づけて参照できる文献です。

### 文献9【三次元以上の楕円体、ただし別のポテンシャル】

- **著者：** Giovanni Di Fratta
- **題名：** *The Newtonian Potential and the Demagnetizing Factors of the General Ellipsoid*
- **雑誌：** Proceedings of the Royal Society A, 472, 20160197 (2016)
- **DOI：** [10.1098/rspa.2016.0197](https://doi.org/10.1098/rspa.2016.0197)
- **全文：** [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4950212/)

**該当箇所：** 定理2.1、式 (2.2)–(2.4)。

任意の \(d\geq3\) の一様な楕円体について、内部と外部のニュートンポテンシャルを一次元積分で表示しています。[PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4950212/?utm_source=chatgpt.com)

**読んだ範囲：** 本文。

**近さ：似ているが別の量。**

積分核が \(|x-p|^{2-d}\) であり、今回の \(\log|x-p|\) とは異なります。

### 問4の検索結果

二次元の一様楕円については直接一致する複数の文献を確認できました。

一方、三次元以上の有限な一様楕円体について、今回と同じ対数距離ポテンシャルの外部明示式と停留点をまとまって扱う文献は、今回の調査では見つかりませんでした。

主な検索語：

- `logarithmic potential homogeneous ellipsoid exterior`
- `logarithmic potential uniform ellipsoid critical points`
- `logarithmic potential ellipsoid higher dimensions`
- `Riesz potential homogeneous ellipsoid exterior`
- `potentiel logarithmique ellipse homogène extérieur`
- `логарифмический потенциал эллипса эллипсоида вне`
- `logarithmisches Potential Ellipsoid außerhalb`

### 問4・追加文献10【三次元以上の対数ポテンシャルと停留点】

- **著者：** Theodore S. Motzkin, Joseph L. Walsh
- **題名：** *Equilibrium of Inverse-Distance Forces in Three-Dimensions*
- **雑誌：** Pacific Journal of Mathematics, 44(1), 241–250 (1973)
- **DOI：** [10.2140/pjm.1973.44.241](https://doi.org/10.2140/pjm.1973.44.241)
- **全文：** [原論文PDF](https://msp.org/pjm/1973/44-1/pjm-v44-n1-p21-p.pdf)

**該当箇所：** 242頁、第5節（249–250頁）。

任意の次元における距離の逆数に比例する力と、その対数ポテンシャルの平衡点を研究しています。

三次元の一様な球殻については、力の具体的な表示を与え、中心が唯一の極小点であることを記載しています。また、正の点質量による平衡点の位置に関する Gauss–Lucas 型の結果にも触れています。[msp.org](https://msp.org/pjm/1973/44-1/pjm-v44-n1-p21-p.pdf?utm_source=chatgpt.com#page=10)

**読んだ範囲：** 本文。

**近さ：一部が同じ。**

三次元以上で対数距離をポテンシャルとして扱う点が一致します。ただし、一様な楕円体の体積全体を積分した外部公式ではありません。

---

## 問1の追補　滑らかな閉曲面の符号つき錐体積

### 文献11【体積保存条件に直接対応】

- **著者：** Mikhail Gromov
- **題名：** *Isoperimetric Inequalities in Geometry, Analysis, Algebra and Probability Theory, Fall 2023*
- **種別：** Courant Institute 講義資料
- **年：** 2023年12月6日
- **DOI：** 確認できず
- **全文：** [ニューヨーク大学所蔵PDF](https://courant.nyu.edu/~gromov/probability%202022-23/NY2023/Isoperimery-Dec%206%202023.pdf#page=11)

**該当箇所：** PDF11頁、公式 \([\mathrm{Cone}]_{\pm}\)。

任意の基点 \(x_0\) と向きづけられた閉超曲面 \(Y\) について、

\[
|\operatorname{vol}(X)|
=
\frac1n
\left|
\int_Y
|x_0-y|
\sin\angle(x_0-y,T_yY)\,dy
\right|
\]

という符号つき錐体積の公式を記載しています。[courant.nyu.edu](https://courant.nyu.edu/~gromov/probability%202022-23/NY2023/Isoperimery-Dec%206%202023.pdf?utm_source=chatgpt.com#page=11)

**読んだ範囲：** 本文。

**近さ：同じ（曲面の向きと角度の表記の違いを除く）。**

文献1が多面体を対象とするのに対して、こちらは滑らかな閉曲面にも対応しています。ただし、査読誌の論文ではなく、講義資料です。

---

## 問5　停留点の表面通過と無限遠への移動

### 文献12【形状パラメータによる軸上平衡点の内外の変化】

- **著者：** E. Herrera-Sucarrat, P. L. Palmer, R. M. Roberts
- **題名：** *Asteroid Observation and Landing Trajectories Using Invariant Manifolds*
- **雑誌：** Journal of Guidance, Control, and Dynamics, 37(3), 907–920 (2014)
- **DOI：** [10.2514/1.59594](https://doi.org/10.2514/1.59594)
- **全文：** [University of Surrey](https://openresearch.surrey.ac.uk/esploro/outputs/journalArticle/Asteroid-Observation-and-Landing-Trajectories-Using/99512229002346)

**該当箇所：** Equilibrium Points、式 (29)、(30)、図2、図3。

回転する非球形天体について、形状と回転速度によって、長軸上の両側に平衡点が存在する条件を調べています。

図3では、平衡点が物体の内部にある領域と外部にある領域をパラメータ平面上で区別しています。[openresearch.surrey.ac.uk](https://openresearch.surrey.ac.uk/esploro/outputs/journalArticle/Asteroid-Observation-and-Landing-Trajectories-Using/99512229002346?utm_source=chatgpt.com)

**読んだ範囲：** 本文。

**近さ：一部が同じ。**

楕円体で近似した物体について、形状に依存する軸上の一対の平衡点と、その内外の位置を調べています。ただし、重力と回転による平衡点であり、角エネルギーの停留点ではありません。

### 文献13【表面通過を独立した現象として分類】

- **著者：** Gavin M. Brown
- **題名：** *Analyzing Periodic Orbit Structures with Applications## 問1・問4の追加重要文献

### 文献10【滑らかな曲面の符号つき錐体積】

- **著者：** Misha Gromov
- **題名：** *Isoperimetric Inequalities in Geometry, Analysis, Algebra and Probability Theory*
- **所属：** Courant Institute 講義資料
- **年：** 2023年12月6日
- **DOI：** なし
- **全文：** [講義資料PDF・11頁](https://courant.nyu.edu/~gromov/probability%202022-23/NY2023/Isoperimery-Dec%206%202023.pdf#page=11)

**関係する問い：** 問1、問3。

**該当箇所：** 11頁、式 \([\mathrm{Cone}]_{\pm}\)。

閉じた向きづけ可能な超曲面について、任意の基点から作る錐の符号つき体積の絶対値が、曲面の囲む領域の体積に一致することを述べています。

\[
V=\frac1d\left|
\int_{\partial K}|p-x|
\sin\angle(p-x,T_x\partial K)\,dS
\right|.
\]

ここで角度は符号を伴うものです。[courant.nyu.edu](https://courant.nyu.edu/~gromov/probability%202022-23/NY2023/Isoperimery-Dec%206%202023.pdf?utm_source=chatgpt.com#page=11)

**読んだ範囲：** 講義資料本文。

**近さ：同じ（錐体積の幾何学的定義と保存について）。**

文献1が多面体の場合を扱うのに対し、こちらは滑らかな曲面を対象としています。ただし、角エネルギーの対数関数や一意性定理は扱っていません。また、査読誌の論文ではなく講義資料です。

### 文献11【三次元の対数ポテンシャルと停留点】

- **著者：** Theodore S. Motzkin, Joseph L. Walsh
- **題名：** *Equilibrium of Inverse-Distance Forces in Three-Dimensions*
- **雑誌：** Pacific Journal of Mathematics, 44(1), 241–250 (1973)
- **DOI：** [10.2140/pjm.1973.44.241](https://doi.org/10.2140/pjm.1973.44.241)
- **全文：** [原論文PDF](https://msp.org/pjm/1973/44-1/pjm-v44-n1-p21-p.pdf)

**関係する問い：** 問4、問5。

**該当箇所：** 242頁、第5節249–250頁。

任意の次元における距離の逆数に比例した力と対数ポテンシャルの関係を扱っています。

また、三次元の球面に一様に分布する質量について、ポテンシャルの微分、中心の停留点、球面をまたぐ連続性を論じています。[msp.org](https://msp.org/pjm/1973/44-1/pjm-v44-n1-p21-p.pdf?utm_source=chatgpt.com#page=10)

**読んだ範囲：** 本文。

**近さ：一部が同じ。**

三次元以上で対数距離をポテンシャルとして扱い、その停留点を研究している点で直接関係します。ただし、一様な楕円体の体積分布に特化した明示式ではありません。

---

## 問5　停留点の表面通過と無限遠への移動

### 文献12【形状による軸上の平衡点の移動】

- **著者：** E. Herrera-Sucarrat, P. L. Palmer, R. M. Roberts
- **題名：** *Asteroid Observation and Landing Trajectories Using Invariant Manifolds*
- **雑誌：** Journal of Guidance, Control, and Dynamics, 37(3), 907–920 (2014)
- **DOI：** [10.2514/1.59594](https://doi.org/10.2514/1.59594)
- **全文：** [Surrey大学研究資料](https://openresearch.surrey.ac.uk/esploro/outputs/journalArticle/Asteroid-Observation-and-Landing-Trajectories-Using/99512229002346)

**該当箇所：** Equilibrium Points 節、式 (29)、(30)、図2、図3。

小惑星の形状と回転速度をパラメータとし、以下を区別しています。

- 長軸上に対称な二つの平衡点がある場合
- 平衡点が物体の外部または内部にある場合
- 長軸上の平衡点が存在しない場合
- 中心だけに平衡点が存在する場合

図3では、これらの条件をパラメータ平面上の領域として示しています。[researchgate.net](https://www.researchgate.net/publication/262990559_Asteroid_Observation_and_Landing_Trajectories_Using_Invariant_Manifolds?utm_source=chatgpt.com)

**読んだ範囲：** 本文の該当節。

**近さ：一部が同じ。**

形状の変化、軸上の平衡点の対、物体表面との位置関係が共通しています。ただし、重力と回転による平衡点であり、表面にも近似楕円体を用いています。

### 文献13【表面通過を明示的に分類】

- **著者：** Gavin M. Brown
- **題名：** *Analyzing Periodic Orbit Structures with Applications to Astrodynamics*
- **所属：** University of Colorado Boulder 博士論文
- **年：** 2024
- **DOI：** 確認できず
- **全文：** [博士論文PDF](https://ccar.colorado.edu/scheeres/scheeres/assets/ThesesAbstracts/brown_dissertation.pdf#page=37)

**該当箇所：** 23–24頁、表2.2。

小惑星の回転速度の変化に伴う平衡点の挙動を、次のように分類しています。

| 分類 | 現象 |
|---|---|
| G | 二つの平衡点の生成 |
| A | 表面以外での消滅 |
| AC | 表面における消滅 |
| S | 安定性の変化 |
| C | 表面の通過 |

特に C 型では、外部にあった平衡点が表面を越え、内部でも引き続き存在する場合を扱っています。[ccar.colorado.edu](https://ccar.colorado.edu/scheeres/scheeres/assets/ThesesAbstracts/brown_dissertation.pdf?utm_source=chatgpt.com#page=37)

**読んだ範囲：** 博士論文本文。

**近さ：一部が同じ。**

停留点が物体表面を越える現象を独立した類型として扱っています。ただし、変化させる主なパラメータは物体の形状ではなく回転速度です。

### 文献14【無限遠からの分岐の一般理論】

- **著者：** Hansjörg Kielhöfer
- **題名：** *Bifurcation Theory: An Introduction with Applications to Partial Differential Equations*, 2nd ed.
- **出版社：** Springer, Applied Mathematical Sciences 156 (2012)
- **DOI：** [10.1007/978-1-4614-0502-3](https://doi.org/10.1007/978-1-4614-0502-3)

**該当箇所：** 第I.20節、定理I.20.1、183頁、式 (I.20.8)。

一定の仮定の下で、パラメータつき方程式 \(F(x,\lambda)=0\) の解の曲線が、

\[
\|x(s)\|\longrightarrow\infty,\qquad
\lambda(s)\longrightarrow\lambda_0
\]

となることを扱っています。

この種類の現象は **bifurcation from infinity（無限遠からの分岐）** と呼ばれています。[nzdr.ru](https://www.nzdr.ru/data/media/biblio/kolxoz/M/MC/MCde/Kielhofer%20H.%20Bifurcation%20theory.%20An%20introduction%20with%20applications%20to%20partial%20differential%20equations%20%282ed.%2C%20Springer%2C%202012%29%28ISBN%201461405017%29%28O%29%28398s%29_MCde_.pdf?utm_source=chatgpt.com#page=191)

**読んだ範囲：** 本文の定理とその仮定。

**近さ：一部が同じ。**

有限のパラメータ値に近づくと解が無限遠へ移動する現象が共通しています。ただし、今回の角エネルギーについての定理ではありません。

### 問5の検索結果

表面通過と無限遠への移動には、それぞれ関連する研究が見つかりました。

一方、体積を保存する楕円体族において、停留点の対が中心で生成し、軸上を移動し、表面を越え、無限遠へ去るという結果2の一連の過程に一致する文献は見つかりませんでした。

主な検索語：

- `equilibrium points crossing body surface`
- `ellipsoid shape parameters equilibrium points`
- `bifurcation from infinity gradient potential`
- `equilibrium points escape to infinity`
- `無限遠からの分岐 定常解`
- `Ellipsoid Gleichgewichtspunkte Oberfläche`
- `bifurcation à l'infini`
- `бифуркация из бесконечности`

---

## 問6　係数 \(8/3\)、\(11/30\) と遠方展開

### 文献15【一様な三軸楕円体の遠方展開】

- **著者：** Pasquale Tricarico
- **題名：** *Multi-Layer Hydrostatic Equilibrium of Planets and Synchronous Moons: Theory and Application to Ceres and to Solar System Moons*
- **雑誌：** The Astrophysical Journal, 782(2), 99 (2014)
- **DOI：** [10.1088/0004-637X/782/2/99](https://doi.org/10.1088/0004-637X/782/2/99)

**該当箇所：** Appendix C、式 (C1)–(C4)。

一様な三軸楕円体の外部重力ポテンシャルについて、球面調和関数による展開を与えています。二次および四次の係数も明示しています。

例えば、

\[
C_{20}=\frac{e_q^2-2e_p^2}{10},
\qquad
C_{22}=\frac{e_q^2}{20}.
\]

ここで \(e_p,e_q\) は楕円体の形状を表す離心率です。[IOPscience](https://iopscience.iop.org/article/10.1088/0004-637X/782/2/99?utm_source=chatgpt.com)

**読んだ範囲：** 本文、付録C。

**近さ：似ているが別の量。**

楕円体の形状と遠方展開の係数の関係を扱っていますが、重力ポテンシャルについての展開です。

### 問6の検索結果

次の条件に一致する文献は見つかりませんでした。

\[
\boxed{b^2+c^2=\frac83a^2}
\]

また、今回の角エネルギーの遠方展開に対応する係数としての \(8/3\)、\(11/30\) も確認できませんでした。

主な検索語：

- `"b^2+c^2" "8/3" ellipsoid`
- `"ellipsoid" "8/3" "far field"`
- `"ellipsoid" "11/30" potential`
- `"ellipsoid" "8/3" logarithmic potential entropy`
- `楕円体 遠方 展開 8/3 ポテンシャル`
- `Ellipsoid Fernfeld Entwicklung 8/3`
- `ellipsoïde 8/3 potentiel développement asymptotique`
- `эллипсоид 8/3 потенциал разложение`

検索結果には同じ数字を含む慣性モーメントや流体抵抗の文献もありましたが、今回の条件とは異なるため除外しました。

---

## 問7　負の値を許す符号つきエントロピー

### 文献16【被積分関数が直接一致】

- **著者：** Nicolas J. Cerf, Anaelle Hertz, Zacharie Van Herstraeten
- **題名：** *Complex-Valued Wigner Entropy of a Quantum State*
- **雑誌：** Quantum Studies: Mathematics and Foundations, 11, 331–362 (2024)
- **DOI：** [10.1007/s40509-024-00325-8](https://doi.org/10.1007/s40509-024-00325-8)
- **全文：** [arXiv:2310.19296](https://arxiv.org/abs/2310.19296)

**該当箇所：** 338頁、第4.1節、式 (28)–(31)。

負の値を取り得るウィグナー関数 \(W\) に対し、複素エントロピーの実部を次のように定義しています。

\[
\boxed{
h_r(W)=-\int W\log|W|\,dx\,dp
}
\]

重要なのは、絶対値が対数の中だけにあり、対数の外側の係数 \(W\) は符号を保っていることです。

同論文は、外側にも絶対値をつける別のエントロピーと区別しています。[nrc-publications.canada.ca](https://nrc-publications.canada.ca/eng/view/ft/?id=defcd594-1f67-4c4e-ac58-d757a5f686cd\&utm_source=chatgpt.com#page=2)

**読んだ範囲：** 本文、第3節と第4節の該当箇所。

**近さ：一部が同じ。**

被積分関数 \(k\log|k|\) は全体の符号を除いて一致します。ただし、積分領域は楕円体の表面ではなく量子力学の位相空間です。

### 文献17【球面上で符号が変わる密度】

- **著者：** Roman Schmied
- **題名：** *Quantum State Tomography of a Single Qubit: Comparison of Methods*
- **雑誌：** Journal of Modern Optics (2016)
- **DOI：** [10.1080/09500340.2016.1142018](https://doi.org/10.1080/09500340.2016.1142018)
- **全文：** [arXiv:1407.4759](https://arxiv.org/pdf/1407.4759)

**該当箇所：** arXiv版2頁、式 (3)。

単位球面上のウィグナー関数を、

\[
W(u)=\frac{1+\sqrt3\,u\cdot r}{\sqrt{8\pi}}
\]

と表しています。

これは球面上の符号を持ち得る準確率密度です。[arxiv.org](https://arxiv.org/pdf/1407.4759?utm_source=chatgpt.com#page=2)

**読んだ範囲：** 本文。

**近さ：一部が同じ。**

今回の球面上の重み \(k(u)=1-p\cdot u\) と同じ、定数項と内積から構成される密度を使用しています。ただし、この論文自体はその密度の \(k\log|k|\) の球面平均を研究したものではありません。

### 文献18【別方式の符号つきエントロピー】

- **著者：** Adam Brandenburger, Pierfrancesco La Mura, Stuart Zoble
- **題名：** *Rényi Entropy, Signed Probabilities, and the Qubit*
- **雑誌：** Entropy, 24(10), 1412 (2022)
- **DOI：** [10.3390/e24101412](https://doi.org/10.3390/e24101412)
- **全文：** [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9602278/)

**該当箇所：** Definition 3。

負の確率を許容するレニーエントロピーを定義しています。

\[
H_{2m}(q)=
-\frac{1}{2m-1}
\log_2\left(\sum_i q_i^{2m}\right).
\] [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC9602278/?utm_source=chatgpt.com)


**読んだ範囲：** 本文。

**近さ：似ているが別の量。**

符号つき確率に対するエントロピーの定義という点では関係しますが、今回の \(k\log|k|\) とは異なる関数を選択しています。

### 問7の検索結果

- 符号を保った \(k\log|k|\) は、文献16で確認できました。
- 球面上の \(1-p\cdot u\) 型の符号つき密度は、文献17で確認できました。
- この二つを今回と同じ形で組み合わせ、楕円体の基点の移動に伴うエントロピーとして解析した文献は見つかりませんでした。

主な検索語：

- `signed measure entropy`
- `signed entropy negative probabilities logarithm`
- `Wigner entropy real part`
- `spherical Wigner function entropy`
- `signed entropy sphere`
- `vorzeichenbehaftete Entropie`
- `entropie signée mesure négative`
- `знаковая энтропия`

---

# 8. 七つの問いの調査結果一覧

| 問い | 最も関連の深い文献 | 確認できた内容 |
|---|---|---|
| 問1 | Tangほか（2024）、Gromov（2023） | 外部基点に対する符号つき錐体積 |
| 問2 | Bertrand（2023） | \(-\log\cos\theta\) という角度コスト |
| 問3 | Szászほか編（1968） | 負の実数を含む対数関数の一意性 |
| 問4 | Carrilloほか（2020）、Motzkin・Walsh（1973） | 二次元の外部対数ポテンシャル、三次元以上の対数ポテンシャルと停留点 |
| 問5 | Herrera-Sucarratほか（2014）、Brown（2024） | 軸上の平衡点、表面通過 |
| 問6 | Tricarico（2014） | 三軸楕円体の遠方展開。指定係数は未発見 |
| 問7 | Cerfほか（2024） | 符号を保った \(k\log|k|\) |

# 9. 結果1〜3に最も近い文献

指定どおり、それぞれ一つを選びます。

### 結果1　外部基点への一意な拡張

**Gromov（2023）**  
*Isoperimetric Inequalities in Geometry, Analysis, Algebra and Probability Theory*

任意の基点からの符号つき錐体積と、その合計の保存を扱っているためです。対数関数も含めた一意性全体は確認できませんでした。

### 結果2　中心で生成した停留点の対が表面を越え、無限遠へ去る

**Herrera-Sucarrat, Palmer, Roberts（2014）**  
*Asteroid Observation and Landing Trajectories Using Invariant Manifolds*

物体の形状をパラメータとし、軸上の対称な平衡点と表面の内外の関係を分類しているためです。角エネルギーにおける生成から無限遠までの過程全体とは一致しません。

### 結果3　無限遠での臨界条件 \(b^2+c^2=(8/3)a^2\)

**Tricarico（2014）**  
*Multi-Layer Hydrostatic Equilibrium of Planets and Synchronous Moons*

三軸楕円体の形状と遠方展開の係数を明示的に関係づけた文献です。ただし、指定された臨界条件および係数との一致は確認できませんでした。

---

**調査の限界：** 英語・日本語・ドイツ語・フランス語・ロシア語で検索しました。フランス語とロシア語では関連する古典文献の本文を確認できましたが、日本語とドイツ語で書かれた直接該当する文献は見つかりませんでした。また、Perplexityとの直接連携は確立されていないため、今回は利用可能なウェブ検索と公開論文本文を使用しました。

以上は文献調査の報告であり、結果1〜3の数学的正しさや新規性を判定するものではありません。