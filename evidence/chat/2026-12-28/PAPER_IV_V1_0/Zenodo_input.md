# Zenodo 入力文（第4論文）

DOI：10.5281/zenodo.25728481

**Resource type**：Publication / Preprint

**Title**
What Stays and What Leaves: How Angle Energy Determines the Fate of Points in Triaxial Ellipsoids

**Publication date**：2026-12-29

**Creator**：Furuta, Katsushi ／ Affiliation：DAYBREAK ／ ORCID：0009-0005-3129-8043

**Version**：v1.0 ／ **Language**：English

**License**：文書 CC BY 4.0、コード MIT（論文 III と同じ）

**Keywords**：angle energy; triaxial ellipsoid; gradient flow; basin of attraction; stationary points; computer-assisted proof; interval arithmetic; reproducibility

**Related works**（関係の種類は論文 III の登録に合わせる）
- 10.5281/zenodo.24495446 （論文 I）
- 10.5281/zenodo.24581453 （論文 II）
- 10.5281/zenodo.25695235 （論文 III）
- https://github.com/cotaxxxx/bg-triaxial-family （Is supplemented by）

**Description（英語）**

From a point inside a convex body, look around at the surface and square the angle between the line of sight and the surface normal. The mean of this square, weighted by the volume of the thin cones that spread from the point to the surface, is called the angle energy. Paper III of this series determined where the stationary points of this quantity lie, and how many there are, for ellipsoids whose three axes may have different lengths. All of them lie on the disk cut out by the plane through the centre perpendicular to the longest axis. The present paper asks what comes next. Starting from a point of the disk and always moving in the direction in which the angle energy decreases fastest, where does one arrive?

We write the three semi-axes in increasing order as y ≤ 1 ≤ z and treat only the shapes in the rectangle D = [5/16, 1] × [1, 6]. When the three lengths are all different, almost every point of the disk has one of only two fates: it approaches the centre, or it reaches the rim and leaves. The only exceptions are the stationary points themselves and a few curves that approach saddles. The form of the set that goes to the centre changes across the four curves of Paper II; it is the whole disk, a band, the inside of a closed ring, a segment on the middle axis, or the centre alone. A ring occurs only for the shapes with five stationary points, that is, when both the short axis and the middle axis carry a pair of stationary points other than the centre. Then four flow lines that join maxima and saddles alternately form the ring, and only its inside goes to the centre. When the short axis carries its pair but the middle axis does not, the ring does not close, and the dividing line consists of two curves that extend to the rim. A point off the disk either reaches the surface or approaches the disk without limit and converges to a single point.

The proof rests on two things. One is a monotone quantity that orders the flow between the axes; it comes from a positivity result of Paper III. The other is a lemma stating that the pattern of inflow and outflow along the rim is decided by two signs at the ends of the axes. The lemma is proved with computer assistance, by interval computations at 8,512 points and interpolation.

Files: the paper (PDF), a reproduction archive (bundles, assembly document, audit records and figure script), and the original result of the computation.

**Description（日本語。英語の下に続けて貼る）**

とどまるもの、出ていくもの ― 三軸楕円体の角度エネルギーが決める、点の行き先

凸体の内部の点から表面を見回し、視線と表面の法線とのずれの角を二乗し、点を頂点として表面へ広がる細い錐の体積を重みにして平均した量を、角度エネルギーと呼ぶ。この連作の論文 III は、三本の軸の長さが違ってもよい楕円体について、この量の停留点がどこに何個あるかを決めた。停留点はすべて、最長軸に垂直で中心を通る切り口の円板の上にある。本論文は、そこから先を問う。円板の一点から、角度エネルギーがいちばん速く減る向きへ進み続けると、どこへ着くか。

三本の半軸を、短い順に y ≤ 1 ≤ z と書き、形は長方形 D = [5/16, 1] × [1, 6] の中だけを扱う。三本の長さがすべて違うとき、円板の点の行き先は、ほとんどの場合、二つしかない。中心へ近づくか、縁に達して外へ出るかである。例外は、停留点そのものと、鞍点へ近づく数本の曲線だけである。中心へ集まる範囲の形は、論文 II の四本の曲線を境目にして変わり、円板の全体、帯、閉じた輪の内側、中間軸の上の線分、中心の一点のどれかになる。輪ができるのは、停留点が 5 個ある形、つまり短軸と中間軸の両方に、中心以外の停留点の対がある形に限る。このとき、山と鞍点を交互に結ぶ四本の流線が輪をなし、その内側だけが中心へ集まる。短軸の対があって中間軸の対がないときは、輪は閉じず、分かれ目は、縁まで延びる二本の線になる。円板の外の点は、表面に達するか、円板へ限りなく近づいて一点に収束する。

証明の要は二つある。一つは、軸の間を進む流れの順序を決める単調な量で、論文 III で示した正値性から出る。もう一つは、縁での流れの出入りの型が、二つの軸の端の符号だけで決まるという補題で、8,512 点での区間計算と補間による計算機援用証明で示す。

**登録するファイル**
1. Paper_IV_v1_0_EN.pdf
2. Paper_IV_v1_0_JA.pdf
3. Paper_IV_v1_0_reproduction.zip
4. RIM_LEMMA_MAIN_RUN_result.zip
