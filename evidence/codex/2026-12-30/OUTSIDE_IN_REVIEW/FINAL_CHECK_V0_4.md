# 「潰すと、外から中に入ってくる」v0.4 最終確認

**公開判断**　日英とも下の必須箇所を直してから公開してよいと考える。三次元の命題1・定理1〜4・第7節の系の結論は維持できる。特に注意したいのは、第8節で表面の停留条件を落とすと、二階微分の符号に反例があること。

依頼 `139257e`。対象は `c147d11e3378f65194afdda187631781028d9337` の [日本語](https://github.com/cotaxxxx/bg-triaxial-family/blob/c147d11e3378f65194afdda187631781028d9337/evidence/chat/2026-12-30/PAPER_OUTSIDE_IN/v0_4/Outside_in_draft_JA.md) と [英語](https://github.com/cotaxxxx/bg-triaxial-family/blob/c147d11e3378f65194afdda187631781028d9337/evidence/chat/2026-12-30/PAPER_OUTSIDE_IN/v0_4/en/Outside_in_EN.md)、両 PDF の図1〜4、日本語 v0.2 からの差分。J、E はそれぞれ YAML を含む Markdown の行番号。前回の番号は [REVIEW.md](REVIEW.md) による。もう一方の担当の枝、v0.3 の回答書、指定の除外文書は参照していない。

## 前回の「必ず直す」8件

|前回|判定|v0.4 で確認したこと|
|---|---|---|
|必1 経路と速さ|足りない|第1節の「球になる前」、定理4の仮定と相対位置は直った。冒頭・要旨の存在範囲と微分可能性、図4の符号が残る。下の必1、4。|
|必2 定義域と体積|直った|第2節で一般次元、密度、未知の重み、非零の定義域、特異方向の積と零集合を明記した。|
|必3 力の座標|足りない|第3節に座標による零点の一致を加えた。図2の「どこでも」と中心の例外、合力と運動の区別が残る。必2。|
|必4 存在範囲|直った|定理2後の条件文、定理3(d)とその証明に反映された。回転対称の例もこの条件の下で読む。|
|必5 帰り道|直った|第7節で異なる三軸、過去への延長、比の単調性、κ の維持がそろった。到達時の不等式を証明内にも再掲するとよい。|
|必6 次元別の表|直った|表が一軸圧縮族で変数が R と明記され、証明を本文に載せないことも明示。表の直後にある一般形への拡張は別途、必5。|
|必7 先行研究|直った|第4、9節に [1] の範囲、[12] の逆べきからの極限、[13] が入った。極限の符号を正確にする修正は必6。|
|必8 担当と履歴|足りない|著者設定と明記し、第一段と照合の区別、8/3 を知った時期、表面の差商、旧コミットは直った。定理2(b)まで独立に記録したように読める。必7。|

## 必ず直す

### 必1　冒頭2、3・要旨・第6節末（J/E19–20、26–30、J335/E331、英語版末尾の日本語要旨も）

「一組だけ」「There is only one pair」は一軸当たりの上限。存在領域を出入りする道では同じ対を追えるとは限らない。速さの結論には定理4の仮定が要る。例えば潰した球の境界通過近くで、連続かつ狭義単調な位置の逆関数を使って $s_*=1+t$ と再パラメータ化できる。この連続経路の速度は 1。尺度はその時点の半軸。図1の物語は回転対称族の極限として妥当。

**冒頭の置換**（三軸が異なるときの文は残す）

> 各軸に高々一対。対が存在する条件を保って形を連続に変える間は、表面を越えても同じ対を追える。形を連続微分可能に変えると、表面にあるとき、その時点の半軸を単位にした位置の微分は 0 になる。

> At most one pair per axis. As long as the conditions for existence hold, we can follow the same pair continuously through a change of shape, even across the surface. For a continuously differentiable change of shape, the position measured in units of the current semi-axis has zero derivative when the pair is on the surface.

**要旨の該当句**　最初の対数は内部のみ。共通の核 (7)、(9) は三次元の軸上。末尾の端の条件も定理3(c)に合わせる。

> 境界内では $-\log\cos\theta$ を錐体積で重み付けし、境界を含む全空間へは符号つきの重みと $-\log|\cos\theta|$ で広げる。三次元の各軸上で、二つの力を共通の核を持つ積分で表す。対の存在条件を保つ間、位置は形の連続関数である。$a+b\to8/3$ なら無限遠へ、$\kappa\to0$ かつ $\lim(a+b)>8/3$ なら中心へ向かう。形が $t$ について $C^1$ なら、$s_*=1$ で $ds_*/dt=0$ である。

> Inside, we weight $-\log\cos\theta$ by cone volume. We extend the average to all space using signed weights and $-\log|\cos\theta|$. On each axis in three dimensions the two forces have integral representations with a common kernel. While both existence conditions hold, the position varies continuously with shape. The pair tends to infinity as $a+b\to8/3$ and to the centre if $\kappa\to0$ with $\lim(a+b)>8/3$. For a $C^1$ path of shapes, $ds_*/dt=0$ at $s_*=1$.

要旨では $s_*$ を「半軸を単位にした中心からの距離 / distance from the centre in units of the current semi-axis」、$a+b$ を「ほかの二本の半軸の二乗和を当該半軸の二乗で割った値 / the sum of the squares of the other two semi-axes divided by the square of this semi-axis」と初出で定義する。第6節末も「その時点の半軸を単位にした位置 / position in units of the current semi-axis」。

### 必2　第3節・図2（J103–131/E101–129）

$p=Lq$ では $+\nabla_p E=E'(r)L^{-T}q/r$ は一般には $p$ に平行でない。図2の原点は全パネルで両方 0。力の符号から軌道を断言しない。

> 押し出す力は正規化座標で $+\nabla_q E=E'(r)q/r$（$r>0$）である。図2では同じ座標で二つの力の大きさを比べた。原点では両方とも 0。左では $s>0$ で引き寄せる力が勝つ。中央と右の合力は $0<s<s_*$ で中心を向き、$s>s_*$ で外を向く。

> In normalised coordinates the outward force is $+\nabla_q E=E'(r)q/r$ for $r>0$. Figure 2 compares the magnitudes in the same coordinates. Both vanish at the centre. In the left panel the pull wins for $s>0$. In the other panels the net force points inwards for $0<s<s_*$ and outwards for $s>s_*$.

### 必3　第5節、定理3(b)と証明（J192、276/E190、272）

全軸では反対側の点と同じ高さなので、英語の strict maximum は local を補う。$P$ は $[-1,\infty)$ 上の関数として導入された。$\kappa=0$ なら左端が零点で、区間内で正から負へ変わるとは言えない。

> $s_*$ は軸に沿う狭義の局所極大点である。$S>-1$ に零点があれば、そこで $P$ は正から負に変わる。$P(-1)=0$ なら、すべての $S>-1$ で $P(S)<0$ である。

> At $s_*$ the function has a strict local maximum along the axis. At any zero in $S>-1$, $P$ changes from positive to negative. If $P(-1)=0$, then $P(S)<0$ for every $S>-1$.

### 必4　第6節、図4・一度だけ・補足（J312、329–331/E323–327）

縦軸は正の速さで、位置の符号つき変化率は負。補足の「どこでも」は $K=0$ の領域で分母が 0 になる。英語の “derivative of the root” は零点の微分とも読める。

> 図4の速さは $|ds_*/d\log R|$ である。潰した球で長短比 $R$ 自身を変数にすれば、対の存在区間で微分が 0 になるのは表面での一度だけである。
>
> 比の中の根号因子 $K(x)/K(x_0)$ の $S$ 微分は、$K(x)>0$ で $(x_0-x)/(2K(x)K(x_0)^3)$、$S>0,\ x>1/S$ で 0 である。動く端点は除く。$g$ を掛けるとほとんど至る所で非正、$0<x<x_0$ で負だから、零点で $P'(S)<0$、$f''(s_*)=3s_*^2P'(S)<0$ となる。

> Figure 4 shows the speed $|ds_*/d\log R|$. With the aspect ratio $R$ itself as parameter for the flattened ball, the derivative vanishes just once during the lifetime of the pair, at the surface.
>
> The derivative of the square-root factor $K(x)/K(x_0)$ with respect to $S$ is $(x_0-x)/(2K(x)K(x_0)^3)$ where $K(x)>0$ and zero for $S>0,\ x>1/S$. Omit the moving endpoint. After multiplication by $g$ it is nonpositive almost everywhere and negative on $0<x<x_0$. Thus at the zero, $P'(S)<0$ and $f''(s_*)=3s_*^2P'(S)<0$.

**微分の確認**　零点では $S<1/x_0$ なので $K(x_0)>0$。$S<0$ の近傍では重み込みの微分は $O((1+x)^{-3/2})$。$S>0$ なら $m=1/S$、$w=g/(1+x)^2$ として比は
$$
(m-x_0)^{-1/2}\int_0^m\sqrt{m-x}\,w(x)\,dx .
$$
原稿の順序交換は有界な $w$ と可積分な平方根特異性により可能。内側の $\int_0^v w(x)/(2\sqrt{v-x})\,dx$ は $x=vu$ で連続と分かり、上端微分ができる。これで端点の寄与なしに上式を得る。$S=0$ には適用しない。

**一回性の確認**　(7) の形微分は表面を含め連続。$a=b=R^2$ なら $h_R=-2Rx/(1+R^2x)^2<0$（$x>0$）。従って各 $s>0$ で $\partial_R f'<0$。通過は一度、他では陰関数定理により $ds_*/dR<0$。一般の $C^1$ 経路では $\partial_t f'(1;t_0)\ne0$ の下での局所結論でよい。別の場所で $R'(t)=0$ なら $t$ に関する停止は増え得る。

### 必5　第8節、四次元以上（J351–359、367/E347–355、363）

表はそのままでよい。本文に **表面が停留点** という条件を戻す。また和だけ置き換えても定理3(d) の $a,b$ が未定義になる。次の案なら旧記録の範囲に収まる。

> $d\ge4$ で $a_j=l_j^2/l_i^2$（$j\ne i$）と置く。定理3(a)(b)は $a+b$ を $\sum_{j\ne i}a_j$、$8/3$ を $(d^2-1)/3$ に替えて成り立つ。表は一軸圧縮族についての結果である。表面に対があるとき、$f''(1)$ は有限で負である。従って $C^1$ 経路ではそこで $\partial_t f'(1;t_0)\ne0$ なら $s_*'(t_0)\ne0$ である。

> For $d\ge4$ put $a_j=l_j^2/l_i^2$ for $j\ne i$. Parts (a) and (b) of Theorem 3 hold with $\sum_{j\ne i}a_j$ in place of $a+b$ and $(d^2-1)/3$ in place of $8/3$. The table concerns compression along one axis. When the pair is on the surface, $f''(1)$ is finite and negative. Thus along a $C^1$ path, $\partial_t f'(1;t_0)\ne0$ implies $s_*'(t_0)\ne0$ there.

**無条件の負性への反例**　$d=12$、$l_i=1$、他の11本は $\sqrt3$。式(6)で $x=y/(1+y)$ とすれば
$$
D'(s)=6s\int_0^1\frac{(1-s^2x)_+^5(1-x)^5}{(1+2x)^{11/2}}\,dx .
$$
$E''(1)=\langle t^2/(1-t)\rangle=1/9$（内側からのベータ積分。両側の一致は ONE_PAIR 第6節）。従って
$$
f''(1)=6\int_0^1\frac{(1-x)^9(1-11x)}{(1+2x)^{11/2}}\,dx-\frac19
=\frac{430991-248832\sqrt3}{63}>0 .
$$
$t=\sqrt{1+2x}$ と置き、$6(3-t^2)^9(13-11t^2)/(2^{10}t^{10})$ を $1$ から $\sqrt3$ まで項別積分した。$430991^2-3\cdot248832^2=1149409$。直接求積でも約 $0.02116589$。和は $33<143/3$ で対はない。表面の**根**では $(f'/s)'<0$ から $f''(1)<0$ が従い、表とは矛盾しない。

**定理3全体を残す場合の補証**　[ONE_PAIR 第6節](https://github.com/cotaxxxx/bg-triaxial-family/blob/3e98bd0d89eebfa1a57fbf5bc9143689e3f3edf2/evidence/codex/2026-12-30/ONE_PAIR/ANSWER.md) は主に (a)(b) を示した。次の議論で (c)(d) まで補える。$p=d/2-1$ とし
$$
D'(s)/s=(p+1)\int_0^1 (1-s^2x)_+^p H(x)\,dx,\qquad
H(x)=\frac{(1-x)^p}{\sqrt{\prod_{j\ne i}(1-x+a_j x)}} .
$$
- (d) は「両方の形に根があり、全 $a_j$ が増えず少なくとも一つが減ると、$s_*$ は狭義に増える / If both shapes have a root and no $a_j$ increases while at least one decreases, $s_*$ strictly increases」。$H$ の各変数での狭義単調性による。
- (c) の連続性は両側の符号から出る。$H\le(1-x)^{-1/2}$ なので零比を許しても連続、一比でも発散すれば $\kappa\to-1/d$。$\kappa\to0$ の部分列極限では $0<s<1$ で $D'/s$ は減少し $E'/s$ は狭義増加するから $f'(s)<0$。任意に小さい固定 $s$ で十分である。
- 和がしきいに近づく場合、その和を持つ極限で全比を等しくすると、相加相乗平均により $H$ は最小になる。等比形は (a) で各有限 $s>0$ で $f'(s)>0$。従って零比を含むどの極限でも同じ正符号が保たれ、根は無限遠へ行く。表の族では $R_\infty=\sqrt{(d+1)/3}$、境界での $ds_*/dR<0$ は [前回の補証](REVIEW.md) にもある。

### 必6　第9節、Hobson と Carrillo ほか（J375/E371）

Hobson の規約で微分するだけだと符号が逆になる。英文も inverse powers とする。Carrillo ほかに内外の式があるという記述は正しい。

> Hobson [12] 第3節式(4)と528頁の逆べきポテンシャルを一様密度・全質量1にそろえ、$V_m=m^{-1}\mathbb E_B|L(u-q)|^{-m}$ とする。$-\partial_{q_i}V_m$ の $m\downarrow0$ の極限が (6) である。境界には連続性で延ばす。平面では Carrillo ほか [13] 式(4.1)とその直後の表示が、規約をそろえると $1/2-D$ の内外の式を与える。

> For uniform density and unit total mass, write Hobson's inverse-power potential [12, Section 3, (4) and p. 528] as $V_m=m^{-1}\mathbb E_B|L(u-q)|^{-m}$. Taking the limit of $-\partial_{q_i}V_m$ as $m\downarrow0$ gives (6), with the boundary case following by continuity. In the plane, Carrillo et al. [13, (4.1) and the formulas immediately below it] give explicit interior and exterior formulas for $1/2-D$ in our notation.

極限操作は今回の研究側の照合で、原著への帰属は逆べき表示まで。実際に $-\partial_{q_i}V_m=l_i^2\mathbb E_B[(q_i-u_i)|L(u-q)|^{-m-2}]$。$0<m<1/2$ なら特異点で $O(|u-q|^{-3/2})$、右辺の一重積分側の端の評価・原典リンクは前回「第4、9節」に記録した。

### 必7　進め方と AI の使用・第8節注（J359、393–404/E355、389–400）

独立に先に記録した範囲をデータ表に合わせる。定理2(b)は (a) と定理3から直ちに従うが、草稿前の記録は (a) まで。定理1の角関数は同値な積の加法性で示した。「四次元以上の証明」がどこまでかも分ける。

> 設計（ChatGPT Codex、OpenAI）は、定理1（角関数には同値な条件を使用）、定理3、命題1、定理2(a)、定理4を各課題の第一段で独立に証明した。命題1にラプラス変換を使い、定理2(b)の帰結を査読時に確認した。四次元以上の個数・存在条件を証明し、一軸圧縮族の経路と速さを査読時に補った。Hobson [12] とも照合した。

> In the first stage of the respective tasks, ChatGPT Codex (OpenAI, design) independently proved Theorem 1 (using an equivalent condition on the angular function), Theorem 3, Proposition 1, Theorem 2(a) and Theorem 4. It used a Laplace transform for Proposition 1 and checked the deduction of Theorem 2(b) during review. It proved the count and existence criteria in dimensions four and higher, added the path and speed argument for compression along one axis during review, and checked the connection with Hobson [12].

第8節注の設計側は「個数・存在条件は ONE_PAIR 第6節、表の経路と速さは v0.2 査読の補証による / For the design role, see ONE_PAIR, Section 6 for the count and existence criteria, and the supplement in the v0.2 review for the path and speed in the table」。他担当の独立確認の範囲は当人の記録に基づいて記す。

## 直すとよい

### 1　第2節、定理1（J/E80–88）

$v=r^2x^2$ の正の枝で定数因子は $\rho^{-(d-2)/2}$（密度の規格化定数を除く）。核の指数は $(d-3)/2$、積分の**階数**は $(d-1)/2$ で合う。$\alpha=(d-1)/2$ とすると $d=2$ を含め $\alpha,m-\alpha>0$。最後の微分で出るのは $(m-1)!G(T)$。次を足せば分数階積分の知識は不要。

> $G$ は $[1,T]$ で有界なので絶対収束し、積分順を替えられる。内側の積分は $B(\alpha,m-\alpha)(T-v)^{m-1}$ で、ベータ因子は正である。

> Since $G$ is bounded on $[1,T]$, absolute convergence permits the exchange of integrals. The inner integral is $B(\alpha,m-\alpha)(T-v)^{m-1}$ with a positive beta factor.

88行の加法性なら $2\psi(-1)=\psi(1)=0$。裏側だけ定数を足すと増分は $C\langle\min(k,0)\rangle$。勾配は $-C\langle\xi\,1_{\{k<0\}}\rangle$ で連続。例も正しい。

### 2　第3、4節、式(5)と定理2(a)（J116–123、164–170/E114–121、162–168）

$\langle t\rangle=0$ が微分時の定数項を消す。対称化の後は $t\ne0$ で $|1+rt|^2-|1-rt|^2=4rt$ より正（特異方向を除く）。最初の対数単独は無限遠で $\log r$ の項を持つ。一様性は局所でよい。

> $t$ の密度は $L^{3/2}[-1,1]$ に属する。$r>0$ の近くで $\log|1-rt|=\log r+\log|t-1/r|$ は平行移動の連続性により $L^3[-1,1]$ で連続である。$k\log|k|$ の局所絶対連続性、ヘルダーの不等式と積分順の交換から (5) と $E'$ の連続性が従う。$r\to0$ では対数は一様に 0 に近づく。

> The density of $t$ belongs to $L^{3/2}[-1,1]$. For $r>0$, $\log|1-rt|=\log r+\log|t-1/r|$ varies continuously in $L^3[-1,1]$ by continuity of translations. Local absolute continuity of $k\log|k|$, Hölder's inequality and Fubini's theorem give (5) and continuity of $E'$. As $r\to0$ the logarithm tends uniformly to zero.

命題1の変換は $|q_i-u_i|/Q$ をガウス重みで積分でき、$d=2$ の動く端も零集合。係数 $d/2$ は体積で割って得る。定理2(a) の比較は「形と $q$ を固定すると $l_i>l_j$ なら左辺は $i$ の方が大きい / At fixed shape and fixed $q$, the left side is larger for index $i$ than for $j$ if $l_i>l_j$」とすれば、形の変数を動かす単調性との混同を防げる。

### 3　第4節、三つの形（J172–176/E170–174）

最短軸、中間軸の順に和は $(2.0605,2.0404/1.0201)$、$(3.0325,2.8225/1.21)$、$(3.46,3.25/1.21)$。最後の中間軸でも $3\cdot3.25>8\cdot1.21$。最長軸には根がない。中心も数えて 1、3、5 は正しい。ただし和の検査だけで根の内外までは決まらない。次の短い証明を付けられる。

> $M=\max(1,a,b)$ とすると (7) より $\kappa\ge1/M-1/3$。三例では $M\le9/4$。さらに (7) で $u=x/(1+x)$ とすると $D'(1)\ge(3/2)\int_0^1(1-u)/(1+5u/4)\,du\ge9/17>1/2=E'(1)$。二つ目の不等式は密度 $2(1-u)$ に対するイェンセンの不等式による。従って存在する対はすべて境界外にある。

> With $M=\max(1,a,b)$, (7) gives $\kappa\ge1/M-1/3$. In all three examples $M\le9/4$. Setting $u=x/(1+x)$ in (7) gives $D'(1)\ge(3/2)\int_0^1(1-u)/(1+5u/4)\,du\ge9/17>1/2=E'(1)$ by Jensen's inequality for the density $2(1-u)$. Thus every pair that exists lies outside.

### 4　第5節、定理3(c)・表（J278–296/E274–292）

両側の固定点での符号を使うので、$s_0=1$ でも通る。$a$ または $b$ が発散する部分列では $x>0$ で $h\to0$。$a,b\ge0$ でも $h\le1$、$|\eta|\le1$、$K\le\sqrt{1+x}$ により (10) の優関数は $2(1+x)^{-3/2}$。零比の極限で (11) の符号も不変。$\kappa\to0$ 側では必3の端点の結論を適用する。逆側の「同じように」を次で明示できる。

> 和が $8/3$ に近づくとき、どの収束部分列の極限でも各固定 $M>0$ で $f'(M)>0$ だから、やがて $s_*>M$ となる。

> As the sum tends to $8/3$, every subsequential limit of the shapes has $f'(M)>0$ for each fixed $M>0$, so eventually $s_*>M$.

表の根号と丸め値の間は $\approx$。図1も「数字は長短比の近似値で、無限遠と中心は極限を表す / The numbers are approximate aspect ratios. Infinity and the centre denote limiting positions.」

### 5　第7節の系と中間軸（J339–347/E335–343）

直前に書かれた [4] の結果を使えば通る。和の極限 2 だけからは横切るとは言えない。[4] の比の変化は第2節末、全時間と収束は定理1、出生と表面到達は定理2。英文の “ratio to the longer axis” は分子分母が逆にも読める。

> [4] の定理2による最短軸の表面到達時には $f'(1)=0$ なので、定理3より $a+b>8/3$ かつ $\kappa>0$ である。和はそこから 2 へ狭義減少し、有限時刻に一度だけ $8/3$ を通る。中間軸では $l_{\rm long}/l_{\rm mid}$ は減るが $l_{\rm short}/l_{\rm mid}$ は増える。

> When the shortest-axis pair reaches the surface by Theorem 2 of [4], $f'(1)=0$, so Theorem 3 gives $a+b>8/3$ and $\kappa>0$. The sum then decreases strictly to 2 and crosses $8/3$ exactly once at a finite time. On the middle axis, $l_{\rm long}/l_{\rm mid}$ decreases whereas $l_{\rm short}/l_{\rm mid}$ increases.

### 6　第8節、平面（J361–365/E357–361）

結論と比較の向きは正しい。$\alpha$ の定義と一次係数を足す。円の「どこでも」は英文の there と同じ範囲を明示する。

> $s\ge1$ で $\alpha=\arccos(1/s)$ とする。$\log|\cos\varphi-\cos\alpha|$ の一次余弦係数は $-2\cos\alpha$ なので、(5) は $E'(s)=\cos\alpha=1/s$ を与える。円で二力が打ち消し合うのは、境界上と境界外の全域、そして中心である。

> For $s\ge1$ let $\alpha=\arccos(1/s)$. The first cosine coefficient of $\log|\cos\varphi-\cos\alpha|$ is $-2\cos\alpha$, so (5) gives $E'(s)=\cos\alpha=1/s$. For a circle the forces cancel everywhere on and outside the boundary, and also at the centre.

係数は二つの $\log|2\sin((\varphi\pm\alpha)/2)|$ の和から定数を除いて得る。$s=1$ は連続性でもよい。(6) は $l_i=1$ に規格化して記載の上端となり、$a=1$ で $s\int_0^{1/(s^2-1)}(1+y)^{-2}dy=1/s$。$a$ について狭義減少。円の場合は回転対称性から全方向で一定、非円では定理2(a)で軸外も除ける。

## 好み

- **第2節、J/E65–69**　agreement は著者が選んだ約束として理解できる。数学英語では convention が自然。「二つの約束を採用する / We adopt two conventions.」agreement を残すなら「次の二つを約束する / We agree to use the following two rules.」でもよい。
- **表紙、J/E5**　英語の日付行にも版を入れる。「日本語草稿 v0.4・未公開 / English draft v0.4 · unpublished」。図4と説明を日本語 PDF でも同じページに置ければ読みやすい。

## 残りの照合と限界

- 仮定・結論を日英で突き合わせた。定理1の連続性と正側、命題1の $d=2$、定理2の相異条件と次元、定理3の $\le$ と $>$、(b) の if and only if、(c) の二つの極限、(d) の少なくとも一方と strictly、定理4の $C^1$、系の過去への延長と strictly は一致。定理3(b) の maximum は必3参照。英語版の翻訳者に関する追記は英語版固有の説明。
- 別行数式20本は句読点と「定数 / constant」をそろえると順に一致。タグ (1)〜(12) は同順で参照先にもずれなし。英文末尾の日本語要旨は日本語版と一致。文献表は改行許可の指定を除き一致。データ表の40桁の番号12個は両言語で順序も含め一致し、両 PDF のテキストにもある。設計の6件は自分の各枝の第一段・第二段と照合した。
- (8) から (9) への変更箇所は $S>0$ では $K>0$ の区間だけを取り、$S<0$ では $K$ が増える。いずれも置換後の積分は $\Lambda/s$。部分積分の端は無限端で $O(x^{-1/2})$ 以下、有限端で $1/K$ が可積分。$S=0$ は (10) と同じ優関数で接続する。(12) の主項と符号、(7) の $|K-1|\le |S|x$、形に一様な誤差、$\delta=0$ の別扱いにも問題はない。
- 既存の `python -B check_review.py` を手元で再実行。潰した球の三値は 1.15470054、1.67838033、2.94683707、伸ばした球は 1.29099445、2.41421356、5.77596229。図1〜4、混合方向の三値、第2節の約1.09、第7節の中間軸の標本は記載と整合。浮動小数の標本から全経路の結論は出していない。
- 自分の記録で [5]、[6]、[7]、[9]、[12]、[13] の該当本文の閲覧、8/3 の導出時期、三次元の差商の発散を確認した。著者設定として記したモデルの細目は自分では確認できなかった。他担当の履歴、八次元までの別証明の範囲、[5] の訂正本文、先行研究の網羅性も独立には確認できなかった。これは内部の数学的確認であり、外部査読には数えない。
