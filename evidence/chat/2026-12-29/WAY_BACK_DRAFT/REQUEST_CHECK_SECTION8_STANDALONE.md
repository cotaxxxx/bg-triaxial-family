# 確認の依頼（このファイルだけで読めます）：「球への帰り道」v0.6 第 8 節

リポジトリを開く必要はありません。下の「原稿の抜き書き」だけを使って、次の 1〜4 を自分で導いて確かめてください。答えは、この会話に文章で返してください。push や登録はいりません。

定義：L = diag(l_1,…,l_d)、l_i > 0、d ≥ 2。ξ は単位球面 S^{d-1} の一様な点、⟨ ⟩ はその平均。Φ = ⟨log|Lξ|⟩ + ⟨log|L^{-1}ξ|⟩。O_1, O_2, … は独立で一様な（Haar 測度の）回転。原稿では体積を一定（l_1…l_d = 1）にしている。

1. ζ = Lξ/|Lξ| の、一様な測度に対する密度が 1/((l_1…l_d)|L^{-1}ζ|^d) であること。dΦ が、ζ の分布と一様分布の、二つの向きの相対エントロピーの和に等しいこと（体積が 1 でない場合も）。
2. Φ が、積 L O_n … L O_1 の、最大と最小のリアプノフ指数の差であること。
3. 反磁場係数の式と、言い方の範囲（三次元と一般の次元）。
4. 引用した文献の内容を言い過ぎていないか。書誌に誤りがないか。読めなかった文献は、読めなかったと書く。

返すもの：項目ごとに、正しい／誤り／言い過ぎ／確かめられない、のどれかと、その理由。指摘の件数。使った AI の名前とモデル。

---

# 原稿の抜き書き

## 2 点の量と、形の量

**点の量.** d ≥ 2 とする。半軸を $0<l_1\le l_2\le\cdots\le l_d$、L = diag($l_1,\dots,l_d$) とし、内部の点を Lq（$|q|<1$）、表面の点を Lξ（$|\xi|=1$）と書く。単位球面の上の一様な平均を ⟨·⟩ と書き、

$$
k=1-q\cdot\xi,\qquad \cos\theta=\frac{k}{|L(\xi-q)|\,|L^{-1}\xi|},\qquad F(q)=\langle k\,(-\log\cos\theta)\rangle
$$

と置く。θ は、点 Lq から Lξ への視線と、そこでの外向き法線との角である。k は、点から表面へ広がる細い錐の体積の割合の、密度を表す（単位球面の一様な測度に対する）。停留点は、開いた内部 |q| < 1 で数える。

[1] の結果のうち、使うものを並べる。i を軸の番号とし、0 ≤ s ≤ 1 に対して

$$
A_i(s)=\frac d2\int_0^\infty(1+y)^{-\frac{d+1}2}\,\bigl(1+(1-s)y\bigr)^{\frac d2-1}\prod_{j\ne i}\Bigl(1+\frac{l_j^2}{l_i^2}\,y\Bigr)^{-\frac12}dy,
\tag{1}
$$

$$
B(s)=\frac1{d-1}\Bigl\langle\frac{1-\xi_1^2}{1-s\,\xi_1^2}\Bigr\rangle,\qquad C_i=A_i(0)-\frac1d,\qquad S_i=A_i(1)-\frac1{d-1}
\tag{2}
$$

と置く。$C_i$ は中心での、$S_i$ は表面での符号を決める量である。

