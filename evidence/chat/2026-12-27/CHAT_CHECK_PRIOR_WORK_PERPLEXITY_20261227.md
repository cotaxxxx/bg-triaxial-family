# 先行研究の調査（Perplexity）と監査の照合

2026-12-27 ｜ Claude（監査） ｜ 調査の記録。証拠ではない。見つからなかったことは、存在しないことを意味しない。

## 照合の結果

- 挙がった 10 件はすべて実在する。題名・著者は一致。掲載情報は Crossref で 1 件（Aliyev）を確認、他は検索結果と arXiv による。O'Hara 2012 と Moszyńska 2000 の巻・頁、撤回・訂正の有無（Aliyev 以外）は未確認。
- E_K と同じ量を扱う文献は、Perplexity でも監査の検索でも見つからなかった。

## 報告の訂正

1. Aliyev の軸比の条件（定理 4）が分類するのは、二枚の焦曲面が楕円体の**表面と交わるか**であり、法線の本数ではない。本数 2、4、6 は点と焦曲面の位置関係で決まり、出典は Joachimsthal 1861。論文は楕円体の内部の点を特に取り上げていない。
2. Sakata の Remark 2.16 は中心の位置の話。一意性は Lemma 2.17（α≤1、凸）と Lemma 2.18（α≥m+1）。
3. 1<α<m+1 の凸体では、O'Hara（arXiv:1109.5069）が一意と予想し、その論文の時点では未解決。報告には抜けていた。
4. Waters–Cherrie の「軸が等しいと法線が無限個」は確認できなかった。

## 使える対比

- Liu–Peng–Zhong（arXiv:2603.25096）定理 1.4：境界までの距離 ρ だけの凸・減少関数を球面で積分した量は、凸領域で停留点が一つ。E_K は法線の向きも使うので、この形に入らない。
- 楕円体の点を通る法線の本数（2、4、6）は、点の位置で個数が変わる古典の例。
- Figueras–Tucker–Zgliczyński（arXiv:2204.08812）：区間演算でパラメータ全域の平衡点を数える手法の先例。原典と照合済み：質量の領域 [0,0.5]×[0,0.55] で 8 個、[0,0.5]×[0.58,0.67] で 10 個（定理 8）、間の帯 [0,0.5]×[0.55,0.58] では 7＋(1、2、3) 個（定理 9）。個数の結果自体は Barros–Leandro（SIAM J. Math. Anal. 46, 2014）が先で、この論文は別証明。ちょうど 9 個になる質量の値は、読んだ範囲では示されていない。定理 12 は箱の中で解が高々一つという局所の一意性である。付録 A の後半は読んでいない。

## 報告の原文

## 調査範囲

査読論文・プレプリントを、arXiv、Springer、EMIS/BJGA、出版社ページで検索しました。以下では、実際に本文（HTML/PDF）または要旨を読んだ範囲を明記します。「見つからなかった」は、私が使った検索の範囲での話であり、不存在の主張ではありません。

## Q1. E_K そのもの、または同値な量

**E_K をそのまま、あるいは定数倍・明示的な同値形で扱った査読文献は、今回の検索では見つかりませんでした。** 「angle energy」「mean squared angle」「cone-volume + angle」「radial-normal angle」などを英語で検索しましたが、該当する一次資料は確認できませんでした。

周辺用語として確認できたものは次の通りです。

- 凸体の「radial angle」は、動径方向と外向き法線のなす角として定義され、λ-convex body の等周問題などで使われています。ただし、その二乗を錐体積で平均する汎関数は扱っていません［］。
- 各点 p に関する重み \(\langle x-p,\nu(x)\rangle dS(x)\) は、p を頂点とする錐体積要素そのものです。cone-volume measure の標準的な定式化は多数ありますが、角度の二乗を積分する汎関数は見つかりませんでした［］。
- 法線写像をベクトル場とみなし、距離の二乗 \(D^2\) の臨界点を数える研究はあります。これは「角度の二乗」ではなく「距離の二乗」であり、E_K とは別の汎関数です［］。

なお、検索で唯一 E_K の定義文に一致した項目は、禁止された著者著作と重なる非査読成果だったため、先行研究として数えていません［］。

## Q2. 内部点 p を変数とする関数の停留点が複数ある研究

結論として、**「凸体の内部点 p を変数とし、そのスカラー関数の停留点が2個以上あることを具体的に数えた」文献は、今回の範囲では見つかりませんでした。** 主要な結果は一意性定理です。

