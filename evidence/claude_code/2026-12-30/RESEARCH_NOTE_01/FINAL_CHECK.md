# 研究ノート 01、草稿 v0.5 の最終確認（Claude Code）

- 対象：commit 1abd925 の v0_5/Note01_JA.md と en/Note01_EN.md、二つの PDF（全ページを縮小した画像で）、v0_4/RESPONSE_TO_REVIEWS.md、note01_extra.py と log。
- もう一方の担当の枝、chat_checks、AUDIT の文書は開いていない。
- 行番号は、JA が日本語版、EN が英語版の .md のもの。計算は `check_final.py`、`check_final.log`。

## 1. 結論

前回の「必ず直す」二つは、正しく直っている。**新しい「必ず直す」は四つ**で、どれも一、二文の直しで済む。表の数に誤りはない。

| 依頼の問い | 答え |
|---|---|
| 前回の必1（なめらかという条件） | 直った。ただし、直した所に、新しい言い過ぎが一つ入った（必1）。もとは、前回の私の置き換え文の「先端がとがった形では」が広すぎたためである |
| 前回の必2（[5] の報告） | 直った |
| 第 5 節の前半（なめらかな表面で止まらない） | 正しい。第 3 節の別の密度（中が重い三つ、外が重い d = 0.25 と 0.75、途中が高い物体）でも、潰した球と伸ばした球の両方で、表面の速さは内も外も 0 でなかった |
| 第 5 節の後半（1.737） | 値は正しい。「10 分の 1 になるたびに」は、先端に十分近い所での話である（必2） |
| 第 2 節（いっせいにつり合う） | 第 2 節の文は正しい。一枚目の言い方だけ、広すぎる（必3） |

前回の REVIEW.md で、隔たり 10⁻² の速さを 0.349 と 0.242 と書いた。これは、形を先端に来た時のものに止めた値である。草稿の 0.343 と 0.234 は、その場所に来る時の形で測った値で、**こちらが定義に合う**。計算し直して、草稿の八つの値はすべて合った。

## 2. 必ず直す

**必1．止まるのは「とがった先端」一般ではなく、円すいの先端である（JA 15、134、136、144、EN 15、134、136、144）。**
円すいより**鋭い**先端では、重力の傾きは有限に留まり、止まらない。半径を (1 − y²)^p に比例させて確かめた（p = 1 が円すい、自転は同じ）。

| 先端 | 先端での傾き（内、外とも） | 外の速さ |
|---|---|---|
| 円すい（p = 1） | 限りなくきつくなる | 0 に近づく |
| もっと鋭い（p = 1.5） | −2.90 に落ち着く | 0.290 |
| もっと鋭い（p = 2） | −2.14 に落ち着く | 0.383 |

円すいより少し鈍い先（p = 0.75）でも、傾きは、ゆっくりだが有限の値に近づく（手の見積もりと、10⁻⁶ までの計算）。

- JA 15
> 「2. **先端が円すいなら、重力でも止まる。** 先端が円すいの形をした物体では、つり合う所は先端に近づくほど遅くなり、速さは 0 に近づいた。」
- EN 15
> "2. **If the tip is a cone, it stops even with gravity.** For a body whose tips are cones, the balance point became slower the closer it came to the tip, and its speed approached 0."
- JA 134「先がとがった物体では」→「先端が円すいの物体では」。EN 134 "For the body with a pointed tip" → "For the body with a conical tip"
- JA 136「とがった先端では、同じ対数の形で、限りなくきつくなる。」
> 「円すいの先端では、同じ対数の形で、限りなくきつくなる。とがっていれば必ずそうなるのではない。円すいより鋭い先端（半径が $(1-y^2)^{3/2}$ と $(1-y^2)^2$ に比例する二つ）では、確認の担当の計算で、傾きは限りのある値に留まり、速さは 0 にならなかった。」
- EN 136 "but at a pointed tip it becomes steeper without limit in the same logarithmic way."
> "but at a conical tip it becomes steeper without limit in the same logarithmic way. This does not happen at every pointed tip: at two tips sharper than a cone (radius proportional to $(1-y^2)^{3/2}$ and $(1-y^2)^2$), computed by the checking role, the slope stayed finite and the speed did not become 0."
- JA 144「とがった先端で」→「円すいの先端で」。EN 144 "at a pointed tip" → "at a conical tip"
- 第 7 節の問い 4（JA 153、EN 153）も合わせる。
> JA「**とがり方。** 稜では、速さはどう変わるか。先端では、速さが 0 に近づくのは、円すいのときだけか。」
> EN "**Sharpness.** How does the speed change at an edge? Among tips, does the speed approach 0 only for a cone?"
- EN の終わりの日本語の要約（EN 231）も、JA 15 と同じに直す。

