# SHAPE s,t E4 研究PC結果（2026-12-08）

**DIAGNOSTIC_ONLY。数学的な採否は chat の監査と Judge の判断に委ねる。**

- 操作の状態（原記録）：`PARTIAL`。
- 原本登録の照合：`PASS_WITH_NOT_GENERATED`。計算の状態と区別する。
- 停止理由（原文）：Stop: BENCH_CAPTURE exited 1

## 固定した対象

- 束：`d0fe2b85ee229d3901efc57a694f52ccba3f5e3c`。
- 束archive SHA-256：`2b5a880dc5769f4efafc9c801ba1c1b7adbd8569ba6ecdc74ac7d12a7c7ee016`。
- E4承認：`7831894a6afeb052c4c9a111c85d7b6858011687`。
- 前段①の結果登録：`5ea35bb34e65878737ed0063ea13e6051066d204`。
- 他の監査・承認IDは `RUN_IDENTITY.json` と無変更の `OPERATOR_RESULT.json` に記録した。

## 実行記録

- 開始（日本時間）：2026-12-08T19:44:35.618828+09:00
- 終了（日本時間）：2026-12-08T19:44:36.632373+09:00
- 操作全体の壁時計秒：1.0134147920007308
- E4 主実行の起動：`False`。

| 段階 | 状態 | 終了コード | 壁時計秒 | 子CPU秒 |
|---|---|---:|---:|---:|
| MANIFEST | FINISHED | 0 | 0.0025905270003931946 | 0.0023809999999999994 |
| CHECK_INPUTS | FINISHED | 0 | 0.07283565900070244 | 0.073844 |
| BUILD | FINISHED | 0 | 0.8472165499997573 | 0.851567 |
| BENCH_CAPTURE | FINISHED | 1 | 0.08979465199990955 | 0.16180999999999993 |
| BENCH_RECEIPT | NOT_RUN | 未記録 | 0 | 0 |
| BENCH_BUDGET | NOT_RUN | 未記録 | 0 | 0 |
| E4_RUN | NOT_RUN | 未記録 | 0 | 0 |
| E4_CHECK | NOT_RUN | 未記録 | 0 | 0 |
| E4_RESULT_HASH_CHECK | NOT_RUN | 未記録 | 0 | 0 |

入力、回数、八組、予算、分割、精度、合否基準を変更して流し直すことはしていない。E4の予算は承認された bench 較正とランナーの内部時計による。①の3時間・8GB制限やE1–E3の6000秒制限は加えていない。

## E4のケース状態（operatorの記録）

ケース状態は未記録。E4の結果が生成されていない場合も、先行段階の原本と停止理由を保全した。

COVERED、BUDGET、UNRESOLVED、NONPOSITIVE、INCONSISTENT、PARTIALを別の状態として保存する。終了コード0や登録照合のPASSを数学的な合格へ読み替えない。

## 保存内容と登録確認

- `build/`、`bench/`、存在する `e4_output/` の全ファイル、空のログ、途中状態、未実行を示す記録を保存した。benchの8本のログ・capture・receipt・BUDGETは、存在するものを保存し、未生成のものは補わない。
- 元のマニフェストは変更していない。`INPUT_IDENTITY.json` の準備時のフラグも変更せず、実行状態は操作記録で区別する。
- 承認文書、固定参照の原記録、元の束archive、運用ラッパー、receipt作成器、登録スクリプトは `provenance/` に保存した。
- 全PIDの終了、記録されたprocess groupと作業先に属するプロセスの不在を読み取り専用で確認した。停止のためのシグナルは登録処理から送っていない。
- 登録処理の子コマンドは既存マニフェストへの `sha256sum -c` だけ。核、bench、E4、台帳の数学検算、Gitは起動していない。
- 未生成件数：4。照合失敗件数：0。
- 個別のパス・バイト数・SHAは `RAW_COPY_INVENTORY.json`、照合の成否は `POSTRUN_IDENTITY_CHECKS.json` を参照。

## 原本の照合と復元

```bash
set -e
sha256sum -c RESULT_SHA256SUMS.txt
if [ -f e4_output/RESULT_SHA256SUMS.txt ]; then
  (cd e4_output && sha256sum -c RESULT_SHA256SUMS.txt)
fi
```

今回の保存原本は通常ファイルとして登録した。archiveは不要だった。

復元とバイト照合のために科学計算を再起動する必要はない。
