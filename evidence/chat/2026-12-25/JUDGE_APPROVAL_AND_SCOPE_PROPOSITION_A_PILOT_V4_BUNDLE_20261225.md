# Judge の承認と範囲：命題 A pilot v4 の束の作成

2026-12-25 ｜ Judge：古田勝士 ｜ 記録：chat（監査）

**裁定**：設計稿 `27e9392ebcee4d80f70731ec3bde06d393456b93` の査読 PASS（`56545f4dd9d1b2001e50ce2d1f4802eb4daabbd0`）を受け、選択肢「条件つきで束を作る」を選んだ。作るのは Astra。

## 承認したこと

- 設計稿どおりの v4 の束の実装、固定、開発用の試験
- 査読文 `CHAT_REFEREE_PROPOSITION_A_PILOT_V4_DESIGN_27e9392.md` の「束に入れる条件」1〜4 を満たすこと
- 開発用の箱は、評価の前に登録して commit する。再試験 16 親、新規 48 親、弧の追加診断の親と重ねない。失敗も含めて全部残す

## まだ承認していないこと

登録済みの標本の評価、研究 PC での実行、全 1,024 親の本計算、層 I への移植。設計の数値（上限、関門、標本の規則）を変えるときは、作業を止めて Judge に戻す。

## 置き場所

枝 `codex/proposition-a-pilot-v4-20261225`（`27e9392` から切る）、`evidence/astra/2026-12-25/PROPOSITION_A_PILOT_V4/`。main とほかの枝に触れない。force-push をしない。`chat_checks`、Reader、GE の部品は開かない。

次の順：束の監査 → Judge の実行の判断 → Dig が研究 PC で流す → 結果の監査。
