# 第4論文 英語版 v1.0 査読メモ

対象　Katsushi Furuta, *What Stays and What Leaves*, Paper_IV_v1_0_EN.pdf（全19頁）。頁は紙面の番号。

**判定　軽微修正後に公開可。** 定理1・2、命題3、補題 R の主張を変更すべき誤りは見つからなかった。とくに、前稿で問題になった速度の零収束と集積点集合の連結性の論証は p.5 に入った。残る主な問題は、定理では区別できている場合を要旨と図の説明で一括していることである。

## 公開前に直す箇所

### 1　分水嶺が縁まで延びる条件

**場所**　p.2 英語要旨 “When the pair on the middle axis is absent” と p.19 日本語要旨「中間軸の対がなくなると」。

**理由**　中間軸対がない形には、分水嶺が空の (a) と、中心一点だけの (e) もある。ここで描きたい二本の線は、短軸対が残る (b) に限る。また端が閉包に属することと、有限時間での到達は別である。

**直しの案**

> When the short-axis saddles are present but the middle-axis maxima are absent, the divide consists of two curves whose closures meet the rim.

> 短軸の鞍点の対があり、中間軸の極大点の対がないとき、分水嶺は二本の曲線からなり、その閉包は縁に達する。

### 2　停留円と中心、軸上の型

**場所**　p.2 第1節の二度の “the stationary points form a circle” と p.5 “Corollary 4”。

**理由**　$y=1,\ b_p<z<c_p$ でも中心は停留点である。円上の軸との交点は孤立した鞍点・極大点ではない。p.6 の $y<1$ という限定を p.5 の型の説明にも入れる。

**直しの案**

> For $y=1$ and $b_p<z<c_p$, the stationary set consists of the centre and a circle.

> For $y<1$, the noncentral stationary points on the short axis, when present, are saddles in the disk. Those on the middle axis are maxima in the disk.

### 3　図2で $Z_1$ を横切るときの遷移

**場所**　p.7 第3節、図2の直前 “when $Z_1$ is crossed from right to left”。

**理由**　帯が中間軸全体に変わるのは、$X$ より下の弧で $T_x>0$ の場合。$X$ より上では $T_x<0$ なので、左右にあるのは (c) と (d1) である。図2と定理1の表は合っている。交点では $A_y$ と $T_x$ が同時に零になる。

**直しの案**

> Crossing $Z_1$ from right to left below $X$ takes us from (b) to (d2). Above $X$, the corresponding transition is from (c) to (d1). At $X$ itself both $A_y$ and $T_x$ vanish.

### 4　どの点が鞍点へ近づくか

**場所**　p.11 第6節冒頭 “a saddle attracts along the middle axis” と “exactly those on two stable branches”。

**理由**　中間軸自体は不変で、そこから短軸上の鞍点には行けない。中間軸に平行なのは鞍点での安定接線である。また p.6 の定義で枝は鞍点自身を含まない。固定解も含めていうなら鞍点を加える。

**直しの案**

> At each saddle, the stable eigendirection is parallel to the middle axis and the unstable eigendirection is parallel to the short axis. The stable manifold theorem gives two stable branches. The points converging to the saddle are the saddle itself and the points on these branches.

## 数学的な読み違いを防ぐ短い補足

### 5　集積点の時間条件

**場所**　p.5 第2節 “approaches arbitrarily closely (an accumulation point)”。

**理由**　速度の一様連続性を使った証明は正しい。ただし単に近くを通るだけなら有限時刻の軌道上の点も該当してしまう。ここで使うのは一つの解の無限時間での集積点である。

**直しの案**

> If $q(t_n)\to q_*$ for some sequence $t_n\to+\infty$, the extended gradient vanishes at $q_*$. The set of all such limits is the intersection of the nested compact connected closures of the orbit tails.

### 6　境界の両側

**場所**　p.13 “on either side ... there are ... points that go to the centre and points that leave”。

**理由**　各側に両種類の点が混在するとも読める。必要なのは、各境界点の任意の近傍に両種類の点があること。

**直しの案**

> Every neighbourhood of a point on a stable branch or of a saddle contains both points that converge to the centre and points that reach the rim in finite time.

### 7　計算の説明と証明の範囲

**場所**　p.15 “two different formulas”、p.16 “We do not follow trajectories by computer”。

**理由**　組み立て §3.3 では、軸上で両経路が同じ延長式 (7) を別々に評価する。さらに p.15 には14形で流線を数値追跡したとある。軌道追跡を使わないのは証明である。

**直しの案**

> At each point, two computational paths produced interval enclosures of $K$, which were checked for overlap.

> The proof does not rely on numerical integration of trajectories. The trajectory computations in Section 8 were diagnostic only.

## 確認範囲

- pp.8–10 の商の符号、接点での片側展開、短軸端の排除、pp.11–13 の逆向き有限端と無限端の区別、退化中心の対数評価は採用稿と整合する。
- pp.14–15 の命題3は円板外から縁の零点への収束を一般には除外していない。$z=1$ の回転による帰着と球の場合の定理2の適用は正しい。
- pp.9–10、15 の主要数値は [採用稿 §§3.1–3.4](https://github.com/cotaxxxx/bg-triaxial-family/blob/618fbed307afe2381bc1448063440fa3978227d9/evidence/astra/2026-12-28/DISK_FLOW_ASSEMBLY/ASSEMBLY_V2.md) および既確認の登録記録と整合する。区間計算・検査器の再実行、外部文献の全文照合、Zenodo の公開物の確認は行っていない。p.1 の “doi to be assigned” は公開時に確認する。
- 本査読は採用稿の組み立てに参加した側による原稿確認である。