**必2．1.737 に「先端に十分近い所では」を付ける（JA 125、EN 125）。**
形を止めて測ると、1 桁ごとの増え方は、10⁻² から 10⁻³ では内 1.671、外 1.805 で、1.737 になるのは 10⁻⁵ より近い所である。表が 10⁻² から始まるので、読み手が確かめると合わない。
> JA「先端に十分近い所では、先端までの隔たり |1 − s| が 10 分の 1 になるたびに、傾きの大きさは 1.737 ずつ増えた（単位は $\pi G\bar\rho$。隔たりが $10^{-5}$ より小さい所の値）。」
> EN "Close enough to the tip, each time the distance |1 − s| to the tip became ten times smaller, the size of the slope increased by 1.737 (in units of $\pi G\bar\rho$; the value for distances below $10^{-5}$)."

**必3．一枚目の「中が端から端まで」（JA 16、EN 16）。** つり合うのは、潰した球では赤道面の円板、伸ばした球では長い軸の上だけである。英語の "the whole interior" は、物体の中のすべての点と読め、誤りになる。第 2 節は正しい。
> JA「ある形になったとたん、見ている軸の上では、中が端から端まで、いっせいにつり合う（潰した球では、赤道面の中の全部）。次の瞬間には、中心しか残らない。」
> EN "at one particular shape everything inside on the axis we look at, from end to end, balances at once (for a flattened ball, the whole equatorial disc), and immediately afterwards only the centre is left."
EN の終わりの日本語の要約（EN 232）も直す。

**必4．「直したあとの本文は、二人には見せていない」（JA 173、EN 173）。** この確認で、事実と合わなくなる。確認の担当については、次のように書ける。設計の担当については、その担当の報告で決める。
> JA「直したあとの本文（v0.5、日本語版と英語版）は、確認の担当が読み、円すいより鋭い先端では止まらないことなどを指摘した。それも直した。」
> EN "The revised text (v0.5, Japanese and English) was read by the checking role, which pointed out, among other things, that the point does not stop at tips sharper than a cone. This was corrected as well."

## 3. 直すとよい

**良1．第 7 節の問い 1 は、前の半分に短い答えがある（JA 150、EN 150）。** 第 3 節の二つの族では、楕円体の h は

h(s) = 4 ∫₀¹ ρ(s²t²) t² / √(R²(1 − t²) + t²) dt（潰した球、s ≤ 1）、4 ∫₀¹ ρ(s²t²) t² / (R²(1 − t²) + t²) dt（伸ばした球、s ≤ 1）

と書ける（πGρ̄ = 1）。だから、密度が外へ減れば h は中で減り、増えれば h は中で増える。外では h はいつも減り、R を増やすと、どの s でも h は減る（s > 1 では、潰した球は ρ(t²)t²/(s²√(R²(s² − t²) + t²))、伸ばした球は ρ(t²)t²/(s(R²(s² − t²) + t²)) を積分する）。これで、問いの前の二つは「はい」になる（中心の密度は有限、始まりのつり合う所は球の外にあるとする）。第 5 節の「分子は 0 でない」も、ここから出る。計算の式と 10⁻¹⁵ で合うことも確かめた。専門家への問いとして残すなら、残るほうを問うとよい。
> JA「**密度。** 潰した球と伸ばした球では、密度が外へ減り続ければ「表面を通って中心へ」、増え続ければ「二つの点が表面で出会って消える」になることが、一重の積分の式から出る（確認の担当による）。三本の軸の長さがすべて違うときや、ほかの形の変え方では、どうか。密度が途中で高くなるときは、何通りあるか。」
> EN "**Density.** For flattened and stretched balls, the single integral shows that the behaviour is "through the surface to the centre" if the density keeps decreasing outwards, and "two points meet at the surface and vanish" if it keeps increasing (observed by the checking role). What happens when the three axes all have different lengths, or when the shape is changed in other ways? How many possibilities are there if the density is highest in between?"

