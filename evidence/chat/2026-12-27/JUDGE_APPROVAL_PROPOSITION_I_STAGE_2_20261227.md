# 監査と実行承認：命題 I、段 2（07a5682）

2026-12-27 ｜ Judge：古田勝士 ｜ 文：Claude（監査） ｜ 宛先：Dig ｜ `DIAGNOSTIC_ONLY`

APPROVE PROPOSITION_I_STAGE_2 ONCE
BUNDLE 07a56823709589407c418a939e8a8829c9531a82
FROZEN e36506e7487db299bf51c56fa0930bcb2a75f34c001542ec7d8a2c5b032b355c
CPU_SECONDS 17100

## 承認の範囲

- 研究 PC で一回だけ。一プロセス、上限 17,100 CPU 秒。束の変更はしない。再開はない。
- 命題 P の本計算に使った Python 環境（3.11.16、python-flint 0.9.0）を使ってよい。
- gcc 13 以上と objdump 2.40 以上が要る。無ければ、入れずに止めて報告する。
- 本番の前に、同じ環境で `coefficients.py`、`rejection.py`、`build.py` を流す。どれかが不合格なら本番に進まない。
- 途中で止まったら、流し直さず、出力をそのまま残して報告する。
- 正常に終わったときの状態は PENDING_EXTERNAL_REPRO である。別の機械での照合（peer.py）は、この承認に入らない。

監査：`evidence/chat/2026-12-26/CHAT_AUDIT_PROPOSITION_I_STAGE_2_BUNDLE_07a5682.md`（PASS）。
