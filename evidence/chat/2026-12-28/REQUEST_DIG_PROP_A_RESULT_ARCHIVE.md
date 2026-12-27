# 依頼（Dig）：命題 A の結果の登録と、Zenodo 用ファイルの用意

2026-12-28 ｜ 計算はしない。コピー、照合、登録だけ

命題 A の本計算の結果 ZIP（123,407,933 bytes）は、GitHub の一件 100 MB の上限を超えるため未登録で、原本は研究 PC にしかない。第3論文の公開の前に登録する。

1. 原本 `PROP_A_MAIN_RUN_result.zip` の SHA-256 が `6b4d95f518103559176589f455c4515b5fd26a1309f8f9178bfa2d2a6794510e` であることを確かめる。違えば止めて報告する。
2. `split -b 90000000 -d` で二つに分け（`PROP_A_MAIN_RUN_result.zip.00`、`.01`）、`cat` でつなぎ直したものの SHA-256 が 1 と同じことを確かめる。原本は変えない。
3. 枝 `evidence/dig/proposition-a-main-20261228` に、`evidence/dig/2026-12-28/PROPOSITION_A_MAIN_RUN/` として、二つの断片と `SHA256SUMS.txt`（原本と断片の計三行）を push する。
4. 研究 PC の一つのフォルダに、Zenodo に載せる原本を集める（コピー）：命題 A の ZIP、命題 P の `PROP_P_MAIN_RUN_R2_result.zip`、命題 I の `PROP_I_MAIN_result_001.zip`〜`004.zip`。登録済みの SHA-256 と照合する（P は `72b2c72330f0d5c54787e9dc2637e65af3382c328008702e31f6f746d60e59e1`、I は `d582c63` の `ZIP_SHA256SUMS.txt`）。
5. 次の commit に tag を付けて push する（作業の枝が消えても論文の引用先が残るように。監査の担当の環境からは tag の push が 403 で断られたため）。

| tag | commit |
|---|---|
| `paper3/A-bundle` | `197bd7d34b270e788cf435500c47fe96e0112f7d` |
| `paper3/A-assembly` | `2f0246034374762ecd53001f353c6d2cd5135745` |
| `paper3/P-withdrawn-bundle` | `1ff8188665ec28726867d11cde0eb5bd236d8114` |
| `paper3/P-withdrawn-result` | `31d73ca848c802a96124757c9cf2ff2c6ec8ce74` |
| `paper3/P-result` | `fc953e818ba76d7f4428fc5301209f77964109b2` |
| `paper3/theorem1-assembly` | `1e6a6fae8b4a76c3a1854bb13392cef487c3e6e5` |
| `paper3/I-bounds-review` | `8c4bad61b1b700c0abb6f95114ced9c95fd66875` |
| `paper3/I-bundle` | `ce852635fb59a682ed1743e46c9300e8e4318124` |
| `paper3/I-result` | `d582c638bf84647483cbf5af434dfdfa85c01385` |
| `paper3/theorem2-assembly` | `e875bb7911f446f1b4be958db47569c25cf51608` |
| `paper3/A-result` | 手順 3 の commit |

6. commit の 40 桁、照合の結果、付けた tag、フォルダの場所を報告する。

main、STATE、`evidence/triaxial-chat` には push しない。原本を消さない。