| 関数・中心 | 結果 | 多停留点の有無 | 出典 |
|---|---|---|---|
| radial center（次数 α） | 凸体で \(0<\alpha\le 1\) なら一意。\( \alpha\ge m+1\) でも一意 | 一意性のみ。非凸では非一意になり得る | Sakata, Remark 2.16 周辺［］ |
| renormalized Riesz potential | 凸集合で \(\alpha\le1\)、または一般集合で \(\alpha\ge m+1\) なら一意 | 一意性のみ。非凸・中間次数では非一意の可能性 | O'Hara, §3.5［］ |
| Santaló point | 任意の凸体で一意 | 一意性のみ | Wolfram MathWorld の要約［］ |
| illuminating center / hot spot | 各パラメータで一意な臨界点 | 一意性のみ | Sakata, §4［］ |
| 境界の平衡点の個数 \(n_K(c)\) | c を内部で動かすと、平面凸体で4個以上になり得る。矩形は8個 | 複数個あり。ただし停留点は ∂K 上 | Lángi–Várkonyi, §3.5［］ |
| ψΩ の臨界点 | 凸な楕円では一意。非凸な同心円環では臨界点が円全体になる | 凸体では一意、非凸で連続集合 | 2603.25096 の要旨・例［］ |

重要な区別として、\(n_K(c)\) は「c を固定したときの ∂K 上の平衡点・法線の個数」を c の関数として数えたものです。c についてのスカラー関数の停留点を数えたものではありません［］。したがって、E_K の停留点数の先行研究として直接使えるものではありません。

## Q3. 楕円体で個数を数え、軸比・位置で分類した研究

もっとも近いのは、楕円体の法線の本数を点の位置で分類する研究です。

| 文献 | 数えたもの | 主結果 | E_K との違い |
|---|---|---|---|
| Aliyev 2024［］ | 楕円体の外部・内部の点 A を通る法線の本数 \(n(A)\) | 2本、4本、6本。点が2枚の caustic の外か、片方の内か、両方の内かで決まる。軸比の閾値でも分類（Theorem 4） | 法線の本数のみ。角度の二乗平均は扱わない |
| Waters–Cherrie 2022［］ | 法線写像の臨界点。三軸楕円体では最大・鞍・最小の6点 | 原点が焦面を横切ると、臨界点が1対生成・消滅する（saddle-center bifurcation） | 距離の二乗 \(D^2\) の臨界点。E_K の停留点ではない |
| Várkonyi–Domokos 2006［］ | 表面上の静的平衡点の個数・型 | 三軸楕円体は平衡クラス {2,2} | 平衡点は ∂K 上。内部点 p の汎関数ではない |
| Domokos–Lángi–Szabó 2012［］ | 離散化した楕円体の平衡点数 | 連続体の「想像平衡指数」を提案し、離散楕円体で検証 | 離散近似。E_K とは無関係 |

Aliyev の結果は、軸比を変えたときの法線本数の変化を具体的な不等式で分類しており、Q3 の「軸の比で分類」にかなり近いものです。ただし数えているのは法線の本数であって、角度エネルギーの停留点ではありません［］。

## Q4. パラメータ領域全体での停留点総数の計算機援用証明

**停留点の「総数」をパラメータ領域全体で厳密に決めた研究はあります。** ただし Chebyshev 補間を主武器にしたものと、区間演算を主武器にしたものは別です。

- Figueras–Tucker–Zgliczyński は、平面円制限4体問題の相対平衡点を、質量パラメータの各領域で正確に8個、9個、10個と数えました。区間演算による排除・存在・一意性証明と、分岐が起きないことの証明を組み合わせています（Theorem 6–9）［］。
- Breden–Hénot は、Chebyshev 級数による高次補間と、重み付き \(\ell^1\) 空間上の quasi-Newton 作用素の収縮による厳密な誤差評価を組み合わせています。一本の分枝全体を一度に検証でき、多パラメータ継続にも拡張されます。ただし「停留点の総数を数える」ことが主目的ではなく、分枝の存在検証が主目的です［］。
- パラメータ不確実性下の平衡点計算を扱う研究では、区間解析によりパラメータボックス全体で平衡点の排除・存在・一意性を証明し、すべての平衡点を含む外側包囲を構成しています。ただしこれは工学系のプレプリントで、査読状況は未確認です［］。

Chebyshev 補間と厳密誤差評価を「パラメータ領域全体の符号証明」に使った例としては、Breden–Hénot がもっとも近いものです。彼らは分枝の検証に使っており、停留点総数の数え上げそのものではありません［］。

## Q5. 回転楕円体・三軸楕円体で対称性が破れる研究

**「内部点 p を動かすと、対称性のため連続的だった臨界点の円が離散点に分かれる」ことを明示的に定理化した文献は、今回の範囲では見つかりませんでした。**

近いものは次の2つです。

