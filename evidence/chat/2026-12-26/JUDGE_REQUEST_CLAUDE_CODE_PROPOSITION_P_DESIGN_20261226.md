# 依頼：命題 P の設計稿を、もう一つの案として書く（計算なし）

2026-12-26 ｜ Judge：古田勝士 ｜ 文：Claude（監査） ｜ 宛先：Claude Code ｜ `DIAGNOSTIC_ONLY`

Judge は、点の値を主にする設計稿を **Astra と Claude Code の両方に**頼むことを選んだ。互いに見ずに書き、監査が二つを比べる。

## 役

- Claude Code は、**設計案だけ**を書く。実装、測定、束づくりはしない。
- 実装は、これまでどおり Astra がする。監査の Claude と Claude Code は同じ系統のモデルなので、作る側を兼ねると、確かめる側の独立が弱くなるためである。
- 二つの案の比較では、監査は Claude Code の案を有利に扱わない。どちらを採るかは Judge が決める。

## 書くこと

項目は、Astra への依頼 `f6ed9c9` の `JUDGE_RULING_AND_REQUEST_PROPOSITION_P_POINT_VALUE_DESIGN_20261226.md` の「書くこと」1〜9 と同じ。長さも同じで 250 行まで。

## 読んでよいもの（枝 `evidence/triaxial-chat` と、挙げた commit）

- 命題と規則、導出：`24f045c` の `evidence/astra/2026-12-26/PROPOSITION_P_PLAN/PLAN.md`
- 核と開発記録：`7ad79c7` の `PROPOSITION_P_PILOT_V2/`、`5337e58` の `PROPOSITION_P_PILOT_V3/`
- 命題 A の v6：設計 `edebd9b`、束 `2c11327`
- 監査文：`d2ca8c9`、`cd89ce8`

## 見ないもの

- **Astra の新しい設計稿**（この依頼の後に出るもの）。見えてしまったら、そう報告する。
- `chat_checks`、Reader、GE の部品、監査の試し計算の値。
- 登録した 12 点と 12 親の計算。

## 置き場所

- 新しい枝 `claude-code/proposition-p-design-20261226`、フォルダ `evidence/claude-code/2026-12-26/PROPOSITION_P_POINT_VALUE_DESIGN/DESIGN.md`。
- main、STATE、`evidence/triaxial-chat`、Astra の枝には push しない。force-push はしない。

## 報告

commit、文書の SHA-256、選んだ方式の一文、全体の費用の見積もり、いちばん不確かな所。
