# 角度コストの定理　手証明の独立確認　DIAGNOSTIC_ONLY

2026-12-28 ｜ Claude Code ｜ 対象：設計書 `5c2e2c8b412fb78752e5de3adc56346da751dff2` ｜ 依頼：`e73b2d977472bfd78d30d8b0fa063a2506753e51`

**判定：通る。** 式 (1)〜(10)、4.2、§5 の反例、§6 の表の全行に、直しは要らない。

確認の間、`NOTE_OTHER_ANGLE_COSTS.md`、`chat_checks`、名前に AUDIT を含む文書は開いていない。読んだのは依頼書と設計書の二つだけで、commit の題名とフォルダの一覧も見ていない。二乗コストの設計 `04a993e…` は、前の依頼で私が確認したものである。

|依頼の項目|判定|
|---|---|
|1　微分の交換、球での例外|通る|
|2　(4)〜(6)、扁長側の除外|通る|
|3　(7)(8)、条件 (M)|通る|
|4　(9)、三つの場合、$\alpha=1/3$、漸近条件との同値|通る|
|5　4.2、(M) なしの存在|通る|
|6　§5 の反例|通る|
|7　§6 の表|全行通る|

## 1　微分を積分の中に入れること（§1）

- $b=L(\xi-q)\cdot n=k/|L^{-1}\xi|$、$\tan\theta=|V|/b$ で、$V,b$ は $q$ のアフィン関数。$\varphi=O(\theta^{1+\eta})$ なので $V=0$ でも $F$ は微分でき、その勾配は零。
- $V\ne0$ では $\nabla\theta=O(1)$、$D^2\theta=O(1/|V|)$。$\nabla F$ の各項は $O(|V|^\eta)$、$D^2F$ は $\nabla k\,\varphi'\nabla\theta$、$k\varphi''\nabla\theta\nabla\theta$、$k\varphi'D^2\theta$ で $O(|V|^{\eta-1})$。零から離れた角では $\varphi',\varphi''$ は有界で、$|V|$ も有界だから同じ形で抑えられる。
- $|V_0|>2K_1|q|$ では線分上で $|V|\ge|V_0|/2$。$F$ はそこで $C^2$ なので平均値の評価が使える。$0<|V_0|\le2K_1|q|$ では $|V|\le3K_1|q|$ で、差は $O(|q|^\eta)$。$\eta-1\le0$ から $|q|^{\eta-1}\le\text{定数}\cdot|V_0|^{\eta-1}$。向きは正しい。
- 優関数は $x\to0$ で $x^{\eta-1}$、$x\to1$ で $(1-x)^{(\eta-1)/2}$。$\eta>0$ で可積分。$B$ は奇で、中心で二階微分をもつので、その値は零。(2) の最後が出る。
- **球の例外。** $|V|=|P_\xi q|$、$b=k$。$\nabla\theta=(kP_\xi q/|P_\xi q|+|P_\xi q|\xi)/(k^2+|P_\xi q|^2)$ から $\nabla F=c_0P_\xi q+o(|q|)$（一様）。$\langle P_\xi\rangle=\frac23I$ で $D^2E_\varepsilon(0)=\frac{2c_0}3I$。$B$ の寄与は $\xi$ の奇数次の平均で消える。

## 2　(4)〜(6) と扁長側

- $g=\cos\theta$ から $-g_0f'(g_0)=\varphi'(\theta_0)/\tan\theta_0$。(4) の第2項の符号は $\lambda^2/A-1=-\delta(1-x^2)/A$ で決まり、正しい。
- 部分積分のあとの角括弧は
  $3\delta D-H^2(1-2x^2)=\frac{\delta}{\lambda^2}[3\lambda^2+3\delta x^2-\delta+2\delta x^2]=\frac{\delta}{\lambda^2}[4\lambda^2-1+5\delta x^2]$。**$\varphi$ は現れない。** コストは共通の因子 $t\varphi'(\theta_0)/(3HAD)=\frac23t^2Q(Ht)$ にだけ入る。
- 組内の重み $\cos u,\sin u$ による $x^2$ の平均は $t$。これもコストによらない。
- $t^2Q(Ht)=O(t^{1+\eta})$ で $J_0,J_1$ は有限。$\varphi'>0$ から $J_0>0$、$0<m<1/2$。
- $\lambda>1$：$\delta<0$ なので $5\delta m>5\delta/2$、角括弧 $>\frac32(1+\lambda^2)$、$C_z<0$。$1/2\le\lambda<1$：$4\lambda^2-1\ge0$ と $5\delta m>0$ で $C_z>0$。どちらも (M) を使わない。

