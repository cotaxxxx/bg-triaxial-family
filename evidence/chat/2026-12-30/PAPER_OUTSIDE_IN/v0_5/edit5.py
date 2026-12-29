import re
J=open('v0_4.md').read(); N=open('en/src_v0_4.md').read()
def j(a,b,n=1):
    global J; assert J.count(a)==n,(J.count(a),a); J=J.replace(a,b)
def e(a,b,n=1):
    global N; assert N.count(a)==n,(N.count(a),a); N=N.replace(a,b)
j('日本語草稿 v0.4','日本語草稿 v0.5')
# opening and abstract
j('対は多くても一組で、形を連続に変えると、その位置も途切れずに動く。','対は多くても一組である。対がある間は、形を連続に変えると、その位置も途切れずに動く。')
e('An axis carries at most one pair, and when the shape changes continuously, the position of the pair moves without a break.','An axis carries at most one pair. As long as the pair exists, its position moves without a break when the shape changes continuously.')
j('対が表面を通る瞬間、その動く速さは 0 になる（位置は、軸の長さで割って測る）。','形をなめらかに変えるとき、対が表面を通る瞬間、その動く速さは 0 になる（位置は、その時の半軸の長さで割って測る）。')
e('At the moment when the pair passes through the surface, its speed is 0 (its position being measured as a fraction of the length of the axis).','When the shape changes smoothly, the speed of the pair is 0 at the moment when it passes through the surface (its position being measured as a fraction of the current length of the semi-axis).')
j('二つの力を、基点が境界内にあっても、表面にあっても、境界外にあっても変わらない、一つの形の積分に書く。そこから、三次元の楕円体について次を得る。','三次元の楕円体の軸の上では、二つの力を、基点が境界内にあっても、表面にあっても、境界外にあっても変わらない、一つの形の積分に書ける。三次元の楕円体について、次を証明する。')
e('We write both forces as integrals of one form that is the same whether the base point is inside, on the surface or outside. From this we obtain the following for ellipsoids in three dimensions.','On the axes of an ellipsoid in three dimensions, both forces can be written as integrals of one form that is the same whether the base point is inside, on the surface or outside. For ellipsoids in three dimensions we prove the following.')
j('とき、そのときに限る。形を連続に変えると、対の位置は表面を越えるときも途切れない。','とき、そのときに限る。対がある間、形を連続に変えると、その位置は表面を越えるときも途切れない。')
e('When the shape changes continuously, the position of the pair has no break, even as it crosses the surface.','As long as the pair exists, its position has no break when the shape changes continuously, even as it crosses the surface.')
j('対が表面を通る瞬間、軸の長さで割って測った位置の、形の変化に対する速さは 0 になる（定理 4）。','形をなめらかに変えるとき、対が表面を通る瞬間、その時の半軸の長さで割って測った位置の、形の変化に対する速さは 0 になる（定理 4）。')
e('At the moment when the pair passes through the surface, the rate of change of its position, measured as a fraction of the length of the axis, with respect to the shape is 0 (Theorem 4).','When the shape changes smoothly, the rate of change of the position of the pair, measured as a fraction of the current length of the semi-axis, is 0 at the moment when the pair passes through the surface (Theorem 4).')
e('greater than 8/3 times the square of that semi-axis and','greater than 8/3 times the square of the semi-axis on that axis and')
j('無限の遠くから入ってくるが、その証明は本論文には書かない。','無限の遠くから入ってくるが、その証明は本論文には書かない（九次元以上の証明には、独立な確認がまだない）。')
e('with another threshold, but the proof is not given in this paper.','with another threshold, but the proof is not given in this paper (for nine and more dimensions the proof has not yet been checked independently).')
j('1.155 で無限の遠くに現れ、1.678 で表面を通り、2.947 で中心に着いて消える。','およそ 1.155 で無限の遠くに現れ、1.678 で表面を通り、2.947 で中心に着いて消える。')
e('the points appear at infinity at 1.155, pass','the points appear at infinity at about 1.155, pass')
e('there may be, besides the centre, one pair on an axis, on either side of the centre [1], [2].','there may be, besides the centre, pairs of stationary points on the axes: at most one pair on each axis, its two points lying on either side of the centre [1], [2].')
# theorem 1
j('$\\int_1^T(T-v)^{m-1}G(v)\\,dv=0$ となる。T で','$\\int_1^T(T-v)^{m-1}G(v)\\,dv=0$ となる（G は有界なので積分の順序を替えてよく、内側の積分は $(T-v)^{m-1}$ の正の定数倍、つまりベータ関数の値の倍になる）。T で')
e('this gives $\\int_1^T(T-v)^{m-1}G(v)\\,dv=0$. Diff','this gives $\\int_1^T(T-v)^{m-1}G(v)\\,dv=0$ (G is bounded, so the order of integration may be exchanged, and the inner integral is $(T-v)^{m-1}$ times a positive constant, a value of the beta function). Diff')
e('If only the surface with positive k is counted','If only the part of the surface where k is positive is counted')
# section 3
j('F には引き算で入るので、基点を中心から外へ押し出す。','F には引き算で入るので、q の座標で見ると、基点を中心から外へまっすぐ押し出す。')
e('It enters F with a minus sign, and therefore pushes the base point outwards from the centre.','It enters F with a minus sign, and therefore, in the coordinate q, pushes the base point straight outwards from the centre.')
j('横軸は、表面を 1 とした位置である。','横軸は、表面を 1 とした位置で、力も同じ座標で測る。中心では、どちらも 0 である。')
e('The horizontal axis is the position, with the surface at 1.','The horizontal axis is the position, with the surface at 1, and the forces are measured in the same coordinate. At the centre both are 0.')
j('少しだけ潰した形では、どこでも引き寄せる力が勝つ。','少しだけ潰した形では、中心のほかのどこでも、引き寄せる力が勝つ。')
e('the pull wins everywhere.','the pull wins everywhere except at the centre.')
j('だから、対は分かれ目である。そこから少し中心に寄れば中心へ、少し離れれば遠くへ動かされる。','だから、対は分かれ目である。二つを合わせた力は、対より内側では中心を向き、外側では遠くを向く。')
e('The pair is therefore a watershed: from slightly nearer the centre one is moved to the centre, and from slightly farther away one is moved off into the distance.','The pair is therefore a watershed: the combined force points towards the centre on the near side of the pair and away from the centre on the far side.')
# section 4
j('停留点の個数は、境界外もふくめて、1、3、5 のどれかである。\n','停留点の個数は、境界の上と境界外もふくめて、1、3、5 のどれかである。\n')
e('The number of stationary points, the outside included, is 1, 3 or 5.','The number of stationary points, with the boundary and the outside included, is 1, 3 or 5.')
j('t の密度は $(1-t^2)^{(d-3)/2}$ に比例し、(5) の対数の特異点は、この密度をかけても r について一様に可積分なので、E′ は r = 1 でも連続で、r → 0 で 0 に近づく。','t の密度は $(1-t^2)^{(d-3)/2}$ に比例するので、$L^{3/2}[-1,1]$ に入る。log |1 − rt| = log r + log |t − 1/r| は、r > 0 とともに $L^3[-1,1]$ の中で連続に変わる。だから (5) が成り立ち、E′ は r = 1 でも連続で、r → 0 で 0 に近づく。')
e('the density of t is proportional to $(1-t^2)^{(d-3)/2}$, and the logarithmic singularity in (5), multiplied by this density, is integrable uniformly in r, so E′ is continuous also at r = 1, and it tends to 0 as r → 0.','the density of t is proportional to $(1-t^2)^{(d-3)/2}$ and so belongs to $L^{3/2}[-1,1]$, while log |1 − rt| = log r + log |t − 1/r| varies continuously in $L^3[-1,1]$ with r > 0. Hence (5) holds, E′ is continuous also at r = 1, and it tends to 0 as r → 0.')
j('左辺で i によるのは $\\frac{l_i^2}{1+l_i^2y}$ だけで、これは $l_i$ について狭義に増える。残りの部分は 0 以上で、y = 0 の近くで正なので、積分も狭義に増える。','左辺で i によるのは $\\frac{l_i^2}{1+l_i^2y}$ だけである。形と q を止めて二本の軸を比べると、$l_i$ の長いほうが、これは大きい。残りの部分は 0 以上で、y = 0 の近くで正なので、積分も大きい。')
e('On the left, only the factor $\\frac{l_i^2}{1+l_i^2y}$ depends on i, and it is strictly increasing in $l_i$. The remaining factors are non-negative, and positive near y = 0, so the integral is strictly increasing as well.','On the left, only the factor $\\frac{l_i^2}{1+l_i^2y}$ depends on i. For a fixed shape and fixed q, compare two axes: this factor is larger for the longer one. The remaining factors are non-negative, and positive near y = 0, so the integral is larger as well.')
a=J.index('それぞれの軸で、ほかの二本の二乗の和が 8/3 倍を'); b=J.index('長さの等しい軸があるときは'); J=J[:a]+'''それぞれの軸で、ほかの二本の二乗の和が 8/3 倍を超えるかどうかを見ればよい。球に近いこれらの形では、対はどれも境界外にいる。理由は、次の節の記号で書くと、こうである。1、a、b のいちばん大きいものを M とすると、(7) の h は 1/(1 + Mx) 以上なので、κ ≥ 1/M − 1/3 であり、M < 3 なら中心は谷である。三つの形では M ≤ 9/4 で、(7) で u = x/(1 + x) と置くと

$$
D'(1)\\ge\\frac32\\int_0^1\\frac{1-u}{1+\\frac54u}\\,du\\ge\\frac9{17}>\\frac12=E'(1)
$$

となる（二つ目の不等号は、イェンセンの不等式による）。表面でまだ引き寄せる力が勝っているので、対があれば、それは境界外にいる。

'''+J[b:]
a=N.index('It suffices to see, for each axis'); b=N.index('When some axes have equal lengths, any'); N=N[:a]+'''It suffices to see, for each axis, whether the sum of the squares of the other two exceeds 8/3 times its square. For these shapes, which are close to a ball, every pair is outside. The reason, in the notation of the next section, is as follows. Let M be the largest of 1, a and b. In (7), h is at least 1/(1 + Mx), so κ ≥ 1/M − 1/3, and the centre is a valley if M < 3. For the three shapes M ≤ 9/4, and with u = x/(1 + x) in (7)

@@10

(the second inequality is Jensen's). At the surface the pull still wins, so every pair that exists is outside.

'''+re.sub(r'@@(\d+)',lambda m:'@@%d'%(int(m[1])+1),N[b:])
# section 5
j('f はそこで、軸に沿って狭義の極大になる。','f はそこで、軸に沿って狭義の局所的な極大になる。')
e('has a strict maximum along the axis','has a strict local maximum along the axis')
j('だから、P の零点は多くても一つで、零点があれば、P はそこで正から負へ変わる。零点が S > −1 にあるのは P(−1) > 0、つまり κ > 0 のとき、そのときに限る。','だから、S > −1 での P の零点は多くても一つで、零点があれば、P はそこで正から負へ変わる。零点があるのは P(−1) > 0、つまり κ > 0 のとき、そのときに限る。P(−1) ≤ 0 なら、すべての S > −1 で P(S) < 0 である。')
e('Hence P has at most one zero, and if it has one, P changes there from positive to negative. The zero lies in S > −1 if and only if P(−1) > 0, that is, κ > 0.','Hence P has at most one zero in S > −1, and if it has one, P changes there from positive to negative. The zero exists if and only if P(−1) > 0, that is, κ > 0. If P(−1) ≤ 0, then P(S) < 0 for all S > −1.')
j('すべての s > 0 について f′(s) > 0 なので、同じように s\\* は無限に大きくなる。','すべての s > 0 について f′(s) > 0 である。だから、どんな $s_1$ > 0 を止めても、近い形では f′($s_1$) > 0 となり、s\\* > $s_1$ である。')
e('the limit shape satisfies f′(s) > 0 for all s > 0, and in the same way s\\* grows without bound.','the limit shape satisfies f′(s) > 0 for all s > 0. So for any fixed $s_1$ > 0 we have f′($s_1$) > 0 for nearby shapes, that is, s\\* > $s_1$.')
for f in (j,e):
    for x in ('$2/\\sqrt3=1.1547$','$\\sqrt{5/3}=1.2910$','$1+\\sqrt2=2.4142$'): f(x,x.replace('=','\\approx '))