- 第 i 軸の上の、中心からの割合 $\sqrt s$ の点が停留点になるのは、$A_i(s)=B(s)$ のとき、そのときに限る（0 < s < 1）。B は連続で狭義に増え、B(0) = 1/d、B(1) = 1/(d − 1) である。$A_i(s)$ は s について連続で、増えない。
- だから、第 i 軸の上に一対があるのは、$C_i>0>S_i$ のとき、そのときに限り、あればちょうど一対である。$S_i<C_i$ である。
- $l_i<l_j$ なら、$C_i<C_j$、$S_i<S_j$ である。最長軸では $C_d>0$、$S_d\ge\frac{d-2}{2(d-1)}$ で、最長軸の上に対はない。
- 比 $l_j/l_i$（j ≠ i）のどれか一つが限りなく大きくなれば、$A_i(0)$ と $A_i(1)$ は 0 に近づく。
- 半軸の長さがすべて違えば、停留点は、中心と、これらの対だけである。

**形の量.** 形は、半軸の対数 $a_i=\log l_i$ で表す。体積を一定にすることは、和 $a_1+\cdots+a_d$ を一定にすることである。一様に拡大しても停留点は変わらないので、和は 0 とする。$H=\{a:\sum_ia_i=0\}$ と書く。中心 q = 0 では k = 1 なので、中心での値は

$$
\Phi(a)=F(0)=\langle\log|L\xi|\rangle+\langle\log|L^{-1}\xi|\rangle
\tag{3}
$$

である。コーシー・シュワルツの不等式から $|L\xi|\,|L^{-1}\xi|\ge|\xi|^2=1$ なので、Φ ≥ 0 である。ほとんどすべての ξ で等号になるのは、半軸がすべて等しいときに限る。だから、H の上で Φ = 0 となるのは、球（a = 0）だけである。Φ には、向きの偏りの大きさという、もう一つの読み方がある（第 8 節）。

**帰り道.** H の上で、ふつうの内積による Φ の勾配に従って

$$
\dot a=-\nabla\Phi(a)
\tag{4}
$$

と形を動かす。点は時間 t による微分である。

勾配を書き下す。第 i 軸の**取り分**を

$$
\pi_i=\Bigl\langle\frac{l_i^2\xi_i^2}{\sum_jl_j^2\xi_j^2}\Bigr\rangle,\qquad
\bar\pi_i=\Bigl\langle\frac{l_i^{-2}\xi_i^2}{\sum_jl_j^{-2}\xi_j^2}\Bigr\rangle
$$

とする。前者はもとの楕円体での、後者は半軸を逆数にした楕円体での取り分である。どちらも、和は 1 である。(3) を微分すると、$\langle\log|L\xi|\rangle$ の $a_i$ による微分は $\pi_i$、$\langle\log|L^{-1}\xi|\rangle$ の微分は $-\bar\pi_i$ なので、

$$
\dot a_i=-g_i,\qquad g_i=\pi_i-\bar\pi_i,\qquad \sum_ig_i=0
\tag{5}
$$

である。取り分は、[1] の量で書ける。ξ を標準正規分布に従うベクトル Z の向きとし、分母を $\frac1b=\frac12\int_0^\infty e^{-bu/2}du$ と書いて平均すると、

$$
\pi_i=\frac12\int_0^\infty\frac{l_i^2}{1+ul_i^2}\prod_{j=1}^d(1+ul_j^2)^{-\frac12}\,du=\frac{A_i(0)}d
\tag{6}
$$

となる。二つ目の等号は、$y=ul_i^2$ と置き換えたものである。$\bar\pi_i$ は、(6) の $l_j$ をすべて $l_j^{-1}$ に替えたものである。

長い軸ほど、$\pi_i$ は大きく、$\bar\pi_i$ は小さい。だから、$g_i$ は長い軸ほど大きい。帰り道では、長い軸が短い軸に対して縮んでいく。


## 第 7 節から（第 8 節が触れる一族。証明は確認の対象外）

$\Phi_\rho=\langle\log|L\xi|\rangle+\rho\,\langle\log|L^{-1}\xi|\rangle$ とする。

**定理 6.** d ≥ 3 とし、$0\le\rho\le\frac{121}{120}$ とする（d = 3 では $\frac{36}{35}$ まででよい）。H の上で、$\Phi_\rho$ の負の勾配に従って形を動かしても、形は球へ収束し、命題 1 と定理 2 が、そのまま成り立つ。だから、一度消えた対は戻らない。ρ ≠ 1 なら、どの次元でも、もとの帰り道とは違う道が現れる。


