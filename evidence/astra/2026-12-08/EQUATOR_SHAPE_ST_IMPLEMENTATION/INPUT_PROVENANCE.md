# 入力と資料の同一性

2026-12-08 JST · DIAGNOSTIC_ONLY。詳細な原本パスと Git blob は `SOURCE_PROVENANCE.json`、実行対象の新しいソースの SHA-256 は `SOURCE_LOCK.json` に固定する。

| 入力・資料 | 原本・扱い |
|---|---|
| E1、72 点、Haa 8 ID、接触 8 点・4 箱 | 指定された現行計画と、承認 commit `ededccd1fdffe66c92aaf1215278e0e27822d26b` にある Astra の `src/samples.py`。有理入力と順序を維持 |
| `inputs/E3_BOXES_PUBLIC.jsonl` | `c157cc661dab02ddd2b8936868f9ecad74a9e25f` の `evidence/chat/2026-11-22/E3_INPUT_EQUATOR/E3_BOXES_PUBLIC.jsonl`。公開幾何だけ |
| `inputs/samples_v60.json` | 承認 commit の Astra E4 束にある登録済み入力をバイト列のままコピー。元は `c25ba7bc2b044356896e948f6201f8ade77eb06d` の `calibration/V60/input/unpacked/v60/samples_v60.json` |
| `inputs/E4_CASES.json` | 同じ Astra E4 束の固定八組。元のキー・層・区分・kind・有理端点・順序を維持 |
| `baseline/PLAN_TESTS_EQUATOR.md`, `DERIVATION.md`, `BUILD_EQUATOR.md` | 承認 commit の現行計画・導出・研究 PC 条件の原文 |
| `baseline/DESIGN_SHAPE_ST.md` | 設計 `6526cfd` の原文 |
| `baseline/SCOPE_APPROVAL.md`, `DESIGN_AUDIT.md` | 今回の承認文書と指定された設計監査 `da750f7` |

幾何の固定ハッシュ：

- E3 公開 20 箱：`183bc5412593c223e5b799a8f08b6aec24077e2bbd5860bb02843c2353b04a80`
- V60 入力：`6cd544a58266c61cd9e080bd151622724efcb1d2ef860c03de042568f77a372b`
- 現行計画原文：`7f628c6e83ae68c8067dcd57d70f64ba2e0b7293035ca301c209d50f153a705d`

V60 の原本には末尾改行がないため、それも含めて一致させる。JSON の再整形や有理座標の浮動小数点化は行わない。

E2 の独立参照値は同梱しない。将来 Dig/chat が登録済み原本の commit・各 SHA-256・88 組の ID と入力を読み取り専用で照合する。実装作業で独立参照のソース・枝・値を追加取得していない。E3 の比較端点も同梱せず、区間原本を固定した後の照合を chat に委ねる。

旧核のハッシュや旧監査を新核の同一性・合格として使わない。本束の新核・計画・ランナーは全て新しい `SOURCE_LOCK.json` と `MANIFEST.sha256` によって固定する。
