# 命題 A の導出査読稿　半径の両端を含む区間評価

2026-12-08 JST ｜ DIAGNOSTIC_ONLY ｜ 査読前。裁定 a0d86ab に基づく。本文書と同じ commit の [固定計画](PLAN.md) が、式の使用範囲と停止規則を定める。

## 1　量と測度

主矩形上で $L=\operatorname{diag}(1,s,st)$、短・中軸を $i=1,2$ とする。$e_i$ は単位ベクトル、$e(r)=E(re_i)$、$g_i=e'$、$H_i(r^2)=g_i(r)/r$。以下の角括弧 $\langle\cdot\rangle$ は単位球面の**確率**測度 $d\omega/(4\pi)$ による平均である。積分変数を $\xi$ として

$$
v=\xi-re_i,\quad h=|v|,\quad d=|Lv|,\quad
p=Lv/d,\quad n=L^{-T}\xi/|L^{-T}\xi|,\quad
\gamma=p\cdot n,\quad k=1-r\xi_i,\quad J=k f(\gamma),\quad f(x)=\arccos^2 x .
$$

$e=\langle J\rangle$ である。$0\le k=\xi\cdot v\le h$、$0\le\gamma=k/(d|L^{-T}\xi|)\le1$。形の閉箱 $P$ で $m=\inf_P\min_j\ell_j>0$、$b=\sup_P\ell_i$、$K=b/m$ と置く。$d\ge mh$。この座標規約では主矩形全体で $m=1$、短軸 $K=1$、中間軸 $K\le16/5$ を選べる。$s,t$ の中点で定数を決める必要はない。

## 2　中心と中間半径

鏡映により $e$ は偶関数。中心付近では $d$ が正の下界を持ち、積分は解析的である。$A_i=e''(0)$、$B_i=e^{(4)}(0)/6$。$e'(0)=e'''(0)=0$ を用いると $H_i(r^2)=\int_0^1 e''(vr)\,dv$。これを $r$ で微分し $e'''(vr)=r\int_0^v e^{(4)}(wr)\,dw$ を入れ、積分順序を替えると

$$
H_{i,u}(r^2)=\tfrac14\int_0^1(1-v^2)e^{(4)}(vr)\,dv,\qquad H_{i,u}(0)=B_i,\quad u=r^2 .
\tag{1}
$$

**四階だけで閉じる剰余。** $0\le r\le R_c\le1/4$、$p_{\rm sh}\in P$ とし、$I_4$ は形箱全体・$[0,R_c]$ での $e^{(4)}$ の包囲、$I_{40}$ は同じ形箱・$r=0$ での包囲とする。重みが非負で積分は $1/6$ だから $H_{i,u}\in I_4/6$。$M=\sup|I_4-I_{40}|$ とおけば

$$
|H_{i,u}(u)-B_i|\le M/6,\qquad
|H_i(u)-A_i-B_i u|\le uM/6,\qquad
H_i(u)\in[A_i]+u I_4/6 .
\tag{2}
$$

最初の二式では $A_i,B_i$ は同じ形での値である。別々の区間による差は過大でも上界になる。実際の区間計算では $u$ を対象半径箱の二乗区間に置く。真の曲線上だけで負と分かった $B_i$ を $[B_i](P)$ に代入してはならない。

**四階の被積分関数。** $F_j=f^{(j)}(\gamma),\ \gamma_j=\partial_r^j\gamma$、$k'=-\xi_i$ と書く。形と積分変数を固定すると

$$
\begin{aligned}
J^{(4)}={}&k\{F_4\gamma_1^4+6F_3\gamma_1^2\gamma_2
+3F_2\gamma_2^2+4F_2\gamma_1\gamma_3+F_1\gamma_4\}\\
&+4k'\{F_3\gamma_1^3+3F_2\gamma_1\gamma_2+F_1\gamma_3\}.
\end{aligned}
\tag{3}
$$

$\gamma_j$ は $d^2=\sum_j\ell_j^2(\xi_j-r\delta_{ij})^2$ と $\gamma=k(d^2)^{-1/2}/|L^{-T}\xi|$ の四次までの Taylor 係数から得る。具体的には $Y(X)=d^2(r+X)$、$V(X)=Y(X)^{-1/2}$ とし、$YV^2=1$ の各次数で $V_0=1/\sqrt{Y_0}$、$V_j$ の一次係数 $2Y_0V_0>0$ を使って順に解く。$\gamma_j$ は積の第 $j$ 係数の $j!$ 倍である。$Y_0\ge m^2(1-R_c)^2$。角セルでの自然区間とこの幾何下界を交差する。$f$ の導関数は論文 II 付録 A.5 の $1-\gamma$ による正係数級数（96 項、符号を外した微分級数の第97項の $5/2$ 倍が尾上界）で端 $\gamma=1$ まで包める。四階積分の剰余は角セル上の値域積分で保証し、求積点間の滑らかさを仮定しない。

**中間。** $r>0$ では $H_i=e'/r$、$2r^2H_{i,u}=e''-H_i$。$g_i$ と $e''$ は下の式 (4) の平均で評価する。$r$ の下端が正なら区間除算ができる。$H_i=0$ で $e''<0$ なら $H_{i,u}<0$。$r=0$ を含む箱では式 (1)–(2) を使う。

## 3　極側の特異性を支配する定数

以下は査読を先行させる箇所である。$r<1$ では通常微分、$r=1$ では $\xi=e_i$ を除いた 被積分関数の内側極限を扱う。$a=Le_i$、$c=p\cdot a$ とすると $d'=-c$、$|c|\le b$ で、

$$
p'=(-a+cp)/d,\qquad p''=\{-2ca+(3c^2-|a|^2)p\}/d^2 .
$$

従って $|p'|\le b/d$（直交射影）、$|p''|\le4b^2/d^2$。三階は接触点を除いた外側だけで使う。$d^{-1}$ の二階・三階の分子はそれぞれ $3c^2-|a|^2$、$15c^3-9c|a|^2$（分母 $d^3,d^4$）。$p=(Lv)d^{-1}$ と積を微分して $|p'''|\le(24+3\cdot2)b^3/d^3$。$n$ は半径に依らず単位なので、同じ評価が $\gamma_j$ にも成り立つ。

