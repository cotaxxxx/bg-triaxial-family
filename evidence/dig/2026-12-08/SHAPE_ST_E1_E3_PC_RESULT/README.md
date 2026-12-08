# SHAPE s,t E1–E3 研究 PC 結果（2026-12-08）

**実行状態：COMPLETED_PENDING_CHAT。数学的な合否は chat の監査待ち。**

登録時のファイル・識別情報照合：VERIFIED。

Judge 承認 §2 に基づき、一回だけ実行した原本を登録する。E4、bench、参照再生成、再実行、追加の数学検算、--aggregate は実施していない。

## 固定した対象

- 実行承認：`c01e681a93661fd713161e408bb6625cb15b6932`
- 指定束：`d0fe2b85ee229d3901efc57a694f52ccba3f5e3c`
- 束 SHA-256：`2b5a880dc5769f4efafc9c801ba1c1b7adbd8569ba6ecdc74ac7d12a7c7ee016`
- chat 差分監査：`1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81`
- E2 参照原本：`4eee810fa18cd38da054b7affa46c6be0d9c5ba7` の `evidence/dig/2026-11-25/E2_REFERENCE_PC/`。
- 曲率 checker は承認 commit の `evidence/chat/2026-12-08/chat_checks/curvature_consistency.py` を無変更で使用。
- checker SHA-256：`fcef6ee285fc0d3d3dd8b06940af7df2cb315145b698fae33266637c097c0c35`
- 実行 kernel SHA-256：`4cd75778758f467398fd33181b3b40b10e48a60b447c5e81ef633598d710048b`

## 実行記録

- 開始（日本時間）：2026-12-08T18:21:11.730082+09:00
- 終了（日本時間）：2026-12-08T18:39:05.583847+09:00
- 操作の開始から終了までの壁時計秒：1073.8536584119997
- E1–E3 は 6 並列、6000 秒で TERM、その30秒後に KILL。角度段階は128／512／2048。
- E1–E3 が正常終了した場合だけ、指定 checker を8並列で実行した。
- build の記録中の固定文字列 `workers=8` は束に含まれる既存表示。E1–E3 の実行は argv と identity のとおり6並列である。
- E2 は登録済み176原本（88組×2精度）と関連4ファイルのハッシュを照合し、読み取り専用で保管した。値を見て入力・判定・予算を変更していない。原本との数値比較は chat が行う。

| 段階 | 終了コード | 壁時計秒 | 子CPU秒 |
|---|---:|---:|---:|
| MANIFEST | 0 | 0.007808230000023286 | 0.002382000000000002 |
| CHECK_INPUTS | 0 | 0.07767072999990887 | 0.07268 |
| BUILD | 0 | 0.9035815500000126 | 0.8505710000000001 |
| E1_E3 | 0 | 992.620260266 | 5921.440084999999 |
| CURVATURE_CONSISTENCY | 0 | 80.24364695099985 | 567.6305659999997 |

### E1–E3 ランナーの記録

```json
{
  "E2_reference_comparison": "NOT_PERFORMED: chat checks registered originals read-only",
  "E3_comparison": "NOT_PERFORMED: chat performs the fixed 92 intersections",
  "completed_integrals": 431,
  "enclosed_cases": 114,
  "execution": {
    "child_cpu_seconds": 5920.321599,
    "equivalent_seconds": null,
    "equivalent_seconds_status": "NOT_APPLICABLE: E1--E3 use operator wall-clock timeout",
    "finished_at": "2026-12-08T09:37:45.089339+00:00",
    "runner_cpu_seconds": 0.819278243,
    "stop_requested": false,
    "wall_seconds": 992.313328084
  },
  "generated_at": "2026-12-08T09:37:45.252457+00:00",
  "kernel_sha256": "4cd75778758f467398fd33181b3b40b10e48a60b447c5e81ef633598d710048b",
  "planned_cases": 114,
  "planned_integrals": 431,
  "status": "INTERVALS_COMPLETE_PENDING_CHAT"
}
```

### 曲率の突き合わせ

SUMMARY: (R) FAIL 0 / 8, (D) FLAG 0 / 8  [DIAGNOSTIC_ONLY]

この checker の出力は DIAGNOSTIC_ONLY / NOT_EVIDENCE であり、ここでは数学的な採否を行わない。

## 原本と照合

- `build/` と `results/` は全ファイルをコピーし、元ファイルとの SHA-256 一致を確認した。空の stderr、途中状態、内側の結果マニフェストも保存した。
- `E1_E3_RUN.log`、`CURVATURE_CONSISTENCY.log`、`BUILD.log` と準備・操作記録を含む。
- `OPERATOR_RESULT.json` に各コマンド・cwd・PID・開始終了時刻・終了コード・CPU秒と壁時計秒を記録している。
- `provenance/` に元の束、承認文書、無変更の checker、運用ラッパー、束と参照のマニフェストを含む。
- `RAW_COPY_INVENTORY.json` は各原本の取得元・バイト数・SHA-256、`POSTRUN_IDENTITY_CHECKS.json` は識別情報の照合記録。
- 登録ルートの `RESULT_SHA256SUMS.txt` はそれ自身を除く登録ファイルをすべて列挙する。内側のマニフェストは変更していない。

登録ルートでのバイト照合：

```bash
sha256sum -c RESULT_SHA256SUMS.txt
```

この照合はファイルの同一性だけを確認する。計算や曲率検算の再起動は不要である。
