# One More Dimension, Two More Points　英語版査読報告

対象　2026年12月29日付 Draft for checking、全19頁  
原稿の SHA-256　`145406b252772fe8bcdd1e1a8d507fbabced5a8c8fe92344cf156d38c5cf725f`  
担当　設計担当による再読。原稿の変更なし。

**判定　小修正後の採用を推奨する。** 定理1〜5、命題1の結論を変える必要は見当たらない。日本語草稿 v0.2 で指摘した同時極限は、補題2の4を強めたことで解決している。今回の修正の中心は、定理4での添字と核の記述、および要旨での指数の説明である。

## 1　直しが必要

### 1.1　定理4の組番号と軸番号を分ける（12頁）

定理4の $j$ は等長軸の組の番号だが、証明末尾の $c_j-c_i=0$ では軸番号として使われている。例えば第1組が第1、第2軸、第2組が第3、第4軸なら、第2組の計算で必要なのは $c_4-c_3=0$ である。$c_2-c_3$ は負になる。

また “the Hessian matrix vanishes only in ... directions” は、線形写像の核と二次形式の零方向を混同させる。正と負の固有値があれば、接空間外にも二次形式がゼロになる方向がある。

**定理の修正文**

> At each point of this sphere, the kernel of the Hessian is exactly the tangent space to the sphere and has dimension $\nu_j-1$. The Hessian has $1+\sum_{k<j}\nu_k$ negative eigenvalues and $\sum_{k>j}\nu_k$ positive eigenvalues.

**証明の末尾の修正文**

> Rotate the point within $W_j$ to $\sqrt{s_{(j)}}e_i$, where $l_i=a_j$. For every other coordinate axis $e_k$ in $W_j$, we have $c_k(q)-c_i(q)=0$. These axes span the tangent space. The radial eigenvalue is negative, and the signs in the other groups follow from (10).

### 1.2　「下る方向」の意味を英日でそろえる（1、19頁）

“$i$ independent downhill directions” と「下る方向が $i$ 個ある」は指数の説明として不正確である。例えば $-x^2+y^2$ は指数1だが、$(1,0)$ と $(1,1/2)$ は一次独立で、どちらに進んでも値が下がる。負の固有値の個数、または負定値になる部分空間の最大次元が指数である。4頁の定義は正しい。

**英語案**

> Each point in the pair on the $i$th shortest axis is a saddle of index $i$, meaning that its Hessian has exactly $i$ negative eigenvalues, counted with multiplicity.

**日本語案**

> 短い方から $i$ 番目の軸の一対は、いずれも指数 $i$ の鞍点である。つまり、ヘッセ行列の負の固有値が、重複を含めて $i$ 個ある。

### 1.3　第9節の「示していないこと」を限定する（15頁）

“The full set of shapes with $2d-1$ points” とすると、形が与えられたときの必要十分条件も未解決に読める。半軸長が相異なるとき、既に定理2と補題2の2から

$$
\#\operatorname{Crit} F=2d-1
\quad\Longleftrightarrow\quad C_1>0\ \text{and}\ S_{d-1}<0
$$

である。$C_i$ と $S_i$ がそれぞれ軸番号とともに増えるため、全軸の条件はこの二つに集約される。命題1はこの条件を軸比だけで絞り込む必要条件である。逆が成り立たないのは $d\ge3$ であり、$d=2$ では必要十分である。

**修正文**

> For distinct semi-axis lengths, Theorem 2 and Lemma 2 give an exact test for the maximum count, namely $C_1>0$ and $S_{d-1}<0$. The simpler ratio bounds in Proposition 1 are sufficient in dimension two but fail to be sufficient for $d\ge3$. A geometric description of the regions for all possible runs of axes remains open.

## 2　直したほうがよい

