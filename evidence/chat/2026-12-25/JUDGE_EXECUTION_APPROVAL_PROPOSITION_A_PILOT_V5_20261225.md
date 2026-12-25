# Judge の実行承認：命題 A の小規模試験（pilot v5、中心のみ）

2026-12-25 ｜ Judge：古田勝士 ｜ 記録：chat（監査）

Judge は、監査 `22cc300bc9b4f83a050a2792de2cbfa670ae44b7` の後、選択肢「流す＋三親の直しを依頼」を選んだ。

- 束：`f0eadcc4218efeac39ddac239276429fe732d8f3` の `evidence/astra/2026-12-25/PROPOSITION_A_PILOT_V5/`
- `FROZEN.sha256` の SHA-256：`1d0b5e7e299263058963b842d5e71beab0be3e567eb4e27c3b1706b2cd2c5cf1`
- 承認する実行：研究 PC で `campaign.py` を一回。34 親（再試験 15、新規 16、弧の追加 3）、直列、1 親 120 CPU 秒・300 秒、全体 4 CPU 時間・6 時間、4 GiB
- 承認しないこと：再測、再開、上限・関門・標本の変更、全 1,024 親の本計算、層 I

直しの依頼は `JUDGE_RULING_AND_REQUEST_THREE_PARENTS_ORDER_20261225.md`。今回の実行には影響しない。