## 3　(7)(8) と (M)

- $d\theta/d\log v=\sin\theta\cos\theta$ から $vP'/P=2-\frac{2v^2}{1+v^2}+\sin\theta\cos\theta\frac{\varphi''}{\varphi'}=A_\varphi$。$b=A_\varphi-3$。
- $H$ 微分の交換は $t^{2+j}\,|HtQ'(Ht)|=O(t^{1+j+\eta})$ で足りる。$b$ が零の近くで有界かどうかは要らない。二重積分の絶対可積分性も同じ評価から出る。
- **(M) が効くのは $m'(H)\le0$ の一か所だけ。** 等号は $b$ が $(0,H/2)$ で定数のときに限る。
- **(8) が狭義である理由は $m<1/2$ で、(M) ではない。** $m'H'\ge0$ が零でも、$\lambda(8-10m)>3\lambda$ が残る。

## 4　(9) と必要十分条件

- $\mu_H$ の密度は $P(Ht)w(t)/t$ に比例。$\frac{d}{dt}[t^p\sqrt{1-2t}]=w\,[p\,t^{p-1}-(2p+1)t^p]$ から、比較用の平均は $p/(2p+1)$。密度の比の対数微分は $A_\varphi(\arctan Ht)-p$。
- **下界（$\alpha>0$）。** 非増加だから全域で $A_\varphi\ge\alpha$。$m(H)\ge\alpha/(2\alpha+1)$ が全 $H$ で成り立つ。
- **上界（三つの場合に共通）。** $p>\max(\alpha,0)$ について、$t\ge v_0/H$ に制限すると密度の比は非増加。小さい $t$ を除くと平均は下がらないので、$m(H)\le$（制限した第1の平均）$\le$（制限した第2の平均）$\to p/(2p+1)$。不等号の向きはすべて正しい。$\alpha\le0$ と $\alpha=-\infty$ では $p\downarrow0$ で $0$、$\alpha>0$ では $p\downarrow\alpha$。
- $S(0+)=-1$（$\alpha\le0$）、$S(0+)=\frac{3\alpha-1}{2\alpha+1}$（$\alpha>0$）。$S(1/2)>0$ と狭義の増加から、解があることは $S(0+)<0$、すなわち $\alpha<1/3$ と同値。
- **$\alpha=1/3$。** $S(0+)=0$ で $S$ は狭義に増えるので、すべての $0<\lambda<1$ で $S>0$。解は無い。下界 $m\ge1/5$ からも $S\ge3\lambda^2>0$ と直接出る。
- **漸近条件との同値。** $\alpha<1/3$ なら $P=O(v^p)$、$p<1/3$。$\alpha\ge1/3$ なら $P/v^{1/3}$ は正で非減少なので零に行かない。$P/\varphi'\to1/2$ で移る。中間の場合は無い。

## 5　4.2　(M) なしの存在

