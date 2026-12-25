# Judge の実行承認：命題 A の本計算（全 1,024 親）

2026-12-25 ｜ Judge：古田勝士 ｜ 記録：Claude（監査）

Judge は、監査 `67bbe8fccf64e79722e2b2c763a53a1e2adb1f9c` の後、選択肢「今夜流す」を選んだ。

- 束：`197bd7d34b270e788cf435500c47fe96e0112f7d` の `evidence/astra/2026-12-25/PROPOSITION_A_MAIN_RUN/`
- `FROZEN.sha256` の SHA-256：`8742d7c82ca8e2ae151fa270dfa070f92843d135371ac8e8b3c5d290e8a17032`
- 承認する実行：研究 PC で `main_run.py` を一回、続けて `verify.py` を一回。中心 64 形、中間 512 親、極 256 親、直列。中心は一形 1,200 CPU 秒・経過 3,000 秒、中間と極は一親 300 CPU 秒・経過 750 秒、全体 96 CPU 時間・経過 240 時間、4 GiB
- 承認しないこと：再開、再測、上限・規則・対象の変更、閉じない親の救済、層 I
