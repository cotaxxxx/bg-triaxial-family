# 角度コストと、一次密度の偏りで中心が停留点にとどまる軸比

2026-12-28 ｜ ChatGPT Codex（Astra）｜ DIAGNOSTIC_ONLY ｜ 手証明案・独立確認前

[依頼書](https://github.com/cotaxxxx/bg-triaxial-family/blob/3896800ee74e130dd78cb62bbb73c62ac8303a74/evidence/chat/2026-12-28/MASS_PREP/REQUEST_DESIGN_GENERAL_COST.md)の基点は 3896800ee74e130dd78cb62bbb73c62ac8303a74。[採用設計](https://github.com/cotaxxxx/bg-triaxial-family/blob/04a993e89e0038b088d4c1dcf2e6bf4f3f01babd/evidence/astra/2026-12-28/MASS_THIN_OBLATE_DESIGN/DESIGN.md) 04a993e89e0038b088d4c1dcf2e6bf4f3f01babd の記号を用いる。式 (1)〜(8) は同設計の同番号の式に対応する。

## 短い論文に入れる定理案

ここで「中心が動かない」とは、球に写した座標での密度 $1+\varepsilon\mathbf a\cdot x$、$|\mathbf a|=1,\ 0<|\varepsilon|\le1$ に対し、幾何学的中心が角度エネルギーの停留点にとどまることをいう。一方向でそうなることと、全方向・全許容振幅でそうなることは同値である。

**基本仮定 (A)**　$\varphi(0)=0$、$\varphi$ は $[0,\pi/2)$ で $C^1$、$(0,\pi/2)$ で $C^2$、内部で $\varphi'>0$。ある $0<\eta\le1$ について、零の近くで

$$
 |\varphi'(\theta)|\le K\theta^\eta,\qquad
 |\varphi''(\theta)|\le K\theta^{\eta-1}.
$$

**追加条件 (M)**　次の関数が $0<\theta<\pi/2$ で非増加である。

$$
 A_\varphi(\theta)=2\cos^2\theta+
 \sin\theta\cos\theta\,\frac{\varphi''(\theta)}{\varphi'(\theta)} .
$$

**定理案。** (A) の下で球は常に該当し、扁長側には該当する形がない。球以外の候補は $0<\lambda<1/2$ に限られる。(M) も成り立てば、球以外の形は高々一つであり、

$$
 \boxed{\ \text{扁平解がただ一つある}\quad\Longleftrightarrow\quad
 \varphi'(\theta)=o\!\left((\tan\theta)^{1/3}\right)
 \quad(\theta\uparrow\pi/2).\ }
$$

その扁平解は単純零点である。(M) を外しても上の漸近条件は存在の十分条件になる。一方、一般には直角付近の $\varphi'$ だけから存在と非存在を判別できない。§5 に反例を示す。

## 1　G1　一次密度の恒等式と微分可能性

$L=\operatorname{diag}(1,1,\lambda)$、$\lambda>0$、$p=Lq,\ |q|<1$ とし、$\xi\in S^2$ に関する球面確率平均を $\langle\cdot\rangle$ と書く。

$$
 k=1-q\cdot\xi,\quad g=\frac{k}{|L(\xi-q)|\,|L^{-1}\xi|},
 \quad \theta=\arccos g,\quad F=k\varphi(\theta),\quad E=\langle F\rangle .
$$

形を固定すると、開球内の任意のコンパクト集合で $g$ に正の下界がある。従って $\pi/2$ での有限性は要求しない。錐の重みとその平均はコストに依存せず、

$$
 W=3\int_0^1[1+\varepsilon\mathbf a\cdot((1-s)q+s\xi)]s^2\,ds
 =1+\tfrac{\varepsilon}{4}\mathbf a\cdot(q+3\xi),\qquad
 \langle kW\rangle=1
$$

である。最後は $\langle k\xi\rangle=-q/3$ による。従って

$$
 B(q)=qE(q)/3+\langle\xi F\rangle,\qquad
 E_\varepsilon(q)=E(q)+\tfrac34\varepsilon\mathbf a\cdot B(q).
 \tag{1}
$$

同時反転で $E$ は偶、$B$ は奇。$C_{ij}=\partial_{q_i}B_j(0)$ とすると

$$
 E_\varepsilon(0)=E(0),\qquad
 \nabla E_\varepsilon(0)=\tfrac34\varepsilon C\mathbf a,\qquad
 D^2 E_\varepsilon(0)=D^2 E(0).
 \tag{2}
$$

(A) の下で初めの二式は全形で成立する。最後の式は $\lambda\ne1$ で成立し、球でも $\lim_{\theta\downarrow0}\varphi'(\theta)/\theta$ が有限なら成立する。以下はこの区別の根拠である。

### 零角を含む微分の正当化

$n=L^{-1}\xi/|L^{-1}\xi|$、$V(q,\xi)=L(\xi-q)\times n$、$b(q,\xi)=L(\xi-q)\cdot n=k/|L^{-1}\xi|$ とおく。$\theta=\arctan(|V|/b)$ で、中心近傍では $b$ は一様に正、$V,b$ は $q$ のアフィン関数である。(A) から $V=0$ でも $F$ は $q$ について $C^1$ で、零角での一次微分は零。$V\ne0$ ではノルムの一次微分が有界、二次微分は $O(1/|V|)$ だから

$$
 |\nabla_q F|\le K_\lambda |V|^\eta,\qquad
 |D_q^2F|\le K_\lambda |V|^{\eta-1}.
$$

定数は中心近傍を固定して取る。一次微分の交換は有界性から従う。$\lambda\ne1$ とし $V_0=V(0,\xi)$ と書く。$|V_0|=|\lambda^{-1}-\lambda|\,|\xi_3|\sqrt{1-\xi_3^2}/|L^{-1}\xi|$。$|V-V_0|\le K_1|q|$ として、$|V_0|>2K_1|q|$ では線分上の二次微分の評価、$0<|V_0|\le2K_1|q|$ では両端の一次微分の評価によって

$$
 \frac{|\nabla F(q,\xi)-\nabla F(0,\xi)|}{|q|}
 \le K_2 |V_0|^{\eta-1}.
$$

後者では $|q|^{\eta-1}\le \mathrm{const.}\,|V_0|^{\eta-1}$ を使った。右辺は $x=|\xi_3|$ で $[x\sqrt{1-x^2}]^{\eta-1}$ の定数倍以下で可積分。$V_0=0$ は零測度なので、一次展開の剰余を $|q|$ で割って優収束を使える。$\xi$ を掛けた項も同様であり、中心で二階微分が存在する。奇関数 $B$ の二階微分は零である。

球では $V_0=0$ が全方向に及ぶ。$P_\xi=I-\xi\xi^T$ とすると $|V|=|P_\xi q|,\ b=k$。$\varphi'(\theta)/\theta\to c_0<\infty$ なら $\nabla_q F=c_0P_\xi q+o(|q|)$ が一様に成り立つ。実際、$\theta=\arctan(|P_\xi q|/k)$ の微分で $|P_\xi q|$ の分母は $\varphi'(\theta)$ により消え、$k$ の微分に由来する項は $O(|q|^2)$ である。よって球で $D^2E_\varepsilon(0)=(2c_0/3)I$。条件の要る例は §6 に記す。

### 行列の形

各 $\xi$ で $F(u\xi,\xi)=(1-u)F(0,\xi)$ が原点付近で成立する。従って $\operatorname{tr} C=E(0)+\langle\xi\cdot\nabla_q F(0,\xi)\rangle=0$。鏡映と面内の軸交換から

$$
 C=C_z\operatorname{diag}(-1/2,-1/2,1).
 \tag{3}
$$

これが一方向と全方向の同値性を与える。球では全軸が同等なので $C=0$。以降、$\lambda\ne1$ とする。

## 2　G2　式 (4)〜(6) の拡張と扁長側の除外

$x=|\xi_3|$ は $[0,1]$ 上一様。次の記号を用いる。

$$
 \delta=1-\lambda^2,\quad H=|\delta|/\lambda,\quad
 t=x\sqrt{1-x^2},\quad A=1-\delta x^2,\quad
 D=1+(\lambda^{-2}-1)x^2,\quad AD=1+H^2t^2.
$$

中心では $g_0=(AD)^{-1/2}$、$\theta_0=\arctan(Ht)$。ここでは角を常に非負に取る。$f(g)=\varphi(\arccos g)$ とすると、$0<x<1$ で

$$
 \partial_{q_3}g(0,\xi)=g_0\xi_3(\lambda^2/A-1),\qquad
 -g_0f'(g_0)=\frac{\varphi'(\theta_0)}{Ht}.
$$

(1) の $B_3$ を微分して

$$
 C_z=\int_0^1\left[
 (1/3-x^2)\varphi(\theta_0)+
 \frac{\delta t^2}{A}\frac{\varphi'(\theta_0)}{Ht}\right]dx .
 \tag{4}
$$

$-g_0 f'(g_0)$ 単体が端で有界とは限らない。積のまま扱えば (A) で十分である。第1項を原始関数 $x(1-x^2)/3$ で部分積分する。$\theta_0'=H(1-2x^2)/(\sqrt{1-x^2}\,AD)$ で、端の積は零、微分は可積分である。両項を合わせると

$$
 C_z=\int_0^1\frac{t\varphi'(\theta_0)}{3HAD}
 \left[3\delta D-H^2(1-2x^2)\right]dx.
$$

角括弧は $\delta[4\lambda^2-1+5\delta x^2]/\lambda^2$。そこで

$$
 Q(v)=\frac{\varphi'(\arctan v)}{2v(1+v^2)}\quad(v>0),\qquad
 C_z=\frac{2\delta}{3\lambda^2}\int_0^1
 t^2 Q(Ht)[4\lambda^2-1+5\delta x^2]\,dx .
 \tag{5}
$$

$\varphi(\theta)=\theta^2$ で元の $Q$ に戻る。一般には $Q(v)=O(v^{\eta-1})$ であり、$Q(0)$ を指定しない。球は (3) で処理済みである。

$x=\sin u$ で $u$ と $\pi/2-u$ を組にする。共通の $t=\sin u\cos u$ に対して、重み $\cos u,\sin u$ による $x^2$ の平均は $t$、重みの和に $du$ を掛けると $dt/\sqrt{1-2t}$。従って

$$
 w(t)=(1-2t)^{-1/2},\quad
 J_j(H)=\int_0^{1/2}t^{2+j}Q(Ht)w(t)\,dt\ (j=0,1),\qquad
 m(H)=J_1(H)/J_0(H),
$$

$$
 \boxed{ C_z=\frac{2\delta}{3\lambda^2}J_0(H)
       [4\lambda^2-1+5\delta m(H)] .}
 \tag{6}
$$

正の密度が開区間全体にあるので $J_0>0$、$0<m<1/2$。

- $\lambda>1$ では $\delta<0$ だから角括弧は $4\lambda^2-1+5\delta/2=3(1+\lambda^2)/2$ より大きい。従って **$C_z<0$**。
- $1/2\le\lambda<1$ では角括弧は正で **$C_z>0$**。

この二つは (M) を要しない。

## 3　G3　式 (7)(8) と一意性

$v>0$ で

$$
 P(v)=v^3Q(v)=\frac{v^2}{2(1+v^2)}\varphi'(\arctan v),\qquad
 b(v)=\frac{vQ'(v)}{Q(v)} .
$$

対数微分を取ると $b(v)+3=vP'(v)/P(v)=A_\varphi(\arctan v)$。従って (M) は $b$ が非増加という条件である。$P$ はここでは一変数の正関数であり、元の設計の求積用の記号とは区別する。

$J_0$ の測度を正規化したものを $\mu_H$ とする。固定した $H>0$ の近傍では (A) より $v Q'(v)=O(v^{\eta-1})$ が零の近くで成り立つ。よって $H$ 微分と積分の交換、および以下の共分散の絶対可積分性が従う。$b$ 自身の有界性は仮定しない。

$$
 Hm'(H)=\operatorname{Cov}_{\mu_H}(t,b(Ht))
 =\frac12\iint(t-s)[b(Ht)-b(Hs)]\,d\mu_H(t)d\mu_H(s)\le0 .
 \tag{7}
$$

最後の不等式が (M) を使う箇所である。$b$ が $(0,H/2)$ で定数なら等号でよい。扁平側では $H=1/\lambda-\lambda$ とし、(6) の角括弧を $S(\lambda)$ とする。$H'=-1-\lambda^{-2}<0$ なので

$$
 S'(\lambda)=\lambda(8-10m)+5(1-\lambda^2)m'(H)H'
 >3\lambda>0 .
 \tag{8}
$$

厳密性は $m<1/2$ による。扁平零点は高々一つで、あれば (6) の前因子が正なので $C_z'>0$。一般のコストで球も単純零点になるとは主張しない。

## 4　G4　直角付近の成長による判定

### 4.1　(M) の下での必要十分条件

$\alpha=\lim_{\theta\uparrow\pi/2}A_\varphi(\theta)$ とする。非増加なので有限値または $-\infty$ である。次の極限を手で決められる。

$$
 \lim_{H\to\infty}m(H)=
 \begin{cases}
   0 & (\alpha\le0),\\
   \alpha/(2\alpha+1) & (\alpha>0).
 \end{cases}
 \tag{9}
$$

実際、$\mu_H$ の密度は $P(Ht)w(t)/t$ に比例する。$p>0$ に対し比較用の密度 $t^{p-1}w(t)$ の平均は $p/(2p+1)$ である。これは $t^p\sqrt{1-2t}$ の微分を両端間で積分すれば分かる。二つの密度の比は定数を除いて $P(Ht)/t^p$ で、その対数を $\log t$ で微分すると $A_\varphi(\arctan Ht)-p$ になる。密度比が非減少なら第1の平均は第2以上、非増加なら第2以下である。これは第2の確率測度で $t$ と密度比の共分散を (7) の二重積分の形にすれば従う。

$\alpha>0$ なら $p=\alpha$ で全区間の密度比は非減少となり、下界が出る。上界には任意の $p>\max(\alpha,0)$ を取る。ある $v_0$ より先で $A_\varphi(\arctan v)<p$。従って $v_0/H\le t<1/2$ に両測度を制限すると、第1の条件付き平均は第2以下である。小さい $t$ を除くと第1の平均は下がらず、第2の条件付き平均は $H\to\infty$ で $p/(2p+1)$ に戻る。$p$ を下げれば (9) が従う。$\alpha=-\infty$ でも同じ上界が使える。

$S(1/2)>0$、$S(0+)=-1+5m(\infty)$ と (8) から、扁平解が存在するのは $\alpha<1/3$ のときに限る。**$\alpha=1/3$ では $S(0+)=0$ だが、すべての正の扁平軸比で $S>0$** である。

最後に $\alpha<1/3$ なら $\alpha<p<1/3$ となる $p$ を取り、十分大きい $v$ で $vP'/P<p$ を積分すると $P(v)=O(v^p)$。$\alpha\ge1/3$ なら $P(v)/v^{1/3}$ は全域で非減少かつ正である。$P(v)/\varphi'(\arctan v)\to1/2$ なので、冒頭の漸近条件による判定と同値になる。

### 4.2　(M) を仮定しない場合の存在の十分条件

$\varphi'(\theta)=o((\tan\theta)^{1/3})$ とする。$P(v)=o(v^{1/3})$ であり、零の近くでは $P(v)=O(v^{2+\eta})$。次の正の関数を導入する。

$$
 D_H=H^3J_0,\qquad N_H=H^3J_1,\qquad
 U(H)=D_H-2N_H=\int_0^{1/2}P(Ht)\sqrt{1-2t}\,\frac{dt}{t}.
$$

$U$ を微分して $t$ で部分積分すると、両端の項が消え、
$HU'(H)=\int_0^{1/2}P(Ht)w(t)\,dt=N_H$。一方、$P(v)/v^{1/3}$ は全域で有界であるから、$t^{-2/3}\sqrt{1-2t}$ の定数倍を優関数にして $U(H)/H^{1/3}\to0$ が従う。

扁平解が一つもなければ連続性から全扁平側で $S>0$。そこで $\lambda$ を $H=1/\lambda-\lambda$ の逆関数として

$$
 0<D_H S=(4\lambda^2-1)U+3(1+\lambda^2)HU',
 \qquad
 \frac{d\log(U/H^{1/3})}{d\log H}>
 -\frac{5\lambda^2}{3(1+\lambda^2)}\ge-\frac5{3H^2}.
$$

最後は $H\lambda=1-\lambda^2<1$ による。右端は $H\ge1$ で $d\log H$ に関して可積分なので、$U(H)/H^{1/3}$ は正の下界をもち、矛盾する。従って少なくとも一つある。非存在の十分条件として、全角度で $A_\varphi\ge1/3$ なら §4.1 の密度比比較から $m(H)\ge1/5$、従って $S(\lambda)\ge3\lambda^2>0$ である。

## 5　G4 の限界　直角付近の導関数が同じでも個数が異なる例

基本のコストを $\varphi_0=-\log\cos\theta$ とする。§6 のとおり扁平解はない。$0<\lambda_0<1/2$ を固定し、$H_0=1/\lambda_0-\lambda_0$ とする。

$$
 0<t_1<t_2<\frac{1-4\lambda_0^2}{5(1-\lambda_0^2)}<1/2 .
$$

$(H_0t_1,H_0t_2)$ 内に台をもつ、恒等的に零でない非負の滑らかな関数 $\chi$ を選び、

$$
 \varphi_M(0)=0,\qquad
 \varphi_M'(\theta)=\tan\theta+M\chi(\tan\theta),\qquad M>0
$$

と定める。これは (A) を満たし、零と直角の両近傍で導関数が元と一致する。(6) の $J_0 S$ を一つの積分として見ると、$\lambda_0$ での $M$ の係数は厳密に負である。追加重みの台で $4\lambda_0^2-1+5(1-\lambda_0^2)t<0$ だからである。従って十分大きい固定 $M$ で $S(\lambda_0)<0$。

他方、$\lambda=1/2$ では正。さらに $H\to\infty$ で基本の $Q_0(v)=1/[2(1+v^2)]$ に対し、$H^2t^2Q_0(Ht)\to1/2$ で $1/2$ 以下である。追加部分は $Ht$ が固定コンパクト区間にあるときだけ寄与し、$H^2t^2(Q_M-Q_0)(Ht)$ は一様有界で各 $t>0$ で零に収束する。優収束により $m_M(\infty)=\int tw\,dt/\int w\,dt=1/3$。従って $S(0+)>0$ であり、$\lambda_0$ の両側に少なくとも一つずつ扁平解がある。

これで (A) だけでは直角付近の $\varphi'$ の完全な一致さえ個数と存在を決めないことが分かる。一般の残る場合には、次が各コストについての正確な判定式である。

$$
 \exists\,0<\lambda<1/2:\quad
 m(1/\lambda-\lambda)\le\frac{1-4\lambda^2}{5(1-\lambda^2)} .
 \tag{10}
$$

等号ならその点が解で、厳密な不等号なら $\lambda=1/2$ までの間に解がある。(M) や §4.2 の条件に入らず、(10) の成否を別途示していない個々のコストは **未決**。上の反例についても厳密な個数は未決であり、二つ以上という主張に限る。

## 6　G5・G6　例と臨界指数

$v=\tan\theta$ とする。表の件数は球を除いた扁平側だけを数える。

| コストまたはその導関数 | $A_\varphi(\arctan v)$ | $\alpha$ | 扁平解 |
|---|---|---|---|
| $\theta^2$ | $(2+v/\arctan v)/(1+v^2)$ | $0$ | 一つ |
| $1-\cos\theta$ | $3/(1+v^2)$ | $0$ | 一つ |
| $\sin^2\theta$ | $(3-v^2)/(1+v^2)$ | $-1$ | 一つ |
| $-\log\cos\theta$ | $1+2/(1+v^2)$ | $1$ | なし |
| $\varphi'=(\tan\theta)^a,\ a>0$ | $a+2/(1+v^2)$ | $a$ | $0<a<1/3$ で一つ、$a\ge1/3$ でなし |

各行は (A) を満たす。最初の行の $v/[(1+v^2)\arctan v]$ の導関数の分子は $(1-v^2)\arctan v-v<0$。残る行も表示式から (M) が従う。**$-\log\cos\theta$ は最後の族の $a=1$ で、中心が停留点に残るのは球だけ**である。最後の族では $m(\infty)=a/(2a+1)$ なので $S(0+)=(3a-1)/(2a+1)$ とも確認できる。表の「一つ」は各コストごとの個数を指す。軸比の共通性は主張しない。

**球での注意。** 最後の族では指数 $a$ と密度方向 $\mathbf a$ を区別する。$\eta=\min(a,1)$ と取れる。$a=1$ で $c_0=1$、$a>1$ で $c_0=0$。$0<a<1$ なら球の中心で有限のヘッセ行列は存在しない。実際、任意の単位方向 $e$ に対して、球で $q=re,\ r\downarrow0$ とすると $\theta/r\to|P_\xi e|$ が一様で $\varphi(\theta)\sim\theta^{a+1}/(a+1)$。従って

$$
 \frac{E_\varepsilon(re)}{r^{a+1}}\ \longrightarrow\
 \frac{1}{a+1}\left\langle
 (1+\tfrac34\varepsilon\mathbf a\cdot\xi)|P_\xi e|^{a+1}
 \right\rangle
 =\frac{\langle|P_\xi e|^{a+1}\rangle}{a+1}>0 .
$$

奇な部分は消える。$1<a+1<2$ なので中心は停留するが二階の対称差商が発散する。この例で (2) の最後を球にまで無条件に拡張することはできない。扁平解では §1 の可積分性により (2) の三式が揃う。

## 範囲

本稿は中心の停留性と応答零点の分類を扱う。二乗コストの非退化鞍点の結論は、別のコストへ自動的には移らない。一般コストでの中心の型、中心以外の停留点の個数、各扁平解の精密な位置はこの設計では未決である。数値評価とコード作成は行っていない。