$\theta=\arccos\gamma\in[0,\pi/2]$ とする。$|f'|=2\theta/\sin\theta\le\pi$。また $f''=2(\sin\theta-\theta\cos\theta)/\sin^3\theta$ は $0\le f''\le2$。分子の非負は $\int_0^\theta x\sin x\,dx\ge0$、上界は $\sin\theta\cos\theta\le\theta$ から従い、端は極限を取る。付録 A.5 の級数の係数が非負なので $|f'''|$ の最大は $\gamma=0$。$\arccos x=\pi/2-\arcsin x$ の原点展開から $f'''(0)=-\pi$。したがって三階にも $|f'''|\le\pi$ を使える。

$$
J'=k'f+k f'\gamma_1,\qquad
J''=2k'f'\gamma_1+k(f''\gamma_1^2+f'\gamma_2).
\tag{4}
$$

$k\le h,\ |k'|\le1$ より形箱全体に共通の定数を得る。

$$
\begin{aligned}
|J'|&\le C_1=\pi^2/4+\pi K,\\
|J''|&\le C_2/h,\qquad C_2=2\pi K+(2+4\pi)K^2,\\
|J'''|&\le C_3/h^2,\qquad C_3=3(2+4\pi)K^2+(31\pi+24)K^3 .
\end{aligned}
\tag{5}
$$

最終行は $J'''=3k'(f''\gamma_1^2+f'\gamma_2)+k(f'''\gamma_1^3+3f''\gamma_1\gamma_2+f'\gamma_3)$ から従う。$1/h^2$ を極で全球積分する操作はない。台帳には $K$ と各 $C_j$ の外向き上端を残す。$\pi$ の上界を有理数 $22/7$ に置き換えてもよい。

### 3.1　球冠の質量と外側

$w=|\xi-e_i|$（弦長）、球冠を $0\le w\le\eta$、$0<\eta\le2$ とする。$\xi_i=1-w^2/2$ より、方位を平均した正規化測度は $w\,dw/2$。また $h^2=(1-r)^2+rw^2$ なので、$r\ge r_0>0$ では次の正確な積分と一様上界を得る。

$$
\mu(\mathrm{cap})=\eta^2/4,\qquad
\int_{\mathrm{cap}}\frac{d\mu}{h}
=\frac{\sqrt{(1-r)^2+r\eta^2}-(1-r)}{2r}
=\frac{\eta^2}{2(\sqrt{(1-r)^2+r\eta^2}+1-r)}
\le \frac{\eta}{2\sqrt{r_0}} .
\tag{6}
$$

従って $g_i$ の球冠寄与は絶対値 $C_1\eta^2/4$ 以下、$e''$ は $C_2\eta/(2\sqrt{r_0})$ 以下。$r=1$ では後者の正確な重みは $\eta/2$。$\eta=2$ とすると $\int_{S^2}h^{-1}d\mu=1$（$r=0$ でも直接 1）。球冠の補集合では $d\ge m\sqrt{r_0}\eta$。よって式 (4) を接触除算なしに全形・半径箱・角セルで包める。外側を固定して極限を取り、次に (6) の球冠を縮めると、形も動く極限で $g_i,e''$ の連続トレース $T_i,N_i$ が得られる。$\xi=e_i,r=1$ で被積分関数を評価する必要はない。

### 3.2　極の符号を半径区間に移す

式 (5)–(6) より $|e''|\le C_2$、従って $|g_i(r)-T_i|\le C_2(1-r)$。極端で $T_i=0$ になる形には次の二通りの Hessian 包囲を用意する。

1. $r\in[r_0,1]$ の全域で球冠を (6)、外側を (4) で直接包み、和の上端を取る。
2. 同じ形での $e''(r)$ と $N_i=e''(1^-)$ の差を包む。球冠の二寄与は (6) の和。外側は $r$ から 1 の線分で $h^2\ge r_0 w^2$ を使い、(5) の三階上界を積分する。$\int_{\eta}^2 w\,dw/(2r_0w^2)=\log(2/\eta)/(2r_0)$。したがって $\delta=1-r_0$ に対し

$$
|e''(r)-N_i|\le
C_2\frac{\eta}{2}(1+r_0^{-1/2})
+C_3\frac{\delta}{2r_0}\log(2/\eta)
=:M_{\rm pole}(P,r_0,\eta).
\tag{7}
$$

この評価には極での三階トレースは要らない。$0<\delta\le1/4$ なら、たとえば $\eta=\delta$ と選んだ右辺は $\delta\downarrow0$ で零に収束する。$\delta=0$ は $N_i$ 自体で扱う。形箱全体の $[N_i](P)$ の上端に (7) を加えても負なら、この半径帯の根はすべて下向きである。逆に加えた上端が零を含む場合は未決である。論文 II が $T_i=0$ のグラフ上で与える $N_i<0$ だけからは、形箱全体でこの加算を行えない。

**査読で照合する箇所。** (i) 確率測度の $1/2$ と $\eta$ の弦長規約、(ii) 形箱の $m,b$ と $|p'|,|p''|,|p'''|$、(iii) $f$ の導関数の端、(iv) 三階上界を使う球冠外の領域、(v) (2) と (7) の端点行をどの形集合に移せるか。極の導出の査読結果と固定版を実装承認に結び付ける。

[論文 II 公開原稿 §§2, 6、付録 A](https://github.com/cotaxxxx/bg-triaxial-family/blob/a0d86abb494b40f14e7b241dfdd2e6865beaeb67/manuscripts/paper-ii-v1.0/Paper_II_v1_0_EN.md) ／ [対応条件の固定導出](https://github.com/cotaxxxx/bg-triaxial-family/blob/04051b610bd1ada9992e8912a3bdad4954ae929c/evidence/astra/2026-11-27/PAPER_II_CORRESPONDENCE/DERIVATION.md)