e('the moments of arrival, passage and disappearance can be given explicitly.','the moments of arrival, passage and disappearance can be seen clearly.')
# section 6
j('速さは、位置の変化を、長い半径 ÷ 短い半径の対数の変化で割ったものである。','速さは、位置の変化を、長い半径 ÷ 短い半径の対数の変化で割ったものの大きさである。')
e('The speed is the change of position divided by the change of the logarithm of long radius ÷ short radius.','The speed is the size of the change of position divided by the change of the logarithm of long radius ÷ short radius.')
j('球を潰していくときは、$\\partial f\'/\\partial R$ がいつも負なので、対が止まるのは、表面を通る一度だけである。','球を潰していくとき、長い半径 ÷ 短い半径 R を変数にすると、$\\partial f\'/\\partial R$ がいつも負なので、対が止まるのは、表面を通る一度だけである。')
e("When a ball is flattened, $\\partial f'/\\partial R$ is always negative, so the pair stops only once, when it passes through the surface.","When a ball is flattened and R, long radius ÷ short radius, is the variable, $\\partial f'/\\partial R$ is always negative, so the pair stops only once, when it passes through the surface.")
j('根号の部分の微分は $\\frac{x_0-x}{2K(x)K(x_0)^3}$ で、これに g をかけたものは、どこでも負か 0 である。','根号の部分 $K(x)/K(x_0)$ の S についての微分は、K(x) > 0 の所では $\\frac{x_0-x}{2K(x)K(x_0)^3}$、その先の K(x) = 0 の所では 0 である。これに g をかけたものは、負か 0 で、$0<x<x_0$ では負である。')
e('The derivative of the root is $\\frac{x_0-x}{2K(x)K(x_0)^3}$, and its product with g is negative or 0 everywhere.','The derivative of the square-root factor $K(x)/K(x_0)$ with respect to S is $\\frac{x_0-x}{2K(x)K(x_0)^3}$ where K(x) > 0, and 0 beyond, where K(x) = 0. Its product with g is negative or 0, and negative for $0<x<x_0$.')
j('ここで言う位置は、軸の長さで割ったものである。','ここで言う位置は、その時の半軸の長さで割ったものである。')
e('The position here is measured as a fraction of the length of the axis.','The position here is measured as a fraction of the current length of the semi-axis.')
e('the curvature of the top becomes infinitely sharp','the curvature at the top becomes infinite')
j('a、b は正の数より大きいので','a、b は、ある正の数より大きいので')
# section 7
j('a + b は 2 に近づくので、ただ一度 8/3 を通る。それまで、','a + b ≤ 8/3 なら κ > 0 なので、生まれるとき（κ = 0）の a + b は 8/3 より大きい。a + b は狭義に減って 2 に近づくので、そのあと、有限の時刻に、ただ一度 8/3 を通る。それまで、')
e('Since a + b tends to 2, it passes through 8/3 exactly once.','If a + b ≤ 8/3, then κ > 0; so at the birth of the pair, where κ = 0, a + b is greater than 8/3. Since a + b strictly decreases and tends to 2, it then passes through 8/3 exactly once, at a finite time.')
e('What follows is (a).','After that, (a) applies.')
j('長い軸との比は減り、短い軸との比は増えるので、','この軸に対する長い軸の比は減り、短い軸の比は増えるので、')
e('because the ratio to the longer axis decreases while the ratio to the shorter axis increases.','because the ratio of the longest axis to this one decreases while the ratio of the shortest axis to this one increases.')
# section 8
j('d = 2 とし、ほかの一本の比の二乗を a とする。s ≥ 1 では E′(s) = 1/s である（log |cos φ − cos α| のフーリエ展開による）。','d = 2 とし、二本の軸のどちらか一本の上で考える。ほかの一本の、この軸に対する長さの比の二乗を a とする。s ≥ 1 では E′(s) = 1/s である（cos α = 1/s と置くと、log |cos φ − cos α| の cos φ の係数は −2 cos α なので、(5) から出る）。')
e('Let d = 2 and let a be the square of the ratio of the other axis to this one. For s ≥ 1 we have E′(s) = 1/s (by the Fourier expansion of log |cos φ − cos α|).','Let d = 2 and consider either of the two axes. Let a be the square of the ratio of the length of the other axis to that of this one. For s ≥ 1 we have E′(s) = 1/s (put cos α = 1/s; the coefficient of cos φ in the Fourier expansion of log |cos φ − cos α| is −2 cos α, and (5) gives the result).')
j('F は一定である。二つの力が、どこでも、ちょうど打ち消し合う。','F は一定である。そこでは、二つの力が、どこでも、ちょうど打ち消し合う。')
a=J.index('**四次元以上。** 8/3'); b=J.index('## 9 これまで'); J=J[:a]+'''**四次元以上。** 8/3 を (d² − 1)/3 に、a + b をほかの半軸の二乗の比の和に替えると、定理 3 の (a) と (b) が成り立つ。球では、この和は d − 1 で、(d² − 1)/3 より小さい。だから、球に近い形に対はない。一本の軸だけを縮めて潰していくと、表のとおり、無限の遠くから入ってくる。d ≥ 4 では、対が表面にあるとき、f″(1) は有限で負である（対が表面にない形では、正になることもある）。だから、そのとき f′(1) の変わり方が 0 でない限り、対は表面で止まらない。

'''+J[b:]
a=N.index('**Four and more dimensions.** Theorem 3'); b=N.index('## 9 Relation'); N=N[:a]+'''**Four and more dimensions.** Parts (a) and (b) of Theorem 3 hold with 8/3 replaced by (d² − 1)/3 and a + b replaced by the sum of the squared ratios of the other semi-axes. For a ball this sum is d − 1, which is smaller than (d² − 1)/3. So shapes close to a ball have no pair. When a ball is flattened by shortening one axis only, a pair comes in from infinity, as in the table. For d ≥ 4, when the pair is on the surface, f″(1) is finite and negative (for shapes whose pair is not on the surface it can be positive). So the pair does not stop at the surface unless the rate of change of f′(1) is 0 at that moment.

'''+N[b:]
# section 9
j('その式を微分し、べきを 0 に近づけると、(6) が出る（設計の担当による照合）。','べきを p とすると、その式を微分して −p で割り、p を 0 に近づければ、(6) が出る（境界の上は、連続性による。設計の担当と確認の担当による照合）。')
e('for powers of the distance as single integrals, both inside and outside. Differentiating his formula and letting the power tend to 0 gives (6) (a comparison made by the design role).','for inverse powers of the distance as single integrals, both inside and outside. If the power is p, differentiating his formula, dividing by −p and letting p tend to 0 gives (6) (on the boundary, by continuity; a comparison made by the design role and the checking role).')
# disclosure
j('GPT-6.3 Astra）：定理 1〜4、命題 1 の独立な証明。命題 1 の証明の、ラプラス変換の方法。四次元以上の証明。Hobson [12] との照合。','GPT-6.3 Astra）：定理 1、定理 2 (a)、定理 3、定理 4、命題 1 の独立な証明（定理 1 の角の関数には、同じ結論になる別の条件を使った）。定理 2 (b) の確認。命題 1 の証明の、ラプラス変換の方法。四次元以上の、個数と、対のある条件の証明と、第 8 節の表の、道と速さの証明。Hobson [12] との照合。')
e('independent proofs of Theorems 1–4 and Proposition 1; the method of the Laplace transform in the proof of Proposition 1; the proof for four and more dimensions; the comparison with Hobson [12].','independent proofs of Theorems 1, 2 (a), 3 and 4 and Proposition 1 (for the function of the angle in Theorem 1, from another condition with the same conclusion); a check of Theorem 2 (b); the method of the Laplace transform in the proof of Proposition 1; for four and more dimensions, the proof of the number of pairs and the condition for their existence, and of the path and speed in the table of Section 8; the comparison with Hobson [12].')
j('二人の担当の査読を受けて直した。','二人の担当の査読を受けて直した。第 0.4 版でも、二人の確認で不足が見つかった。四次元以上で f″(1) が負になるという文に、「対が表面にあるとき」という条件が落ちており、設計の担当が反例を挙げた。Hobson の式から (6) を出す手順の書き方も誤っていた。どちらも直した。')
e('and it was corrected after reviews by the two roles.','and it was corrected after reviews by the two roles. Their checks found shortcomings in version 0.4 as well. The statement that f″(1) is negative in four and more dimensions lacked the condition "when the pair is on the surface", and the design role gave a counterexample. The way in which (6) is obtained from Hobson\'s formula was also described wrongly. Both were corrected.')
j('[5] を確認の担当も読んだ。','[5]、[7]、[8]、[13] を確認の担当も読んだ（[7]、[8]、[13] は arXiv の版）。')
e('and by the checking role for [5].','and by the checking role for [5], [7], [8] and [13] (for [7], [8] and [13], in the arXiv versions).')
r1='| 草稿 v0.2 の、確認の担当の査読（平面の証明） | `7dbb71e66063afe9ff8adc9797aabec9b00edc8f` |\n'; r2='| review of draft v0.2 by the checking role (proof for the plane) | `7dbb71e66063afe9ff8adc9797aabec9b00edc8f` |\n'
j(r1,r1+'| 日本語版と英語版 v0.4 の、設計の担当の確認（f″(1) の反例） | `9c8558b27941e51a556331c1d797631615ba4b17` |\n| 日本語版と英語版 v0.4 の、確認の担当の確認 | `b3ac6eef83af74c032f81b07953d0bea22923d6b` |\n')
e(r2,r2+'| check of v0.4 in Japanese and English by the design role (counterexample for f″(1)) | `9c8558b27941e51a556331c1d797631615ba4b17` |\n| check of v0.4 in Japanese and English by the checking role | `b3ac6eef83af74c032f81b07953d0bea22923d6b` |\n')
e('We make two agreements.','We adopt two conventions.'); e('and make both agreements','and adopt both conventions'); e('made the two agreements','chose the two conventions')
N=N.replace('Agreement','Convention').replace('agreement','convention')
open('Outside_in_draft_JA.md','w').write(J); open('en/src.md','w').write(N)