- Waters–Cherrie は、三軸楕円体の中心では6個の法線臨界点がある一方、軸が等しい非 GENERIC な場合には無限個の法線があると述べています。また、原点を動かして焦面を横切ると、臨界点が1対ずつ生成・消滅することを示しています。これは「連続臨界集合が離散点に分かれる」描像と整合しますが、円の分裂そのものを定理にはしていません［］［］。
- Aliyev は、軸比が \(a^2<2c^2\)、\(b^2<2c^2\le a^2\)、\(b^2\ge 2c^2\) のどの場合かで、caustic と楕円体の交わり方が変わり、法線の本数が2、4、6に変わることを示しています。変数は点 p ではなく軸比（形）です［］。

形状の対称性破れとしては、球を単一球面調和関数で摂動したときの平衡点の分裂・個数を扱う研究もありますが、これも内部点 p を変数とするものではありません［］。

## 文献リスト

読んだ範囲は「全文（HTML/PDF）」「要旨＋該当節」「検索結果の要旨のみ」で区別します。

1. Yagub N. Aliyev, “Apollonius Problem and Caustics of an Ellipsoid,” *International Electronic Journal of Geometry* 17(2) (2024), 402–420. DOI: 10.36890/iejg.1368456. arXiv:2305.06065. 読んだ範囲：全文 HTML の該当節（Theorem 1, 4, 5）［］［］。
2. Thomas Waters, Matthew Cherrie, “The normal map as a vector field,” *Balkan Journal of Geometry and Its Applications* 27(2) (2022), 145–157. arXiv:2209.04279. DOI 未確認。読んだ範囲：全文 PDF の §2–§4［］［］。
3. Zsolt Lángi, Péter L. Várkonyi, “Centroids and equilibrium points of convex bodies,” arXiv:2407.19177 (2024; v2 2025). 掲載誌・DOI 未確認。読んだ範囲：HTML の §3.5［］［］。
4. Péter L. Várkonyi, Gábor Domokos, “Static Equilibria of Rigid Bodies: Dice, Pebbles, and the Poincaré–Hopf Theorem,” *Journal of Nonlinear Science* 16(3) (2006), 255–281. DOI: 10.1007/s00332-005-0691-8. 読んだ範囲：要旨と検索結果の抜粋［］［］。
5. Gábor Domokos, Zsolt Lángi, Tímea Szabó, “On the equilibria of finely discretized curves and surfaces,” *Monatshefte für Mathematik* 168(3–4) (2012), 321–345. DOI: 10.1007/s00605-011-0361-x. 読んだ範囲：要旨と検索結果の抜粋［］［］。
6. Shigehiro Sakata, “Stationary radial centers and characterization of convex polyhedrons,” arXiv:1603.08324 (2016). 掲載誌・DOI 未確認。読んだ範囲：HTML の §2–§4［］［］。
7. Jun O'Hara, “Renormalization of potentials and generalized centers,” *Advances in Applied Mathematics* 48(2) (2012), 365–392. DOI: 10.1016/j.aam.2011.09.003. 読んだ範囲：HTML の §3.5 と要旨［］［］。
8. Maria Moszyńska, “Looking for selectors of star bodies,” *Geometriae Dedicata* 81 (2000), 131–147. DOI: 10.1023/A:1005208712952. 読んだ範囲：検索結果の要旨のみ（本文未読）［］［］。
9. Jordi-Lluís Figueras, Warwick Tucker, Piotr Zgliczyński, “The Number of Relative Equilibria in the PCR4BP,” *Journal of Dynamics and Differential Equations* 36 (2024), 2827–2877. DOI: 10.1007/s10884-022-10230-6. 読んだ範囲：HTML の §5–§7（Theorem 6–9）［］［］。
10. Maxime Breden, Olivier Hénot, “Efficient Rigorous Continuation via Chebyshev Series Expansion I,” arXiv:2609.22689 (2026). DOI 未確認。読んだ範囲：要旨と §1、§4.2［］［］。

## 使った検索語とデータベース

主なデータベースは arXiv、SpringerLink、EMIS/BJGA、出版社ページです。使った検索語は次の通りです。

- `"angle between radius vector and normal" convex body`
- `"radial-normal angle" convex body`
- `"angle energy" ellipsoid stationary points`
- `"mean squared angle" convex body normal`
- `"cone volume" "angle" functional convex body`
- `"radial center" uniqueness convex body`
- `"Riesz potential" maximum points convex body`
- `"Santaló point" critical points convex body`
- `"number of normals" ellipsoid interior point`
- `"concurrent normals" ellipsoid`
- `"static equilibria" ellipsoid`
- `"computer-assisted proof" "number of critical points" parameter`
- `"rigorous Chebyshev interpolation" bifurcation`
- `"validated numerics" "number of equilibria" parameter`
- 日本語：`楕円体 法線 動径 角度 停留点`、`楕円体 内部 点 法線 本数 焦曲面`

ドイツ語・フランス語・ロシア語の一次資料は、今回の検索では E_K に直接対応するものを確認できませんでした。