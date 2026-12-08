# SHAPE s,t E4 RUN2 研究PC結果（2026-12-08）

**DIAGNOSTIC_ONLY。数学的な採否は chat の監査と Judge の判断に委ねる。**

- 操作の状態（原記録）：`COMPLETED_PENDING_CHAT`。
- 原本登録の照合：`PASS`。計算の状態と区別する。
- 停止理由（原文）：未記録

## 固定した対象

- 束：`d0fe2b85ee229d3901efc57a694f52ccba3f5e3c`。
- 束archive SHA-256：`2b5a880dc5769f4efafc9c801ba1c1b7adbd8569ba6ecdc74ac7d12a7c7ee016`。
- E4承認：`aaa101106737ebf2e178c26aa8ae8f0a1ad4df72`。
- ①の既登録結果：`5ea35bb34e65878737ed0063ea13e6051066d204`。
- 初回E4の停止結果：`2bf05698001fa898182d04f18e8e5077a8d4d345`。元登録は削除・置換していない。
- 今回は新承認による RUN2 の一回。科学的な設定は同じ束で固定する。
- 順序変更の正式裁定：`1c0a3928f80f7961f31a4da6e634a9c792f9979c` の同承認文書§5。実行承認IDは `aaa101106737ebf2e178c26aa8ae8f0a1ad4df72` のまま。
- 他の監査・承認IDは `RUN_IDENTITY.json` と無変更の `OPERATOR_RESULT.json` に記録した。

## 実行の順序

Judgeの順序変更を正式記録した追記§5に従い、実行中の③を完了・登録してからこの RUN2 を一回実施する。同追記が§4を置き換え、同時実行はしない。aaa...の元の承認文書と1c0a...の追記済み文書を両方、無変更で保全し、Git blobで同一性を確認した。
- 直前の③の登録commit（メタデータのみ）：`1ed7e54092e216bac5aac3b65109eed8d2e9c654`。
- 順序の確認記録：`PRECEDING_STAGE_REGISTRATION.json`。③のソース・計算結果はこの登録処理から読み込まない。

## 実行記録

- 開始（日本時間）：2026-12-09T05:52:40.109126+09:00
- 終了（日本時間）：2026-12-09T08:10:39.644747+09:00
- 操作全体の壁時計秒：8279.535503225
- E4 主実行の起動：`True`。

| 段階 | 状態 | 終了コード | 壁時計秒 | 子CPU秒 |
|---|---|---:|---:|---:|
| MANIFEST | FINISHED | 0 | 0.0025406420027138665 | 0.002249000000000002 |
| CHECK_INPUTS | FINISHED | 0 | 0.06856176899600541 | 0.069458 |
| BUILD | FINISHED | 0 | 0.8225779959975625 | 0.8262899999999999 |
| BENCH_CAPTURE | FINISHED | 0 | 27.666680766000354 | 207.170841 |
| BENCH_RECEIPT | FINISHED | 0 | 0.07124622999981511 | 0.050837000000025334 |
| BENCH_BUDGET | FINISHED | 0 | 0.05060628700448433 | 0.05145099999999614 |
| E4_RUN | FINISHED | 0 | 8250.634787515002 | 0.09998100000002408 |
| E4_CHECK | FINISHED | 0 | 0.16271281499939505 | 0.16338400000001174 |
| E4_RESULT_HASH_CHECK | FINISHED | 0 | 0.053945136998663656 | 0.05359199999999387 |

変更した運用手順は bench の起動を11/26の形（GER2引数・cwd・-Iを含む）へ訂正したことと、新しいE4承認IDである。入力、八組、回数予算、分割、深さ、角度段階、精度、合否基準を変更していない。この承認されたRUN2内では追加起動・自動再試行を行わない。E4の予算は承認されたbench較正とランナーの内部時計による。①の3時間・8GB制限やE1–E3の6000秒制限は加えていない。

## E4のケース状態（operatorの記録）

```json
[
  {
    "id": "0,0,27,7,0",
    "status": "BUDGET"
  },
  {
    "id": "1,3,27,7,0",
    "status": "BUDGET"
  },
  {
    "id": "2,5,0,23,0",
    "status": "BUDGET"
  },
  {
    "id": "2,5,27,7,0",
    "status": "BUDGET"
  },
  {
    "id": "3,7,0,23,0",
    "status": "BUDGET"
  },
  {
    "id": "3,7,4,15,0",
    "status": "BUDGET"
  },
  {
    "id": "3,7,10,0,0",
    "status": "BUDGET"
  },
  {
    "id": "3,7,27,7,0",
    "status": "BUDGET"
  }
]
```

COVERED、BUDGET、UNRESOLVED、NONPOSITIVE、INCONSISTENT、PARTIALを別の状態として保存する。終了コード0や登録照合のPASSを数学的な合格へ読み替えない。

## 保存内容と登録確認

- `build/`、`bench/`、存在する `e4_output/` の全ファイル、空のログ、途中状態、未実行を示す記録を保存した。benchの8本のログ・capture・receipt・BUDGETは、存在するものを保存し、未生成のものは補わない。
- 元のマニフェストは変更していない。`INPUT_IDENTITY.json` の準備時のフラグも変更せず、実行状態は操作記録で区別する。
- 承認文書、11/26の固定bench参照11ファイル、元の束archive、運用ラッパー、RUN2のreceipt作成器、登録スクリプトは `provenance/` に保存した。参照への登録時確認はSHA-256だけで、benchを再実行していない。
- 全PIDの終了、記録されたprocess groupと作業先に属するプロセスの不在を読み取り専用で確認した。停止のためのシグナルは登録処理から送っていない。
- 登録処理の子コマンドは既存マニフェストへの `sha256sum -c` だけ。核、bench、E4、台帳の数学検算、Gitは起動していない。
- 未生成件数：0。照合失敗件数：0。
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
