# 依頼（Dig）：命題 A の結果の登録と、Zenodo 用ファイルの用意

2026-12-28 ｜ 計算はしない。コピー、照合、登録だけ

命題 A の本計算の結果 ZIP（123,407,933 bytes）は、GitHub の一件 100 MB の上限を超えるため未登録で、原本は研究 PC にしかない。第3論文の公開の前に登録する。

1. 原本 `PROP_A_MAIN_RUN_result.zip` の SHA-256 が `6b4d95f518103559176589f455c4515b5fd26a1309f8f9178bfa2d2a6794510e` であることを確かめる。違えば止めて報告する。
2. `split -b 90000000 -d` で二つに分け（`PROP_A_MAIN_RUN_result.zip.00`、`.01`）、`cat` でつなぎ直したものの SHA-256 が 1 と同じことを確かめる。原本は変えない。
3. 枝 `evidence/dig/proposition-a-main-20261228` に、`evidence/dig/2026-12-28/PROPOSITION_A_MAIN_RUN/` として、二つの断片と `SHA256SUMS.txt`（原本と断片の計三行）を push する。
4. 研究 PC の一つのフォルダに、Zenodo に載せる原本を集める（コピー）：命題 A の ZIP、命題 P の `PROP_P_MAIN_RUN_R2_result.zip`、命題 I の `PROP_I_MAIN_result_001.zip`〜`004.zip`。登録済みの SHA-256 と照合する。
5. commit の 40 桁、照合の結果、フォルダの場所を報告する。

main、STATE、`evidence/triaxial-chat` には push しない。原本を消さない。