- $t\,\partial_tP(Ht)=HtP'(Ht)$ から $HU'=\int_0^{1/2}\partial_t[P(Ht)]\sqrt{1-2t}\,dt$。境界項は $t=0$ で $P(0)=0$、$t=1/2$ で $\sqrt{1-2t}=0$。残りは $+\int P(Ht)w\,dt=N_H$。
- $D_H=U+2N_H$ を入れると、$N_H$ の係数は $2(4\lambda^2-1)+5(1-\lambda^2)=3(1+\lambda^2)$。$D_HS=(4\lambda^2-1)U+3(1+\lambda^2)HU'$。
- $S>0$ なら $\frac{HU'}U-\frac13>\frac{1-4\lambda^2}{3(1+\lambda^2)}-\frac13=-\frac{5\lambda^2}{3(1+\lambda^2)}\ge-\frac5{3H^2}$。$\int_1^\infty H^{-3}dH<\infty$ なので $U/H^{1/3}$ は正の下界をもつ。
- 他方 $P/v^{1/3}$ は有界（零の近くで $O(v^{5/3+\eta})$、無限遠で零）なので、優関数 $t^{-2/3}\sqrt{1-2t}$ で $U/H^{1/3}\to0$。**矛盾は成立する。**
- 「解が一つも無い」から「全扁平側で $S>0$」へは、連続性と $S(1/2)>0$ で移れる。
- 全角度で $A_\varphi\ge1/3$ なら $m\ge1/5$、$S\ge3\lambda^2$。非存在の十分条件も通る。

## 6　§5 の反例

- $\varphi_M'=\tan\theta+M\chi(\tan\theta)$ は正で滑らか、零の近くでは $\tan\theta$。$\eta=1$ で (A) を満たす。
- $t_2$ の上限は $\frac{1-4\lambda_0^2}{5(1-\lambda_0^2)}<\frac15$。$\lambda_0$ で追加部分が見えるのは $t_1<t<t_2$ だけで、そこで $4\lambda_0^2-1+5(1-\lambda_0^2)t<0$。$J_0S$ は $\varphi'$ について線形なので、$M$ の係数は厳密に負。大きい $M$ で $S(\lambda_0)<0$。
- $H\to\infty$ では $H^2t^2Q_0(Ht)\to\frac12$（上からも $\frac12$ で抑えられる）。追加部分は一様有界で各点で零へ行く。$\int w=1$、$\int tw=\frac13$ から $m_M(\infty)=\frac13$、$S(0+)=\frac23>0$。
- $S$ の符号は $0+$ で正、$\lambda_0$ で負、$1/2$ で正。**少なくとも二つの解がある。** 元の $-\log\cos\theta$ には解が無く、直角の近くで $\varphi'$ は完全に一致する。冒頭の「直角付近だけからは判別できない」も出る。
- (10) は $S(\lambda)\le0$ の書き換えで、存在と同値。

## 7　§6 の表

|行|$\sin\theta\cos\theta\,\varphi''/\varphi'$|$A_\varphi$|$\alpha$|(M)|扁平解|
|---|---|---|---|---|---|
|$\theta^2$|$\sin\theta\cos\theta/\theta$|表のとおり|0|2項とも減少|一つ|
|$1-\cos\theta$|$\cos^2\theta$|$3\cos^2\theta$|0|減少|一つ|
|$\sin^2\theta$|$\cos2\theta$|$3\cos^2\theta-\sin^2\theta$|$-1$|$-1+4/(1+v^2)$|一つ|
|$-\log\cos\theta$|$1$|$1+2\cos^2\theta$|1|減少|なし|
|$\varphi'=(\tan\theta)^a$|$a$|$a+2\cos^2\theta$|$a$|減少|$a<1/3$ で一つ、$a\ge1/3$ でなし|

- (A) は全行で成り立つ。最後の行は $\eta=\min(a,1)$ でよい。
- **球で $0<a<1$ のとき。** $\theta/r\to|P_\xi e|$ は一様、$\varphi\sim\theta^{a+1}/(a+1)$、$kW\to1+\frac34\varepsilon\mathbf a\cdot\xi$。極限は正で、$E_\varepsilon(0)=0$、$a+1<2$ なので二階の対称差商は発散する。(2) の最後を球に無条件には使えない、という注意は正しい。

## 8　点での突き合わせ（証明ではない）

[point_check.py](point_check.py) と[出力](point_check_output.txt)。Python 3.13.18、mpmath 1.3.0、浮動小数。

- 定義を $q$ で差分した値と (3)〜(6) を、四つのコスト、三つの軸比で比べた。$\varphi'=(\tan\theta)^{0.2}$ は (4) と (6) を比べた。
- 同じ $0.2$ 乗のコストで、勾配の差商が二階微分の積分に収束した（$\lambda=1/2$、軸方向）。
- (7)(8)(9)、表の $A_\varphi$、解の有無、4.2 の二つの恒等式、球での極限も合った。
- (M) を破り漸近条件を満たすコストを一つ作り、解があることを見た。
- §5 は $\lambda_0=1/4$、$t_1=1/20$、$t_2=1/8$、$M=400$ の具体例で、$S$ の符号が $\lambda=10^{-5},\,1/4,\,1/2$ で正、負、正になった。
- 最初の版では、二階微分の行に私が足した「収束の速さ」の検査が落ちた。原因は $x=0$ の特異性に対する私の求積の誤差で、$x=y^5$ と置き換えて直した。速さは設計書の主張ではないので、その検査は外した。
- $\theta^2$ の扁平零点の位置は計算していない。T2 の本番が未承認のためである。
