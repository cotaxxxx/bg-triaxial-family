# Two More Points Each Time, Still One Island　改訂英語版査読報告

対象　30 December 2026 と記された確認用草稿、全22頁  
原稿の SHA-256　`c3b30f930788fc38483a4381f1bf8035268f5aab8e56099dc20488dc818ba58f`  
設計担当による再読。原稿の変更なし。

**判定　小修正後の採用を推奨する。** 定理1〜6と命題1・2の結論を変える必要は見当たらない。主な修正点は第9節の二次元の例外と、図4での数値的な観察と証明済みの主張の切り分けである。別紙の強化案を採用しなくても、現稿の主結果は成立する。

## 1　直しが必要

### 1.1　球の近くで中心だけになるという文に次元条件が必要（18頁、問題2）

$d\ge3$ なら球で $S_i=(d-2)/(2(d-1))>0$。連続性から近傍でも全軸で $S_i>0$ となり、中心だけである。二次元では球で $S_i=0$。$1/3<l_1/l_2<1$ なら3点なので、円にいくら近くても真円になるまで一対が残る経路がある。半軸の積を1に保つ $(e^{-u},e^u)$、$u\downarrow0$ は具体例である。

**修正文**

> For $d\ge3$, the centre is the only stationary point in a neighbourhood of the ball, since every $S_i$ is strictly positive at the ball. A path from the maximum-count region to the ball must therefore leave that region before reaching the ball. In the plane, the pair can persist all the way up to the circular limit.

### 1.2　図4の角では「二領域の閉包」が接する（16頁）

3点の両領域が共有する点はない。両者の閉包が接する形は $C_1=S_2=0$ で、開いた内部には中心だけが残る。現稿の命題2は分離と下限を証明している。図だけで各部分が連結であることまでは証明できない。文献 [1] による場合は対応する定理を明記し、現稿だけで完結させるなら次のようにする。

**現稿のままの場合の修正文**

> The plot suggests two regions with three stationary points and three regions with one. The closures of the two three-point regions appear to meet near $(0.21565,0.34869)$. At a shape satisfying $C_1=S_2=0$, neither axis carries a pair, so only the centre remains.

別紙の証明を採用するなら “suggests” と “appear to” は外せる。角の一意性も証明される。数値は引き続き近似値である。

**数値の照合**　軸比 $(x,y)=(l_1/l_3,l_2/l_3)$ とし、(11) に $u=y_{\rm int}/(1+y_{\rm int})$ を代入して有限区間へ移した。ここで $y_{\rm int}$ は (11) の積分変数である。三次元では

$$
A_i(s)=\frac32\int_0^1
\sqrt{\frac{(1-u)(1-su)}
{\prod_{j\ne i}(1-u+u\,l_j^2/l_i^2)}}\,du .
$$

二つの式 $C_1=0,S_2=0$ を浮動小数で解くと約 $(0.21564928,0.34868538)$。図の “near (0.22, 0.35)” は丸めとして正しい。ただし **$(0.22,0.35)$ 自体は5点側** に出る。そこでの数値は $C_1\simeq0.0073665$、$S_2\simeq-0.0001446$ である。追試では厳密な角の定義と座標の目安を併記したい。この計算は区間認定ではない。

## 2　直したほうがよい

### 2.1　形の空間を要旨でも指定する（2、4、18、22頁）

等長軸を論じた直後に “the set of all shapes” とある。定理6、命題2にそろえ、順序・尺度・相異なる条件を短く明記する。特に、第9節で同じ個数の連結性を論じる部分にも条件を引き継ぐ。

> Consider shapes with distinct semi-axis lengths, ordered from shortest to longest and scaled so that the longest is 1. The shapes with $2d-1$ stationary points form a single region homeomorphic to $\mathbb R^{d-1}$. For $d\ge3$, the shapes with any smaller attainable number of stationary points form a disconnected set.

日本語案は「半軸長がすべて異なる形を、長さの順に並べ、最長半軸を1にそろえる。この地図で、停留点が $2d-1$ 個の形は一つの島をなす。」がよい。

### 2.2　定理6の根の連続性（15頁）

現在の記述は正しい。$h$ の上端が $a$ で動く点に一文添えると自足的になる。

> At any fixed parameter value, bracket the root by two interior values of $h$ with opposite signs of $E$. Both values remain admissible and retain their signs for all nearby parameters. The bracket can be made arbitrarily small.

### 2.3　境目の帰属を言葉で確認する（16〜17頁）

式 (15) では $C_i=0$ を短い側、$S_i=0$ を長い側に含める。この帰属が角を通っても個数を保てない理由である。

> At $C_i=0$ the pair has collapsed to the centre. At $S_i=0$ it has reached the excluded boundary. In neither case does the axis contribute a pair in the open interior.

### 2.4　一次元の組では反射も含める（12頁）

定理4の証明で “rotate” を狭義の回転と読むと、一次元の組の負側を正側に移せない。$F$ は群内の直交変換全体で不変なので次で済む。

> Apply an orthogonal transformation within $W_j$ taking the point to $\sqrt{s_{(j)}}e_i$, where $l_i=a_j$.

## 3　好み

- 題名の “Still One Island” は定理6と命題2をうまくまとめている。副題に “angle energy” を入れると何の停留点かが検索時にも分かる。例は “Stationary Points of an Angle Energy on Ellipsoids and the Shapes That Attain the Maximum Count”。
- 第7節は境目、連結性、分離を含むため、“Thresholds and the Geometry of Shape Space” としてもよい。
- 図4の “Each point stands for one shape” は “Each point in the open triangle represents one shape.” とすると、対角線と上辺が対象外であることが明確になる。

## 4　証明の点検結果

| 対象 | 判定 |
|---|---|
| 定理1〜3 | (1)〜(12) の定数、射影と円板平均、正規分布の積率、同時極限、指数の記述に結論を変える問題は見当たらない。 |
| 定理4 | 前回指摘した軸番号と組番号の区別、ヘッセ行列の核と接空間の一致が修正されている。 |
| 命題1・定理5 | 二次元の十分性、三次元以上の逆への反例、(13) の係数、優収束の領域と漸近係数を確認した。 |
| 定理6 | (14) は必要十分。$h$ の増加で $C_1$ と $-S_{d-1}$ はともに狭義に減る。$E$ の両端の符号、根の一意性と連続性、逆写像、$\Delta$ の次元 $d-3$、体積保存への移行は整合する。$h=0$ を出発点としてだけ使う区別も正しい。 |
| 命題2 | $m>0$ で固定した $k$ の形の極限が同じ点数なら、外側の二つの弱不等式が残るため中間の $m$ 本が全て対を保つ。$m=0$ でも $S_i\ge0$ なら $C_i>0$ なので $k$ は変わらない。有限個の相対閉な部分が互いに分かれること、各 $k$ の実現も正しい。 |
| 図4 | 角の位置と周辺の代表点を数値照合した。全画素と黒線の生成過程は再現していない。 |

**追加結果の扱い**　命題2の下限を等号にする証明案は別紙に分けた。独立確認に通った場合は、命題2の “at least” を “exactly” に強め、第9節の問題3を更新できる。定理5、6の原案に関与した設計担当による再読であり、外部査読、文献の網羅調査、作業履歴の監査は含まない。
