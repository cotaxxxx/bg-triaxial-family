# 平面の楕円の対数角度エネルギー　中心と短軸上の一対

2026-12-29　ChatGPT Codex（Astra）　手証明案・独立確認前  
[依頼書](https://github.com/cotaxxxx/bg-triaxial-family/blob/27dbd66feb51ab8cdcf0d249fe058dc09b86746b/evidence/chat/2026-12-29/ENTROPY_PREP/REQUEST_DESIGN_LOG_COST_PLANE_ELLIPSE.md)　基点 27dbd66feb51ab8cdcf0d249fe058dc09b86746b

## 結論

半軸 $a\ge b>0$、$\lambda=b/a$、$L=\operatorname{diag}(a,b)$ とする。開いた内部で数える。

| 軸比 | 中心 | 中心以外 | 個数 |
|---|---|---|---|
| $0<\lambda<1/3$ | 非退化鞍点、指数 1 | なし | 1 |
| $\lambda=1/3$ | 退化鞍点、短軸方向に四次下降 | なし | 1 |
| $1/3<\lambda<1$ | 非退化極小 | 短軸上に非退化鞍点一対、各指数 1 | 3 |
| $\lambda=1$ | 非退化大域極小 | なし | 1 |

一対の位置は物理座標で
$$
 \boxed{p_\pm=\left(0,\ \pm\tfrac12\sqrt{(3b-a)(a+b)}\right).}
$$
**対が縁に達するのは円になる極限だけ**で、そのときは全周で勾配が消える。

## 1　面積平均と相対エントロピーを閉じた式にする

$p=Lq,\ q=(x,y),\ r=|q|<1,\ h=\sqrt{1-r^2}$ とし、$A=(a+b)/2,\ \delta=(a-b)/(a+b)$ と置く。単位円の一様確率測度を $\sigma$、$\xi=(\cos t,\sin t)$、$k=1-q\cdot\xi$ とする。楕円内部を $K$ とし、

$$
 U(p)=\frac1{\pi ab}\int_K\log|p-z|\,dz,\qquad
 D(r)=\langle k\log k\rangle .
$$

$z=p+\tau(L\xi-p)$ で正規化面積は $2\tau k\,d\tau\,d\sigma$。同じ周上の部分に張る三角形の面積分布は頂点 $p$ で $k\,d\sigma$、中心で $d\sigma$ だから、$D$ は前者の後者に対する相対エントロピー。$2\int_0^1\tau\log\tau\,d\tau=-1/2$ と法線項の偶性から

$$
 U(p)=\langle k\log|L\xi-p|\rangle-\tfrac12,\qquad
 F(p)=\tfrac12+\langle\log|L^{-1}\xi|\rangle+U(p)-D(r).
 \tag{1}
$$

**二次式の直接証明。** 平面を複素平面と見て $w=e^{it},\ P=ax+iby$ と書く。周上の点から $P$ を引くと
$$
 Aw+A\delta w^{-1}-P=Aw(1-u/w)(1-v/w),
 \qquad u+v=P/A,\quad uv=\delta .
$$
二根はともに単位円内にある。実際 $P=0$ では絶対値が $\sqrt\delta<1$ で、中心から $P$ まで線分上を動かしても、単位円上に根が出ればその点が楕円の周上にあることになり矛盾する。

$|u|<1$ で $\log|1-u/w|=-\operatorname{Re}\sum_{m\ge1}(u/w)^m/m$ は一様絶対収束する。$k$ との平均に残るのは定数と一次だけで、対数距離の一次成分は $-(ax\cos t+by\sin t)/A$。従って
$$
 \boxed{U(p)=\log A-\tfrac12+\frac{ax^2+by^2}{a+b}.}
$$
また $|L^{-1}\xi|=(A/ab)|1-\delta w^{-2}|$ なので法線項の平均は $\log(A/ab)$。

**エントロピー。** 角度の原点を取り直すと $k=1-r\cos t=(1+h)|1-\rho w|^2/2$、$\rho=r/(1+h)$。同じ展開で $\log k$ の定数項は $\log((1+h)/2)$、一次成分は $-2\rho\cos t$。よって
$$
 \boxed{D(r)=1-h+\log\frac{1+h}{2}},\qquad
 \boxed{\mathcal F(q):=F(Lq)=\log\frac{(a+b)^2}{4ab}
       +\frac{ax^2+by^2}{a+b}-D(r).}
 \tag{2}
$$

## 2　勾配と型

$g=h/(1+h)$ と書く。$D'(r)=r/(1+h)$ より
$$
 \nabla_q\mathcal F=((g+\delta)x,(g-\delta)y),\qquad
 \nabla_q^2\mathcal F=\operatorname{diag}(g+\delta,g-\delta)
             -\frac{qq^\top}{h(1+h)^2}.
 \tag{3}
$$
$p$ 座標でも合同変換で慣性は変わらない。内部で $g>0$ なので必ず $x=0$。$g$ は半径とともに $1/2$ から 0 へ狭義に減る。非中心解は $0<\delta<1/2$、すなわち $1/3<\lambda<1$ に限り、$g=\delta$ から $h_*=(a-b)/(2b)$、$y=\pm\sqrt{1-h_*^2}$。これが冒頭の一対である。そこで (3) の対角成分は $2\delta>0$ と $-y^2/[h_*(1+h_*)^2]<0$。

中心の二固有値は $1/2\pm\delta$。$\lambda=1/3$ では長軸方向が正で、短軸上は $g=1/2-y^2/8+O(y^4)$ より
$\mathcal F(0,y)-\mathcal F(0,0)=-y^4/32+O(y^6)$。円では $\partial_r\mathcal F=rg>0$（$0<r<1$）である。これで表の全場合が従う。

## 3　縁と三次元との違い

$|q|=1$ への内部極限は
$$
 \nabla_q\mathcal F=\delta(x,-y),\qquad
 \nabla_p F=\delta(x/a,-y/b).
$$
非円では全勾配は周上のどこでも消えない。半径微分だけなら $\delta(x^2-y^2)$ であり、その零点とは区別する。$\lambda\uparrow1$ で一対の正規化半径 $r_*$ は
$$
 1-r_*=\frac{(1-\lambda)^2}{4\lambda^2(1+r_*)}
 \sim\frac{(1-\lambda)^2}{8}.
$$
固定した軸で対の行き先は短軸の両端。円になれば全周で勾配の極限が 0 になるが、内部の停留点は中心だけである。

[回転版](https://github.com/cotaxxxx/bg-triaxial-family/blob/6006d00a85babee8666ff39d8a6ae5b6cc8365cf/evidence/astra/2026-12-29/LOG_COST_SPHEROID_DESIGN/DESIGN.md)・[三軸版](https://github.com/cotaxxxx/bg-triaxial-family/blob/861566458820562664e0301a2e49aa4fdfe9ee26/evidence/astra/2026-12-29/LOG_COST_TRIAXIAL_DESIGN/DESIGN.md)と共通するのは、対数距離平均から相対エントロピーを引く分解、各主軸での半径微分を半径で割った量の狭義減少、中心合流時の四次下降である。三次元の球では縁の正規化半径微分が $1/4$ で、表面通過は球から離れた形で起きる。平面では円でこの値が 0 となり、どれほど円に近い非円でも $\lambda>1/3$ なら一対が残る。

依頼範囲に未証明の項目はない。平面の証明に外部文献や三次元の定理は用いず、数値計算も実行していない。