**良2．問い 2 は、このままの文では答えが「いいえ」になる（JA 151、EN 151）。** 三本の軸の長さがすべて違う一様な楕円体を、長い軸に垂直な薄い輪切りに分け、輪切りごとに、軸のまわりに少しずつ違う角だけ回す。物体は楕円体でなくなるが、軸の上の重力は変わらない（軸に沿う力は、軸からの距離の分布だけで決まり、横向きの力は、輪切りの対称性で 0 になる）。
> JA「**形。** 一様な物体で、長い軸のまわりの回転体に限ると、軸の中の点が全部いっせいにつり合うのは、楕円体のときだけか。」
> EN "**Shape.** Among uniform bodies of revolution about the long axis, is it only for ellipsoids that all points inside on that axis balance at once?"

**良3．「傾きは折れるだけ」（JA 136、EN 136、EN 110）。** 折れるのは線で、傾きは跳ぶ。英語の "bent" は、なめらかに曲がるとも読める。
> JA 136「重力では、なめらかな表面で線が折れ、傾きは限りのある分だけ跳ぶが、」
> EN 136 "With gravity, the curve has a corner at a smooth surface and its slope jumps by a finite amount, but"
> EN 110 "This is why the curves in Figure 2 are bent at the surface." → "This is why the curves in Figure 2 have a corner at the surface."

**良4．第 5 節に、丸い先端の六つの形も書く（JA 110、EN 110）。** 一枚目は「調べたなめらかな物体のどれでも」と言うが、第 5 節は楕円体のことしか書いていない。確認の担当の第一段（`66bb8ad`）に、六つの形の速さがある（外は 0.163〜0.173、内は 0.897〜3.746）。
> JA「第 4 節の、楕円体でない六つの形でも、確認の担当の計算で、先端での速さは内も外も 0 でなかった。」
> EN "For the six shapes of Section 4 other than the ellipsoid, too, the speed at the tip, computed by the checking role, was not 0 on either side."

**良5．第 4 節の形での速さの測り方（JA 125、EN 125）。** R は「長い半径 ÷ 短い半径」と決めてある。回転体では「長さ ÷ 幅」を使う、と一言足す。
> JA「（ここでは、R は長さ ÷ 幅である）」 EN "(here R is length ÷ width)"

**良6．英語の題の "It"（EN 2、14、15）。** 何が止まらないのかが、題だけでは分からない。
> 題 "With Gravity, Balance Points Do Not Stop at a Smooth Boundary"
> EN 14 "**If the surface is smooth, they do not stop.**" にそろえるなら、EN 15 は "**If the tip is a cone, they stop even with gravity.**"

**良7．英語の "what if the gravity were real?"（EN 30）。** 重力が本物でないという仮定に聞こえる。
> "what happens with real gravity?"

**良8．[10] も arXiv の版で読んだ（JA 175、EN 175）。**
> JA「[10] は確認の担当（arXiv の版）である。」 EN "and by the checking role for [10] (in the arXiv version)"

## 4. 日本語版と英語版の照合

- 小数、文中の式、commit、文献 11 件は、機械で比べて同じだった。別行の式 (1)〜(4) は、目で見て同じだった。英語版の終わりの日本語の要約は、日本語版の一枚目と同じである。
- 条件と言い切り方の違いは、必3 の "the whole interior" だけである。

## 5. 先行研究と、AI の役割

- 確認の担当についての記述は、必4 を除いて事実と合う。とがった先端の例外と、密度が途中で高い例を見つけたこと、[4]、[5]、[10] を読んだこと、表の数が一致したことは、自分の commit の中身と合う。
- [5] と [10] の書き方は、読んだ本文と合う。[9] の DOI は、出版社の頁へつながる。
- 設計の担当が読んだ [3] の 3.1 節、[6]、[11] の中身は、確かめていない。

## 6. 公開してよいか

**必ず直す四つを直せば、日本語版も英語版も、公開してよいと考える。** 良1 と良2 は、すぐ答えの出る問いを「専門家への問い」として出すことになるので、直すことを強く勧める。

## 7. できなかったこと

- [2]、[3]、[6]〜[9]、[11] の本文の確認。
- 設計の担当についての記述と、その commit の中身の確認（枝を開かない約束のため）。
- 円すいより鈍い先（p = 0.75）の、傾きの行き先の正確な値。稜の計算。
