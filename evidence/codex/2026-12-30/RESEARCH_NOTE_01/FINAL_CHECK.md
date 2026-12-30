# 研究ノート 01「重力と自転のつり合い」v0.5 最終確認

**公開判断**　日英とも、下の4件を直した後に計算による研究ノートとして公開してよい。主表の数値は維持できる。特に、1.737 は先端近くでの増分の目安だと明記したい。

対象は `1abd925b93d2fb8d0bdce9d72b231c2e7a5bef9b` の [日本語](https://github.com/cotaxxxx/bg-triaxial-family/blob/1abd925b93d2fb8d0bdce9d72b231c2e7a5bef9b/evidence/chat/2026-12-30/RESEARCH_NOTE_01_GRAVITY/v0_5/Note01_JA.md)・[英語](https://github.com/cotaxxxx/bg-triaxial-family/blob/1abd925b93d2fb8d0bdce9d72b231c2e7a5bef9b/evidence/chat/2026-12-30/RESEARCH_NOTE_01_GRAVITY/v0_5/en/Note01_EN.md)、両 PDF（日本語10頁、英語12頁）、図1〜5、v0_4 の対応表。行番号は YAML を含む Markdown で、特記しない限り両言語共通。前回の [独立計算](ANSWER.md)・[査読](REVIEW.md) と、同一コミットの `note01_extra.py`、`note01_extra.log`、`note01_figures.py` を参照した。他担当の枝は開いていない。

## 前回の必須指摘と今回の判定

|前回|判定|今回確認したこと|
|---|---|---|
|1　表面の段と速度|一部残る|式(2)に分母の条件を加え、110行で分子にも言及した。136行は再び傾きだけに結論を負わせている。題と冒頭の範囲も必1参照。|
|2　「飛ぶ」と個数|一部残る|一斉につり合う説明、図2の縦線、図4の内側を描かない理由は直った。空間のどの部分がつり合うかは必3参照。|
|3　符号と再現条件|直った|正の側、重力の符号、自転、密度、形、追加試験が明示された。前回確認できなかった外重の追加9条件も両形についてログにある。新しい円すいの速度の変数は必2で補う。|
|4　先行研究|直った|[3] の直径全体、[4][5] のクレオパトラ、[5] の内部での合流を確認。前回の [6] の巻年の指摘も反映済み。|

## 必ず直す

### 必1　題、冒頭12–16行、第5節94–110、136行、英語版末尾224–232行

**「調べたなめらかな物体では止まらなかった」は表面に近づく孤立した解の片側の速さについて支持できる。** 「なめらかなら」「とがっていれば」だけでは対象を広げすぎる。先端の例は $n=-1$ の一例。式(2)の分子が 0 になれば、有限かつ非零の分母でも速度は 0 になる。式(3)はここで扱う、軸が法線に沿う滑らかな端で外が真空の場合に符号も係数も合う。103行「二つは違う」は表面密度が正の場合。有限な段は両側の速度を決めない。

前回の計算で、主表の楕円体の外側の速さは約 0.101〜0.195。一様以外の内側は約 1.065〜1.607。第4節の非楕円体6形でも外側は約 0.1628〜0.1734、内側は約 0.897〜3.746。一様楕円体の内側には単独で追う位置がない。外が重い場合の「内と外」は、同じ形で共存する二つの解である。

**題・冒頭の置換案**　英語版末尾の日本語も合わせる。

> **重力と自転のつり合いは、なめらかな表面と円すいの先端でどう変わるか**
>
> 調べたなめらかな物体では、表面へ近づくつり合いの位置の速さは、どの枝でも 0 にならなかった。一方、円すい状の先端を持つ一例では、内外のどちらから近づいても速さは 0 に近づいた。

> **How Balance Points of Gravity and Spin Behave at Smooth Surfaces and at a Conical Tip**
>
> In the smooth examples we examined, the speed of each branch approaching the surface remained nonzero. In the example with a conical tip, the speed approached zero from both sides.

**第5節103、110、136行の置換案**

> 今回のなめらかな軸端では、表面の内側の密度が正なので、式(3)の二つの傾きは異なる。表面に向かって一つずつ追えた枝では、式(2)の分子も分母も、片側から有限で 0 でない値に近づいた。一様な楕円体では外側だけを指す。今回の比較では、分子が有限で 0 でない値に近づくため、分母の大きさが限りなく増す例で速さが 0 に近づいた。

> At the smooth axial endpoints studied here, the density just inside the surface is positive, so the two slopes in (3) differ. On each isolated branch approaching a smooth surface, both the numerator and denominator of (2) had finite, nonzero one-sided limits. For a uniform ellipsoid this applies only to the exterior branch. In our comparison, the numerator approached a finite, nonzero value, so the speed tended to zero in the examples where the magnitude of the denominator grew without bound.

### 必2　第5節94、125–136行、図5　1.737 の意味と速さの単位

**$n=-1$ で速さが 0 に近づくという解釈は妥当。「10分の1になるたびに1.737ずつ増えた」はログの数と合わない。** ここで傾きは固定した形での $\partial h/\partial s$。つり合いを保って形を変える曲線に沿う $h$ の全微分は 0 になる。隔たりも実距離ではなく $\delta=|1-s|$。同じ単位で比較するため、この族での $R$ を定める。

[付属ログ](https://github.com/cotaxxxx/bg-triaxial-family/blob/1abd925b93d2fb8d0bdce9d72b231c2e7a5bef9b/evidence/chat/2026-12-30/RESEARCH_NOTE_01_GRAVITY/note01_extra.log) の各列は隔たりが100分の1ずつになる。隣り合う $|h_s|$ の差を2で割った **10分の1当たりの平均増分** は次のとおり（単位 $\pi G\bar\rho$）。

|隔たりの区間|内側|外側|
|---|---:|---:|
|$10^{-2}$ から $10^{-4}$|1.70600|1.70608|
|$10^{-4}$ から $10^{-6}$|1.73628|1.73576|
|$10^{-6}$ から $10^{-8}$|1.736655|1.736650|

先端到達時は $R=L/q\simeq1.679951$。付属コードの円すい近似で $c=2/R$ とした $2c^2\log(10)/(1+c^2)^{3/2}\simeq1.736650$ に整合する。軸端の円板積分では $h(1,R)/(\pi G\bar\rho)=4-2R\,\operatorname{arsinh}(2/R)$。この形での $\partial_{\log R}h(1,R)/(\pi G\bar\rho)$ は約 $-0.82039$。ログ末端の速度と傾きの積も丸めの範囲で約 0.82。表の速度8値は変更不要。係数は先端の開きによる。

**置換案**

> 第4節の回転体では、全長を最大幅で割った値を $R$ とし、速さを $|ds/d\log R|$ とする。$n=-1$ では $R=L/q$ である。つり合う位置と先端との隔たり $\delta=|1-s|$ が小さくなるにつれ、$\delta$ が10分の1になるごとの $|\partial h/\partial s|$ の増分は、内外とも円すい近似の値、約 $1.737\,\pi G\bar\rho$ に近づいた。式(2)の分子の大きさは約 $0.82\,\pi G\bar\rho$ に近づき、速さは 0 に近づいた。

> For the bodies of revolution in Section 4, let $R$ be the total length divided by the greatest width and measure speed as $|ds/d\log R|$. For $n=-1$, $R=L/q$. As the dimensionless gap $\delta=|1-s|$ decreased, the increase in $|\partial h/\partial s|$ per tenfold reduction in $\delta$ approached the conical approximation of about $1.737\,\pi G\bar\rho$ on both sides. The magnitude of the numerator in (2) approached about $0.82\,\pi G\bar\rho$, and the speed approached zero.

ここで $L$ は半長、$q$ は中央断面の半径と75行で定義する。英語では “Here $L$ is half the length and $q$ is the radius of the central cross-section.”。対数は自然対数。体積一定では $R\propto L^{3/2}$ なので $|ds/d\log L|$ と取り違えると表の値の1.5倍になる。

### 必3　冒頭16行、第2節46–54行、英語版末尾232行　「全部」と「中心だけ」の範囲

**指定の軸上では正しい。** 英語の “the whole interior” は三次元の内部全体を指すように読める。$h$ の内部値は軸ごとに違い得る。潰した球で “every diameter” と言えるのは赤道面内だけ。伸ばした球で「中心しか残らない」を空間全体に広げられない。例えば自転軸と直交するもう一つの短軸には、長軸の臨界形でも外根が残る。一様体ではこの短軸の内部の重力係数は長軸のものより大きく、外へ行けば $h$ は 0 に近づく。「一気に飛ぶ」は省いても図2に情報が残る。

**冒頭・第2節の置換案**

> 一様な楕円体では、指定した軸に沿って $h$ は内部で一定になる。臨界の形では、潰した球なら赤道面の円板全体、伸ばした球なら長軸上の直径全体が、端を含めていっせいにつり合う。さらに変形すると、調べた軸上では中心だけが残る。一つの点が表面から中心まで順に動いたとは言えない。

> In a uniform ellipsoid, $h$ is constant along the interior of the chosen axis. At the critical shape, all points of the equatorial disc of the flattened spheroid, or of the long diameter of the stretched spheroid, are in balance at once, including the boundary. With further deformation, only the centre remains in balance on the axis studied. This does not specify a trajectory from the surface to the centre.

第2節見出しは「一様な楕円体で直径全体がつり合うとき / When a whole diameter of a uniform ellipsoid is in balance」。54行末は「赤道面のどの直径にも / for every diameter in the equatorial plane」。図1、2の現行の線と注記はこの説明と合う。

### 必4　AI の使用、171–175行　今回の確認を反映

前回の設計担当の独立計算と v0.1 の査読、二つの指摘の帰属は合う。「直したあとの本文は、二人には見せていない / The revised text was not shown to them」は今回の確認後には残せない。「どちらも直した」も最終稿に合わせる。他担当の確認完了を先取りしない。

> それらの指摘を受けて本文を改めた。改訂後の v0.5 は、設計担当が日英の本文、PDF、図、付属の計算記録を照合した。これは内部の最終確認である。

> The text was revised in response to those comments. For v0.5, the design reviewer checked the Japanese and English texts, PDFs and figures against the computational records. This was an internal final check.

## 直すとよい

### 1　冒頭16行、第3節58–71行　密度例と表の範囲

英語の “The distribution of mass decides what happens next” は第4節の形の効果が読みにくい。第3節の二つの例に絞る。69行では外重の速い自転の場合に初めから存在する内根も記した点がよい。71行の数は丸め値。追加ログの 1.4072 と 3.7438、内部の二根が一つになる条件からの簡単な照合値 $R\simeq4.29069$、$s\simeq0.832$ と合う。

> 楕円体では密度の変え方によって、つり合う位置の移り方が変わった。表の中心重の例では中心に達するまで正の側に一点ある。途中で密度が最大の例では $R\approx1.407$ で内側の点が生まれ、$R\approx3.744$ で外側の点が表面を通った。

> For ellipsoids, the paths of the balance points varied with the density profile. In the centre-heavy example in the table, there is one point on the positive side until it reaches the centre. In the example with a density maximum between the centre and the surface, an inner point appeared at $R\approx1.407$ and the outer point crossed the surface at $R\approx3.744$.

### 2　第4節90行、第6節143–144行　先行研究の言い方

[3] 第3.1節式(16)と表2の帰属、長軸固定と体積固定の違いは適切。[4] の図3・表A1と [5] 表A2に照らすと、英文の “a point … and one … first … and then …” は消えた二点が反対側でも再び合流するように読める。[5] ではイダ、ジオグラフォスの一度目は内部、二度目は表面。[9] の表面上の運動と本稿の力自体のつり合いも区別する。

> クレオパトラでは、自転を速めると、はじめ外と中にあった一組が一方の端の近くで、別の一組が反対の端の近くで、順に合流して消えた [4,5]。[5] は両方の合流位置を表面上としている。[9] は回転楕円体の表面に沿う運動の安定性を調べている。

> As Kleopatra's spin increased, an initially exterior point and an initially interior point merged and vanished near one end. A different pair then did the same near the opposite end [4,5]. Both mergers were reported to occur on the surface [5]. Reference [9] studies the stability of motion along the surface of a rotating ellipsoid.

第6節では 0.607 は基本設定の丸め値で、0.449 は一様流体のマクローリン回転楕円体の値。例外的な自転条件や一般の流体形状まで広げない。

> 基本設定では $\omega^2/(\pi G\bar\rho)\approx0.607$ で、一様流体のマクローリン回転楕円体での最大値約 0.449 [2] を超える。ここでは形をあらかじめ与えた。

> In the reference case, $\omega^2/(\pi G\bar\rho)\approx0.607$, above the maximum of about 0.449 for the Maclaurin sequence of homogeneous fluid spheroids [2]. We prescribed the shapes.

### 3　図4、5と第8節158行　線の読み方

図4の “only the angle energy reaches 0” はエネルギーの値とも読める。図5では重力側が長軸、角エネルギー側が潰した球の短軸。図の生成コードは、隔たりがおおむね $10^{-4}$ 以下の比較曲線に近似を使う。丸い先の $h_s$ に外側極限 $-4$ を代入し、角エネルギーでは臨界比と $s=1.001$ で評価した距離項の微分を用いている。円すいの計算の20桁は作業精度を指す。

> 図4の曲線のうち、表面で速さが 0 になるのは角エネルギーの対だけである。図5は、重力では伸ばした物体の長軸、角エネルギーでは潰した球の短軸を比べた。表面のごく近くでは、丸い先と角エネルギーの曲線に近似値を使った。とがった先端の計算は作業精度を十進20桁とした。

> Of the curves in Figure 4, only the speed of the angular-energy pair reaches zero at the surface. Figure 5 compares the long axis of a stretched body for gravity with the short axis of a flattened spheroid for angular energy. Very close to the surface, the round-tip and angular-energy curves use approximations. The pointed-tip calculation used a working precision of 20 decimal digits.

### 4　表紙、図1、データとコード

英語版にも版番号を入れる。図1の説明は日本語では次頁、英語では頁をまたぐ。図と同頁にまとめられると読みやすい。未使用の `figures/gravity_note01.png` は旧表現「一気に中心へ」を含み、今回の掲載図ではない。対応表に「図2の中の言葉…は残した」とあるが、v0.5 の掲載図では両言語とも既に「いっせい」に変わっており、図を戻す必要はない。

> 日本語草稿 v0.5。図1〜5と計算記録の確認に用いた版は `1abd925`。追加の数値は `note01_extra.log` にある。

> English draft v0.5. Figures 1–5 and the computational records were checked at commit `1abd925`. Additional numerical results are in `note01_extra.log`.

## 日英照合と確認の限界

- 第3節の12値と第4節の14値は、[第一段](ANSWER.md)と表示桁まで一致。式(1)〜(4)の番号・符号・係数、式(4)の 0.113 と 0.171、先端の表の8値、直接和と標準誤差も日英で一致した。600万と 6 million は同数。第8節の「草稿前に計算した」のは主表の条件であり、今回初めて読んだ追加例には広げない。
- 日英の図1〜5と両 PDF の全頁を目視し、対応する数、軸、凡例を確認した。上記の言葉の問題を除き、数値の取り違えは見つからなかった。英語版末尾の日本語要約は日本語版冒頭と一致するため、修正時に同期する。文献11件は改行指定を除き同一。データ表の40桁の番号4件は日英で一致し、両 PDF にも収録。自分の2件は Git 履歴とも一致。
- 設計担当が [3]、[4]、[5]、[6]、[11] の該当箇所を読んだとの記述は前回の記録に合う。[4][5] は arXiv 版。[6] の巻年は2016、[10] は号の年で2014と整合。[9][10] は今回、書誌と要旨まで確認した。設計担当は [2][7]〜[10] の本文を照合していない。[8] の最終巻頁、他担当の作業履歴やモデル設定、承認経緯、先行研究の網羅性は独立に確認できなかった。
- 今回は前回の独立計算、指定コミットの計算記録と短い数値照合を用いた。全計算の再実行、全形状への一般化、極限の厳密な証明は行っていない。
