# bg-triaxial-family — stationary points inside ellipsoids

Working repository of the **DAYBREAK project** (Katsushi Furuta, [ORCID 0009-0005-3129-8043](https://orcid.org/0009-0005-3129-8043)) for the papers on triaxial ellipsoids and on ellipsoids in every dimension. It holds the drafts, proofs, checks, rulings and computations behind them, including failures and corrections. If this page and a published record disagree, the published record is correct.

三軸楕円体と、すべての次元の楕円体についての論文の、作業の置き場所です。原稿、証明、確認、裁定、計算を、失敗と訂正も含めて残しています。このページと公開した記録が食い違うときは、公開した記録が正しいものとします。

**The question / 問い。** Look around at the surface from a point inside an ellipsoid and average how obliquely the lines of sight meet it. Where are the stationary points of this average, and how do they change with the shape? / 楕円体の中の点から表面を見回し、視線の斜めの度合いを平均する。その平均の停留点はどこにあり、形とともにどう変わるか。

## Published papers / 公開した論文

None of these has been peer reviewed. / どれも査読を受けていません。

| Paper / 論文 | Scope and kind of proof / 範囲と証明の種類 | Date | DOI |
|---|---|---|---|
| **II. A Map of the Angle Energy on Triaxial Ellipsoids**<br>三軸楕円体の形の地図 | θ²; a stated rectangle of shapes; computer-assisted / θ²、決めた長方形の範囲の形、計算を使う証明 | 2026-11-27 | [10.5281/zenodo.24581453](https://doi.org/10.5281/zenodo.24581453) |
| **III. One, Three, Five, and Nothing Outside**<br>1個、3個、5個、そして外にはなにもない | θ²; the same rectangle; computer-assisted / θ²、同じ範囲、計算を使う証明 | 2026-12-28 | [10.5281/zenodo.25695235](https://doi.org/10.5281/zenodo.25695235) |
| **IV. What Stays and What Leaves**<br>とどまるもの、出ていくもの | θ²; the same rectangle; computer-assisted; depends on III / θ²、同じ範囲、計算を使う証明、論文 III に依存 | 2026-12-29 | [10.5281/zenodo.25728481](https://doi.org/10.5281/zenodo.25728481) |
| **The Sphere and Just One More**<br>球と、もう一つだけ | Spheroids with a tilted density; count by hand, position computer-assisted / 密度を片寄せた回転楕円体、個数は手の証明、位置は計算を使う証明 | 2026-12-29 | [10.5281/zenodo.25729859](https://doi.org/10.5281/zenodo.25729859) |
| **The Ruler That Untangles**<br>ほどける物差し | −log cos θ; all ellipses and all ellipsoids in three dimensions; by hand / −log cos θ、平面と三次元のすべての形、手の証明 | 2026-12-29 | [10.5281/zenodo.25734612](https://doi.org/10.5281/zenodo.25734612) |
| **Two More Points Each Time, Still One Island**<br>二つずつ増えても、島は一つ | −log cos θ; every dimension d ≥ 2; by hand / −log cos θ、二次元以上のすべての次元、手の証明 | 2026-12-30 | [10.5281/zenodo.25767533](https://doi.org/10.5281/zenodo.25767533) |
| **The Way Back to the Ball**<br>球への帰り道 | −log cos θ; the shape itself moves, main theorem for d ≥ 3; by hand / −log cos θ、形のほうが動く、主定理は三次元以上、手の証明 | 2026-12-30 | [10.5281/zenodo.25768527](https://doi.org/10.5281/zenodo.25768527) |
| **Squeeze It, and They Come In from Outside**<br>潰すと、外から中に入ってくる | −log cos θ extended to the outside; three dimensions by hand; for d ≥ 4 stated without proof / 外へ広げた −log cos θ、三次元は手の証明、四次元以上は証明を載せずに述べる | 2026-12-30 | [10.5281/zenodo.25772763](https://doi.org/10.5281/zenodo.25772763) |
| **Born on the Surface, Parting Inside and Out**<br>表面で生まれて、中と外に分かれる | Convex bodies other than ellipsoids, on an axis; by hand with interval arithmetic for parts; other curves and shapes computed only / 楕円体でない凸体、軸の上だけ。手の証明と一部に区間計算、ほかの曲線と形は計算だけ | 2026-12-30 | [10.5281/zenodo.25784347](https://doi.org/10.5281/zenodo.25784347) |

**Research note / 研究ノート** (computation, not a proof / 計算によるもので、証明ではない)

| Note | Scope | Date | DOI |
|---|---|---|---|
| **01. With Gravity, Balance Points Do Not Stop at a Smooth Boundary**<br>重力では、なめらかな境界で止まらない | Real gravity and spin instead of the angle energy; chosen shapes, densities and rates of spin / 角度エネルギーの代わりに本物の重力と自転、決めた形と密度と自転 | 2026-12-30 | [10.5281/zenodo.25774384](https://doi.org/10.5281/zenodo.25774384) |

Paper I, on spheroids, belongs to [bg-spheroid-family](https://github.com/cotaxxxx/bg-spheroid-family). All records of the project are listed in the [research catalog](https://github.com/cotaxxxx/DAYBREAK-project-research-catalog). / 論文 I（回転楕円体）は bg-spheroid-family に、全体の一覧は研究目録にあります。

## Where to find things / どこに何があるか

The current records are **not on this branch**. / いまの記録は、この `main` ブランチには**ありません**。

| Place | Content |
|---|---|
| [`evidence/triaxial-chat` → `evidence/chat/`](https://github.com/cotaxxxx/bg-triaxial-family/tree/evidence/triaxial-chat/evidence/chat) | audits, rulings, requests, drafts and publication records, by date / 監査、裁定、依頼書、原稿、公開の記録（日付ごと） |
| branches `astra/…`, `codex/…`, `evidence/astra-…` | design role: proofs, designs, checks / 設計の担当 |
| branches `claude/…`, `claude-code/…` | checking role and other readings / 確認の担当と、ほかの読み |
| branches `evidence/dig/…` | results of the main computations / 本計算の結果 |
| `main` | this page, and the material imported in November 2026 ([index](EVIDENCE_INDEX.md)) / このページと、2026年11月に取り込んだ資料 |

The commits cited in each paper identify the exact files. Each paper's record on Zenodo also carries an archive with its papers and records. Most working documents are in Japanese. / 論文に書いた commit の番号で、元のファイルをたどれます。Zenodo の各記録にも、資料をまとめた ZIP があります。

## How the work is done / 進め方

One author and several AI systems with separate roles (design, checking, audit, literature). The author poses the questions, decides what to adopt, and is responsible for the content. AI systems are not authors. Each paper states who did what. / 一人の著者と、役割を分けた複数の AI で進めています。問いと採否と責任は著者にあり、AI は著者ではありません。分担は、それぞれの論文に書いてあります。

## Earlier state / 以前の状態

The front page of 21 November 2026, written before the papers above, is kept as [README_2026-11-21.md](README_2026-11-21.md). Statements there such as "OPEN" describe that date. / 上の論文より前の、2026-11-21 の表紙を残してあります。そこにある「未了」は、その日の状態です。

*Last updated / 最終更新：2026-12-30*
