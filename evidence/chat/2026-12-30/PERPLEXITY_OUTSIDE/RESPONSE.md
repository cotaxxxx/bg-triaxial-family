以下、確認できた文献だけを挙げます。本文まで読んだものと、要旨・検索結果だけのものを区別します。該当が見つからない問いについては、使った検索語も残します。

## 問1：外点での符号つき錐体積・錐体積測度

**Jin Li, Dan Ma, “SL(n) Contravariant Tensor Valuations of Orders up to n”, arXiv:2505.12277 (2025).**
- リンク：[https://arxiv.org/abs/2505.12277](https://arxiv.org/abs/2505.12277)
- 問いとの関係：問1。
- 実際の記述：通常は原点を含む凸体に対して定義される錐体積測度を、すべてのコンパクト凸集合に拡張している。支持関数 \(h_K(u)\) が負になり得る場合も含め、
  \[
  V_K(\omega)=\frac1n\int_\omega h_K(u)\,dS_K(u)
  \]
  を符号つき測度として定義している（第2節）。
- 読んだ範囲：arXiv HTML の第2節と要旨。
- 近さ：**同じ**。基点を原点の外に取ったときの符号つき錐体積測度そのものと解釈できる。ただし、一般の外点 \(p\) を明示的に動かす定式化ではない。

関連して、原点が凸体の外にある場合も錐体積測度を符号つき測度として許す文献に、Zhongwen Tang, Jin Li, Gangsong Leng, “SL(n) contravariant function-valued valuations on polytopes”, Adv. Appl. Math. 157 (2024), 102693 がある。検索結果では「原点が \(P\) の外でもよい」と明記されているが、本文の該当箇所までは読んでいない。

## 問2：角 \(\theta\) の関数を錐体積で平均する量、とくに \(-\log\cos\theta\)

**Jérôme Bertrand, “On the Gauss image problem”, arXiv:2308.15810 (2023).**
- リンク：[https://arxiv.org/abs/2308.15810](https://arxiv.org/abs/2308.15810)
- 問いとの関係：問2。
- 実際の記述：最適輸送のコスト関数として
  \[
  c(n,x)=-\log\langle n,x\rangle=-\log\cos d(n,x)
  \]
  を用いている（式(9)）。ここで \(n\) は外向き法線、\(x\) は境界点の方向であり、原点が凸体の内部にある場合の「位置方向と法線の角」の \(-\log\cos\) である。原点が内部にあるため角は \(\pi/2\) から一様に離れる、という注意もある（Remark 1.4、Remark 5.10）。
- 読んだ範囲：PDF の該当箇所（式(9)、Remark 1.4、Remark 5.10）。
- 近さ：**一部が同じ**。関数 \(-\log\cos\theta\) は同じだが、これは最適輸送のコストであり、錐体積測度による平均量 \(F(p)\) ではない。また基点は原点（内部）に限られる。

外点 \(p\) の場合の \(-\log|\cos\theta|\) を、符号つき錐体積で平均した量そのものは見つかりませんでした。

検索語：`angle between position vector and normal logarithmic average convex body`、`"log cos" angle normal position convex body`、`average log angle between position vector and normal convex surface`。

## 問3：内部で決めた量を外へ広げる方法の一意性

この形の「一意性定理」は見つかりませんでした。とくに、条件「重みの合計がいつも \(V\)」と「積の対数は対数の和」から、符号つき重みと \(-\log|\cos\theta|\) が一意に決まる、という主張に相当する文献は確認できませんでした。

近い方向の文献として、O'Hara の前記論文は、内部で定義された対数ポテンシャルを表面積分で表示し、外部点や特異点も扱うが、「拡張の一意性」を公理的に特徴づけるものではない。

検索語：`Hadamard regularization uniqueness extension potential outside domain`、`extension of interior integral to exterior unique logarithmic kernel`、`signed cone measure surface integral divergence theorem origin outside`。

## 問4：一様楕円体の対数ポテンシャルの外部での式と停留点

**Volodymyr A. Romanov, Eusebius J. Doedel, “Periodic orbits associated with the libration points of the homogeneous rotating gravitating triaxial ellipsoid”, Int. J. Bifurcation and Chaos 22(10) (2012), 1230035. DOI: 10.1142/S0218127412300352.**
- リンク：[https://doi.org/10.1142/S0218127412300352](https://doi.org/10.1142/S0218127412300352)
- 問いとの関係：問4、問5。
- 実際の記述：一様な三軸楕円体が短軸まわりに回転するときの5つの秤動点（平衡点）と、そこから出る周期軌道族を数値的に調べている。外部に4つの平衡点があり、内部に1つがある配置が基本的である。
- 読んだ範囲：要旨と、それを引用する複数の論文の記述（検索結果）。
- 近さ：**一部が同じ**。一様楕円体の外部ポテンシャルとその停留点を扱うが、回転座標系の有効ポテンシャル（重力＋遠心力）であり、純粋な対数ポテンシャル \(\int\log|x-p|\) の停留点ではない。三次元以上の一般次元は扱っていない。

外部ポテンシャルの楕円積分表示そのものは、古典的な MacMillan の式や、回転楕円体・三軸楕円体の重力ポテンシャルを扱う測地学・惑星科学の文献に存在する。ただし、今回の検索では「対数ポテンシャルの停留点を三次元以上で分類した」文献は見つかりませんでした。

検索語：`logarithmic potential ellipsoid exterior critical points`、`critical points logarithmic potential uniform ellipsoid`、`stationary points potential ellipsoid exterior`、`exterior potential triaxial ellipsoid equilibrium points`。

## 問5：形を変えると停留点・平衡点が表面を越える、または無限遠へ去る例

**Jiang et al., arXiv:1507.07746, “Collision and annihilation of relative equilibrium points around asteroids with a changing parameter”.**
- リンク：[https://arxiv.org/abs/1507.07746](https://arxiv.org/abs/1507.07746)
- 問いとの関係：問5。
- 実際の記述：パラメータを変えると相対平衡点が衝突して消滅することを、小惑星の重力場で調べている。Romanov–Doedel の三軸楕円体モデルも参照している。
- 読んだ範囲：検索結果の要旨相当部分のみ。
- 近さ：**似ているが別の量**。平衡点の生成・消滅・衝突は扱うが、「表面を越える」ことや「無限遠へ去る」ことの具体的な分岐条件は、読んだ範囲では確認できない。

**「Analysis of asteroid (216) Kleopatra using dynamical and structural constraints”, Astrophysical Journal 780 (2013) 160. DOI: 10.1088/0004-637X/780/2/160.**
- リンク：[https://doi.org/10.1088/0004-637X/780/2/160](https://doi.org/10.1088/0004-637X/780/2/160)
- 問いとの関係：問5。
- 実際の記述：小惑星の自転周期を変えると平衡点が表面に近づき、左脚の鞍点が 2.85 時間で表面に到達する。これが表面物質の放出条件（first shedding condition）と関係する。
- 読んだ範囲：検索結果の該当部分のみ。著者名は検索結果では確認できず、本文も未読。
- 近さ：**似ているが別の量**。平衡点が表面に到達する例ではあるが、我々の \(F(p)\) の停留点が表面を越える現象そのものではない。

**Valvano, “The equilibrium points of spinning-top shape asteroids”, EPSC 2020.**
- 問いとの関係：問5。
- 実際の記述：自転が速くなると平衡点が物体に近づき、表面に触れる、あるいは内部に入り得る。密度を下げると平衡点が表面に近づき、小さい密度では内部に入る。
- 読んだ範囲：要旨のみ。
- 近さ：**似ているが別の量**。平衡点の表面到達・内部侵入の例だが、無限遠への escape ではない。

無限遠へ去る例としては、力学系一般では「サドル・ノード分岐で平衡点が無限遠で生成・消滅する」例が多数あるが、楕円体の対数ポテンシャルに限定した文献は今回見つかりませんでした。

検索語：`equilibrium points escape to infinity bifurcation shape parameter`、`equilibrium point crosses surface of body`、`critical points cross boundary evolving surface`、`bifurcation equilibrium points born center ellipsoid shape`。

## 問6：条件 \(b^2+c^2=(8/3)a^2\)、係数 \(8/3\)、\(11/30\)

この条件、または \(8/3\)・\(11/30\) が楕円体の遠方展開に現れる文献は見つかりませんでした。

検索結果に現れた \(8/3\) は、Lorenz 系のパラメータ \(b=8/3\)、Symplectic 埋め込みの \(E(1,8/3)\)、Bézier 制御点の数値など、楕円体ポテンシャルとは無関係なものでした。\(11/30\) も制御点の数値として一度現れただけで、楕円体の遠方展開とは関係ありません。

検索語：`"8/3" ellipsoid potential expansion`、`"11/30" ellipsoid`、`ellipsoid equilibrium points axis bifurcation infinity b^2+c^2`、`homogeneous ellipsoid potential expansion quadrupole`。

## 問7：負の \(k\) を含む符号つきエントロピー \(k\log|k|\)

\(k\log|k|\) を負の \(k\) も含めて使い、球面平均をとる「符号つきエントロピー」の文献は見つかりませんでした。

近い概念として、Paouris–Werner の **centro-affine entropy** は、錐体積測度 \(V_K\) に関する
\[
E_{PW}(K)=-\frac{1}{\operatorname{vol}(K^\circ)}\int_{\partial K^\circ}\log\kappa_0(K^\circ,x)\,V_{K^\circ}(dx)
\]
のような形で定義され、錐体積測度で重みづけた対数の平均を扱う。ただしこれは \(k\log|k|\) ではなく、centro-affine 曲率の対数の平均である。

また、情報理論の differential entropy は負になり得るが、\(k\log|k|\) を符号つきの重みとして球面平均する量ではない。

検索語：`signed entropy k log k negative values`、`"signed entropy" "log" convex body`、`centro-affine entropy cone volume measure`、`sphere average x log x signed`。

## 結果1〜3にいちばん近い文献

- **結果1（外点への符号つき重みの一意な拡張）**：Jin Li & Dan Ma, arXiv:2505.12277。符号つき錐体積測度を原点が外にある場合まで拡張している点が最も近い。ただし「一意性を公理化して導く」文献ではない。
- **結果2（停留点の対が中心で生まれ、軸上を動き、表面を越えて無限遠へ去る）**：Romanov & Doedel (2012)。一様三軸楕円体の外部平衡点とその分岐を扱う点が最も近い。ただし回転系の有効ポテンシャルであり、無限遠への escape の条件は確認できない。
- **結果3（\(b^2+c^2=(8/3)a^2\) で軸上の対が無限遠へ去る）**：この条件に相当する文献は見つからなかった。最も近いのは Romanov & Doedel (2012) の外部平衡点の解析だが、係数 \(8/3\) や \(11/30\) は確認できない。

以上、本文まで読んだのは Bertrand の式(9)周辺と Li–Ma の第2節のみで、他は要旨または検索結果に基づく判断です。