## 8 これまでの研究との関係

著者の知る限り、この帰り道に沿って、停留点の対の一生を追った研究は見つかっていない。調べた範囲は限られており、存在しないという主張ではない。近い所にある研究を、五つに分けて述べる。

**Φ は、向きの偏りを測っている.** 単位球面の一様な点 ξ を L で伸ばし、その向き ζ = Lξ/|Lξ| だけを見る。楕円体が細長いほど、向きは長い軸のほうへ偏る。ζ の分布は、角度中心ガウス分布と呼ばれ [6]、一様な測度に対する密度は

$$
f(\zeta)=\frac1{(l_1\cdots l_d)\,|L^{-1}\zeta|^d}
$$

である。$|L^{-1}\zeta|=1/|L\xi|$ なので、偏った分布の、一様な分布に対する相対エントロピーは $\mathbb E\log f(\zeta)=d\,\langle\log|L\xi|\rangle-\log(l_1\cdots l_d)$ である。逆に、一様な分布の、偏った分布に対する相対エントロピーは $-\langle\log f(\xi)\rangle=d\,\langle\log|L^{-1}\xi|\rangle+\log(l_1\cdots l_d)$ である。足すと、ちょうど dΦ になる。つまり、dΦ は、二つの分布の、向きを対称にした相対エントロピーである。帰り道は、この偏りが、いちばん速く減る道である。定理 6 の一族は、二つの相対エントロピーを 1 : ρ で足したもので、ρ = 0 は、その片方だけに当たる。(3) の第二項は、Tyler [7] による、散らばりの形の推定に現れる目的関数とも、同じ形をしている。

Φ は、行列の積の量としても読める。L に、独立で一様な回転 $O_1,O_2,\dots$ をはさんで、積 $LO_n\cdots LO_1$ を作る。どのベクトルの向きも、毎回一様にかき混ぜられるので、長さの対数の増え方の平均は、1 回あたり ⟨log|Lξ|⟩ である。これが、最大のリアプノフ指数である（一般論は [8]）。逆行列の転置を取ると、最小のリアプノフ指数は −⟨log|$L^{-1}$ξ|⟩ となる。だから、Φ は、最大と最小のリアプノフ指数の差である。

**反磁場係数.** 逆数の側の取り分 $\bar\pi_i$ は、磁石の理論で古くから知られた量である。(6) の $l_j$ を $l_j^{-1}$ に替えて整理すると

$$
\bar\pi_i=\frac{l_1\cdots l_d}2\int_0^\infty\frac{du}{(l_i^2+u)\sqrt{(l_1^2+u)\cdots(l_d^2+u)}}
$$

となる。三次元では、これは、一様に磁化した楕円体の、第 i 軸の反磁場係数である [9]。一般の次元での楕円体の Newton ポテンシャルと、この係数については、Di Fratta [4] を見よ。$\pi_i$ は、半軸を逆数にした楕円体の反磁場係数である。だから、帰り道 (5) では、楕円体は、自分の反磁場係数と、逆数の楕円体の反磁場係数の差に従って、形を変える。反磁場係数を速度とする形の流れは、調べた範囲では見つからなかった。

**球や楕円体へ向かう流れ.** 凸曲面を動かす幾何の流れは、よく調べられている。平均曲率流では、凸曲面は一点に縮み、その形は球に近づく [10]。アフィン正規流では、凸曲面は一点に縮み、大きさをそろえて見ると、楕円体に近づく [11]。この流れでは、楕円体は形を変えずに縮むだけなので、球へは帰らない。本論文の帰り道は、楕円体の族の中だけで決めた、有限個の変数の流れで、曲面の各点の曲率で決まる流れではない。

