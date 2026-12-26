# 監査と実行承認：命題 I、段 3（d7d0fd6）

2026-12-27 ｜ Judge：古田勝士 ｜ 文：Claude（監査） ｜ 宛先：Dig ｜ `DIAGNOSTIC_ONLY`

APPROVE PROPOSITION_I_STAGE_3 ONCE
BUNDLE d7d0fd67c8c517e18533ff83202c2e3a005027a0
FROZEN 671ebd1b2c1dfba6e02fe1cdc73b51a74f6ad9131a66fcfdfcd87877a2f1d6c2
CPU_SECONDS 10800
STAGE2 PASS

## 承認の範囲

- 研究 PC で段 3 を一回だけ流す。一プロセス、上限 10,800 CPU 秒。段 4、5 は含まない。束は変えない。再開はない。
- Python 3.11.16、python-flint 0.9.0、NumPy、gcc 13 以上、objdump 2.40 以上を使う。
- 本番の前に、同じ Python で次を確かめる。どれかが不合格なら本番に進まず、報告する。
  1. `python3 -B -c 'import flint,numpy,sys; print(sys.version,flint.__version__,numpy.__version__)'`
  2. `tests.py` と `build.py`（出力は束の外の新しい場所）
- NumPy がない場合は、同じ仮想環境に NumPy 2.3.5 だけを入れてよい。python-flint の版が 0.9.0 のままであることを確かめる。
- 途中で止まったら、流し直さず、出力をそのまま残して報告する。
- 終わり方は二つある。終了コード 0 は PASS。終了コード 2 は、計算は終わったが ε が選べず Judge に戻す場合（RETURN_JUDGE）で、故障ではない。どちらも出力の全体を登録する。

監査：`evidence/chat/2026-12-27/CHAT_AUDIT_PROPOSITION_I_STAGES_3_5_BUNDLE_d7d0fd6.md`（PASS）。
