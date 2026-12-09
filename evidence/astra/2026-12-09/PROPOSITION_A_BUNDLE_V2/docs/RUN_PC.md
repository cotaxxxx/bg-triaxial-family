# Dig 用　命題 A の実行手順

束 v2 の実装承認は 1a99f99。二段の入口検査がともに通った後、束と archive の SHA-256 の差分監査を受ける。pilot と production はそれぞれ別の実行承認を要する。以下はその承認で指定されたモードだけに用いる。既存研究結果は読み取り専用にする。

1. 公表された archive の SHA-256 を外部のチェックサムと照合し、新しい空のディレクトリに展開する。PROPOSITION_A_BUNDLE_V2 に移り、`sha256sum --quiet -c MANIFEST.sha256`。Linux、Python 3.10 以上、C++17、標準 MPFR 4.2.x と GMP 開発パッケージが必要。`sh build.sh`、`sh tests/run.sh`。ビルド・合成検査・ハッシュに失敗したら状態を記録して停止。結果ごとに build/compiler.txt、flags.txt、libraries.txt、axis.sha256 と実行ファイルを保全する。
2. bench の原記録は 981adf5 の evidence/dig/2026-11-26/E4_PC_RESULT/E4_RESULT/bench/capture.json。原票の argv 五要素と cwd を inputs/bench-20261126.json に転記した。絶対パスが同じ環境での実コマンドは下記。末尾の GER2 は引数である。

```bash
cd /home/daybreak/v60/V60_PC_BUNDLE
/home/daybreak/v60env/bin/python -I -B /home/daybreak/v60/V60_PC_BUNDLE/v60/bench_v60.py /home/daybreak/v60/V60_PC_BUNDLE/GER2
```

手動で二度実行せず、束のルートから下のラッパーで一度だけ起動する。原票と同じ引数列を作り、V60_PC_BUNDLE を cwd に渡す。パス移設時は Python と bundle の絶対パスだけを置換する。失敗した receipt も保存する。bench は機械情報の記録用で、A の CPU・実時間の上限を再換算しない。A のワーカーは上限4に対して直列1を採用。

```bash
python3 -B bench.py /home/daybreak/v60env/bin/python /home/daybreak/v60/V60_PC_BUNDLE "$PROP_A_BENCH_RECEIPT"
```

3. 費用測定は `pilot`、全親は `production`。承認内容に合うモードの一方だけを指定する。結果の出力先は新規とし、bench receipt・承認 commit は Dig が渡す。全ジョブは親→低位子優先、Gauss 次数 6/10/14/16、最大深さ24、4095物理箱。各親/全体の CPU と経過秒は PLAN §6 と run.MODES の値に固定。campaign が実行と有理検査を同じ総予算で管理する。

```bash
python3 -B campaign.py "$PROP_A_MODE" "$PROP_A_OUTPUT" --execution-approval "$PROP_A_EXECUTION_APPROVAL" --bench-receipt "$PROP_A_BENCH_RECEIPT"
```

4. campaign.json、result の全内容、verification.json がそろった範囲を保全し、欠損を明記する。BUDGET や PARTIAL の自動再開はしない。中断時は最後に完了した stage までの JSONL を保持する。独立の再検査は `python3 -B check.py MODE RESULT NEW_REPORT.json`。結果登録前に RESULT_SHA256SUMS を確認し、別計算の監査者には verification の draw と物理箱、ハッシュを渡す。符号の報告は照合側の固定後。全域成立・採否は Judge の裁定による。
