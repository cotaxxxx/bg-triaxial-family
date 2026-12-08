# Judge 承認：形の二方向の包み方の新しい核で E1〜E3 を研究 PC で流す（2026-12-08）

記録：Claude（通常監査）。Judge（古田勝士）が承認した。根拠は chat の差分監査 `1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81`（PASS、条件 1 つ）。

**この記録を加えた commit が、E1〜E3 の実行承認の ID（`SHAPE_E123_APPROVAL`）である。** E4 の実行は含まない。

## 1. 承認する範囲

- 束：Astra の commit `d0fe2b85ee229d3901efc57a694f52ccba3f5e3c`（枝 `codex/equator-shape-st-implementation-20261208`）の `evidence/astra/2026-12-08/EQUATOR_SHAPE_ST_IMPLEMENTATION_20261208.tar.gz`（SHA-256 `2b5a880dc5769f4efafc9c801ba1c1b7adbd8569ba6ecdc74ac7d12a7c7ee016`）。
- 手順：束の `README_PC.md` §1〜§2 のとおり、一回だけ流す。
- 監査の条件：同じ機会に、chat の検算 `evidence/chat/2026-12-08/chat_checks/curvature_consistency.py`（この枝）を流す。

## 2. Dig への実行指示

研究 PC の電源を入れたあと、ほかの計算と重ねずに次を行う。

1. 新しい空のディレクトリに束を取り出し、アーカイブの SHA-256 を照合して展開する。
2. 束の中で：
   ```bash
   sha256sum -c MANIFEST.sha256
   python3 -B src/run_e4.py --check-inputs
   bash build.sh
   ```
   `build.sh` が止まったら（MPFR・GMP の開発用パッケージがない等）、ログを保存して停止し、報告する。パッケージの導入は Judge の判断を待つ。
3. E1〜E3（`README_PC.md` §2、6 並列、6,000 秒で TERM、さらに 30 秒で KILL）：
   ```bash
   export SHAPE_BUNDLE_AUDIT=1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81
   export SHAPE_E123_APPROVAL=<この承認記録を加えた commit の 40 桁>
   export SHAPE_REFERENCE_REGISTRATION=4eee810fa18cd38da054b7affa46c6be0d9c5ba7
   timeout --verbose --signal=TERM --kill-after=30s 6000s \
     python3 -B src/run_intervals.py --workers 6 \
     --bundle-audit "$SHAPE_BUNDLE_AUDIT" \
     --judge-execution-approval "$SHAPE_E123_APPROVAL" \
     --reference-registration "$SHAPE_REFERENCE_REGISTRATION" \
     > E1_E3_RUN.log 2>&1
   ```
4. E1〜E3 が終わってから、曲率の突き合わせ（数分の見込み）：
   ```bash
   python3 -I <この枝から取った>/curvature_consistency.py build/kernel 8 > CURVATURE_CONSISTENCY.log 2>&1
   ```
   スクリプトの SHA-256 を記録する。結果の判定は chat が行う。
5. 結果を `evidence/dig/2026-12-08/SHAPE_ST_E1_E3_PC_RESULT/` に登録する。中身は、`build/` の記録、`E1_E3_RUN.log`、結果ディレクトリ全体、`CURVATURE_CONSISTENCY.log`、開始・終了時刻、終了コード、SHA-256 の一覧。

## 3. してはいけないこと

- E4、bench、参照の再実行、二回目の実行。
- 失敗や未完のあとに、設定を変えて流し直すこと（PARTIAL として保全し、報告する）。
- 束・計画・スクリプトの変更。

## 4. その後

1. chat が E1〜E3 の結果と曲率の突き合わせを監査する。
2. Judge が E4 の八組の測定を承認するかどうかを決める。
