# Judge の実行承認：命題 A の小規模試験（pilot v6、中心を U だけで判定）

2026-12-25 ｜ Judge：古田勝士 ｜ 記録：Claude（監査）

Judge は、監査 `bccf1c7fe3dd88a6c678480e0d8088fa642c97f4` の後、選択肢「一回流す」を選んだ。

- 束：`2c1132705a80622189e5e3e56893c6a4b87b31b3` の `evidence/astra/2026-12-25/PROPOSITION_A_PILOT_V6/`
- `FROZEN.sha256` の SHA-256：`a2a2e5be4034367d96eed5a11630ea89ed91ee6039ef7eda7fa41f133808cdf2`
- 承認する実行：研究 PC で `campaign.py` を一回。23 形（92 親）、直列、一形 480 CPU 秒・経過 1,200 秒、全体 4 CPU 時間・6 時間、4 GiB
- 承認しないこと：再測、再開、上限・標本の変更、中心の全 64 形や全 1,024 親の本計算、層 I