| 頁 | 確認点と英語案 |
|---|---|
| 2、19 | 式 (3) の一本の積分で直接表す対象は距離項 $U$ の勾配。$F$ の勾配には (2) の $B$ も入る。“The key is a single integral formula for the gradient of the distance term in every dimension.” 日本語も「距離の項の勾配」とする。 |
| 2 | “two more stationary points at most” は上限の増分が2以下とも読める。“With distinct semi-axis lengths, the maximum number of stationary points increases by exactly two with each additional dimension.” |
| 4 | $\xi$ は表面点のパラメータであり、視点からの物理的な視線方向は $L(\xi-q)/\lvert L(\xi-q)\rvert$ である。“With respect to the uniform probability measure on the unit sphere, $k(\xi)$ is the density of the normalised cone volume associated with the surface point $L\xi$.” |
| 6〜7 | $J'(y)/y$ の原点も (2) に合わせる。“At $y=0$, the quotient is understood by continuity.” |
| 8 | “None off the axes” には相異なる条件を付ける。等長のときにも通る見出しは “Only axes of equal length can have nonzero coordinates at the same stationary point.” |
| 13 | “the circle of the equator” は楕円体表面の赤道を連想させる。“In three dimensions, the corresponding stationary set is a circle in the equatorial plane, strictly inside the spheroid.” |
| 14 | 定理5の優収束では積分区間を固定し、“for each v” を $v>0$ に限る。下の追記案を参照。 |
| 17 | 謝辞の等長の場合にも存在条件を残す。“If an equal-length group carries a noncentral stationary point, the entire sphere through it in that group is stationary.” |

**14頁の追記案**

> Extend the integrand by zero for $v>\kappa$. For every fixed $v>0$, it converges to $e^{-v}/\sqrt v$. For $\kappa\ge2$, it is bounded by $e^{-v/2}/\sqrt v$, which is integrable on $(0,\infty)$.

## 3　好み

- 2頁の “a set of d numbers” は “an ordered tuple of $d$ real numbers” が正確である。
- 10頁の “Let $s_i$ be the place of the pair” は “Let $s_i$ be the unique zero of $G_i$ in $(0,1)$.” とすると、位置と半径の二乗の区別が明瞭になる。
- 12頁の “a group with value 0” は “a group with $C_{(j)}=0$” とすれば、$S_{(j)}=0$ との取り違えを防げる。
- 16頁の “Section 7 was added after the first draft” は、節の追加時期が重要でなければ “Proposition 1 and Theorem 5 were added in later revisions.” と記すと、v0.2 にも第7節があった経緯が分かりやすい。

## 4　証明と前回の指摘の照合

| 範囲 | 判定 |
|---|---|
| 1〜5頁 | 相異なる半軸という最大数の条件、等長の場合の存在条件、位置によらない加法定数の扱いは修正済み。 |
| 定理1 | 円板の内外での接続、$V$ の密度、射影、正規分布の積率、$\tau=2t$ の係数は一致する。フーリエ展開の極限、(8) とラプラス積分の絶対可積分性の補足は有効。 |
| 補題2・定理2 | (11) の大小関係と端点の符号は正しい。中心の退化は任意の $C_i=0$ に広げられ、四次係数 $G_i'(0)/4$ は負になる。 |
| 定理3 | 補題2の4は比が一つでも発散すればよい形に改訂された。被積分関数は $(d/2)(1+y)^{-3/2}$ で抑えられる。短い組の同時縮小、長い組の同時伸長ともに適用できる。 |
| 定理4 | 等長群の回転対称性、球面の次元、固有値の個数と符号は正しい。第1.1項のように添字と核を明記したい。 |
| 命題1 | 短い軸を第 $d-1$ 軸まで伸ばせば $S_{d-1}$ は増えず、中間軸を最短軸まで縮めれば $C_1$ は減らない。必要条件の向きは正しい。$d\ge3$ の反例も微小変形後に厳密な符号が残る。 |
| 定理5 | $A(0)=I_{d/2}$、$A(1)=dI_{d-1}/[2(d-1)]$ より (13) を得る。$\kappa$ の単調性、変数変換後の係数と優収束、根の挟み撃ちは整合する。$T_S/d^{3/2}\to\sqrt\pi/2$、$T_C/d^{3/2}\to\sqrt{\pi/2}$、$T_C/T_S\to\sqrt2$。実際の短軸同士の比が必ず $\sqrt2$ に近づくという主張はしていない。 |

英語版全19頁と末尾の日本語要旨を対象とし、前回の日本語草稿 v0.2 への指摘と照合した。定理5は前回自分が提示した証明の再確認である。確定日本語全文との逐語対照、外部文献の網羅的調査、他担当者の作業履歴の認証は今回の範囲に含めていない。図表の値は前回の照合結果と比較した。