**臨界点の数の変わり方.** 形を動かしながら、臨界点の数を調べた研究に、Domokos [5] がある。曲率で決まる流れに沿って、曲線の上で測った、決まった一点からの距離の臨界点の数が、一般的な分岐だけが起こるという仮定のもとで、単調に変わることを示した。曲面については、確率の仮定を置いた、弱い結果である。本論文とは、量も流れも違う。[5] は、境界の上の、距離の臨界点を数える。本論文は、内部の点の量の停留点を数える。また、本論文では、停留点の総数は単調でなく、増えたり減ったりする（図 2）。一方向なのは、軸ごとの対の一生である。一次元の放物型方程式の解の零点が増えないという定理 [12] も、「消えたら戻らない」という型の結果である。ただし、本論文の証明は、それを使っていない。

**数え上げ.** 生まれることと消えることの順番を、括弧の並べ方と同じカタラン数で数えることは、位相的データ解析でも行われている [13]。カタラン数については、Stanley [14] がまとめている。本論文で加わるのは、楕円体の帰り道では、先に生まれた対が先に抜けることと、許される並び方が、同時の場合も含めて、すべて実際に起こることである。


## 参考文献

[1] K. Furuta, *Two More Points Each Time, Still One Island: Stationary Points of Ellipsoids in Every Dimension, and the Shapes with the Most of Them*, Version 1.0, Zenodo, 2026.［DOI は公開後に入れる］

[2] K. Furuta, *The Ruler That Untangles: Measure the Angle by a Logarithm, and the Stationary Points of an Ellipsoid Can Be Counted by Hand*, Version 1.0, Zenodo, 2026. doi:10.5281/zenodo.25734612

[3] K. Furuta, *One, Three, Five, and Nothing Outside: Stationary Points of an Angle Energy on Triaxial Ellipsoids*, Version 1.0, Zenodo, 2026. doi:10.5281/zenodo.25695235

[4] G. Di Fratta, The Newtonian potential and the demagnetizing factors of the general ellipsoid, *Proc. R. Soc. A* 472 (2016), 20160197. doi:10.1098/rspa.2016.0197

[5] G. Domokos, Monotonicity of spatial critical points evolving under curvature-driven flows, *J. Nonlinear Sci.* 25 (2015), 247–275. doi:10.1007/s00332-014-9228-3

[6] D. E. Tyler, Statistical analysis for the angular central Gaussian distribution on the sphere, *Biometrika* 74 (1987), 579–589. doi:10.1093/biomet/74.3.579

[7] D. E. Tyler, A distribution-free M-estimator of multivariate scatter, *Ann. Statist.* 15 (1987), 234–251. doi:10.1214/aos/1176350263

[8] H. Furstenberg, Noncommuting random products, *Trans. Amer. Math. Soc.* 108 (1963), 377–428. doi:10.1090/S0002-9947-1963-0163345-0

[9] J. A. Osborn, Demagnetizing factors of the general ellipsoid, *Phys. Rev.* 67 (1945), 351–357. doi:10.1103/PhysRev.67.351

[10] G. Huisken, Flow by mean curvature of convex surfaces into spheres, *J. Differential Geom.* 20 (1984), 237–266. doi:10.4310/jdg/1214438998

[11] B. Andrews, Contraction of convex hypersurfaces by their affine normal, *J. Differential Geom.* 43 (1996), 207–230. doi:10.4310/jdg/1214458106

[12] S. Angenent, The zero set of a solution of a parabolic equation, *J. Reine Angew. Math.* 390 (1988), 79–96. doi:10.1515/crll.1988.390.79

[13] M. K. Chung, H. Ombao, Lattice paths for persistent diagrams, in: *Lecture Notes in Computer Science* 12929, Springer, 2021, 77–86. doi:10.1007/978-3-030-87444-5_8

[14] R. P. Stanley, *Catalan Numbers*, Cambridge University Press, 2015. doi:10.1017/CBO9781139871495
