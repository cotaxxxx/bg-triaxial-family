# 監査と実行承認：命題 P、本計算 R2（bf5465b）

2026-12-26 ｜ Judge：古田勝士 ｜ 文：Claude（監査） ｜ 宛先：Dig ｜ `DIAGNOSTIC_ONLY`

APPROVE PROPOSITION_P_MAIN_RUN_R2 ONCE
BUNDLE bf5465bda92531783d5f5198f34f207bd854845b
FROZEN ee22055c2e8349f9c6c5c06452153bbc29300460c8229376f507154c48f5b3be

## 承認の範囲

- 研究 PC で一回だけ。並列 12、上限 150 CPU 時間。束の変更はしない。
- 前回の計算用に作った専用の Python 環境（3.11.16、NumPy 2.3.5、python-flint 0.9.0）を使ってよい。無ければ束の外に新しく作る。ほかの環境は変えない。
- 本番の前に、同じ環境で `tests.py` を流す。不合格なら本番に進まない。
- 出力先は新しい場所。前回の出力、台帳、印は使わず、消さない。`--resume` なしで始める。
- **再開**は、停電（`--resume power`）か、外からの終了（`--resume termination`）で途切れたときだけ。同じ場所、同じ引数で行う。失敗（failed）、Judge への差し戻し（return）、完了（finished）の後は再開しない。迷うときは何もせず報告する。
- 終わったら `audit.py` を一回流し、出力を残す。
- 未決（UNRESOLVED）で終わっても、割り直しや次数の変更はしない。

監査：`CHAT_AUDIT_PROPOSITION_P_MAIN_BUNDLE_R2_bf5465b.md`（PASS）。
