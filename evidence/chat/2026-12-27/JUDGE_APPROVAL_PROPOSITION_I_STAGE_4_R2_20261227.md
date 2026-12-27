# 監査と実行承認：命題 I、段 4 の二回目（493052b）

2026-12-27 ｜ Judge：古田勝士 ｜ 文：Claude（監査） ｜ 宛先：Dig ｜ `DIAGNOSTIC_ONLY`

APPROVE PROPOSITION_I_STAGE_4 ONCE
BUNDLE 493052be81cde4deb06ea3e65aefe5d735277a09
FROZEN 549e9230aeeee153ab38efc23f349d2ebfd04560ce28480179aab8e2fe3813d7
CPU_SECONDS 36000
EPS_DENOM 16
PREVIOUS_RESULT 2bf553d439c4aeffb9081cd41f8f6f87b2c02ac43bff69505446345ebb5b0066

## 承認の範囲

- 一回目（承認 `97554a5`、結果 `b87659f`）は、計算を始める前に止まった。その承認は使わない。Judge は、直した束が監査に合格したら段 4 を改めて流すことを、前もって承認している（裁定 `6656439`）。
- 研究 PC で段 4 を一回だけ流す。一プロセス、上限 36,000 CPU 秒。段 5 は含まない。束は変えない。再開はない。
- 段 3 と同じ Python 環境を使い、段 3 の出力（`/home/daybreak/prop_i_stage3_P2f1yy/out`）を変えずに前段として渡す。
- 途中で止まったら、流し直さず、出力をそのまま残して報告する。

段 5 は、段 4 が PASS し監査も PASS なら、改めて Judge に聞かずに承認文を登録してよい（Judge の事前の判断）。この文書では段 5 を起動できない。

監査：`evidence/chat/2026-12-27/CHAT_AUDIT_PROPOSITION_I_STAGES_3_5_BUNDLE_493052b.md`（PASS）。
