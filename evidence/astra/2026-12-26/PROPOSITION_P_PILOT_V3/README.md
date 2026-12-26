# 命題 P　小試験専用束 V3

DIAGNOSTIC_ONLY ｜ 2026-12-26 ｜ 作成裁定 baf28babee12d3b10d635490b9ea38e9c46d9b6f ｜ **実行未承認**

[PLAN.md](PLAN.md) は 24f045c の原文。改訂事項を [POLICY.md](POLICY.md) に固定し、数式と成分別の保証を [PROOF.md](PROOF.md) に記した。登録標本の評価、研究 PC での作業、本計算の準備はしていない。初回以降の救済試行も行わない。

## 監査用の対応表

|条件|実装・判断|
|---|---|
|1|ledger.tasks, assemble。正の w 下端では原始関数で消去。それ以外は各1片で中点と積分後の一階微分を使用。C1 の各成分も同様。PROOF §1|
|2|check.quantities, assess。深さ0から C、4から R、8から C+R,C−R を順次追加。単独で閉じたら後段を呼ばない|
|3|ledger.ROWS, jobs が両扇形を交互に生成。check.points, parents, verdict が 改訂した予算・葉・合否と §10 の警告を適用。η・親・深さ・箱数は不変|
|4|src/p.cpp と PROOF §§2–4。回転、混合、R、物理・補助微分、結合ごとに両方向を認定。失敗時は角二分と実角退避|
|5|pilot.phase が各段の台帳を閉じて読み直す。第一段の全点合格かつ再検査後も時間内の場合のみ、独立の第二段を開始。引渡しは判定のみ|
|6|check.py と ledger.py は標準ライブラリのみ。実行側と台帳規約を共有する。積分核の import、再求積はない|
|7|FROZEN.sha256 は自分自身を除く配布全ファイル。pilot.authorize が承認 commit、束 HEAD と全ファイル、外部から与えた目録ハッシュを照合。Git 共通ディレクトリに排他記録を作る|

## 実行を別途承認する場合だけ

Linux、Python 3.11 以上、64ビットの long、C++17、MPFR 4.2 以上・GMP/GMPXX の開発環境。NumPy と mpmath は開発比較だけに使用。実行用の束には生成バイナリを持ち込まない。直列。研究 PC のプロセス群の上限を 4 GiB とし、内部でもアドレス空間を制限する。
実行承認は origin/evidence/triaxial-chat にある裁定の commit とファイルで確認する。将来の具体的な承認を束に埋め込めないため、承認ファイルに次の照合用3行を置く形式とした。山括弧を含め実値に置換し、それぞれ行頭から単独で記載する。

```text
APPROVE PROPOSITION_P_PILOT_V3 ONCE
BUNDLE <監査した束の40桁commit>
FROZEN <監査したFROZEN.sha256の64桁SHA-256>
```

Dig は取得元と承認本文を確認し、裁定と作成依頼の祖先関係を辿れる Git 履歴、最新の上記 remote-tracking ref、監査済み commit の未ビルドの作業木を使う。RULING は承認 commit 内の evidence/chat/日付/ファイル名.md。OUT は存在しない束外の絶対パス。APPROVAL も40桁。配布 ZIP 単独では実行不可。
次のコマンドは将来の承認後に束ディレクトリで一回だけ使う。既定のビルドは sh build.sh。必要な場合だけ CXX, CPPFLAGS, LDFLAGS, MPFR_LINK で環境を指定する。

```sh
python3 -B pilot.py --approval "$APPROVAL" --ruling "$RULING" --bundle "$BUNDLE" --frozen "$FROZEN" --out "$OUT"
python3 -B check.py "$OUT"
```

承認照合後、ビルド前に共通 Git ディレクトリの PILOT-P-束commit を排他作成する。中断しても再開・再実行しない。別クローン間の一回性は Dig の管理に依存する。失敗時は出力を保全して Judge に戻す。検査器は台帳整合の確認用。承認文の真正性や時計、保存された求積自体の独立検証は担わない。

## 台帳

identity.json と承認文、バイナリ、phase1.jsonl、gate.json、進行時のみ phase2.jsonl、result.json を保存する。STOP.json 又は終票欠落時は未完。検査器の正常終了は試験の合格を意味しない。
各時計は Python と終了した子の CPU 合計、単調経過時刻の順、単位 ns。段の attempt から receipt までに起動と区間合成を含める。核の CPU 時計、予備のプロファイルタイマー、経過監視を併用。停止検知・回収の遅れがあっても時間切れの値は一切採用しない。各段の準備、票の再検査とハッシュ照合を含めた判定時刻は checked。終了後の再読は追加の整合検査。
各 raw は一つの角積分の節点和、二方向の面積加重上界、退避寄与、パネル数。検査器はこれを入力に角誤差から合成し直す。箱と子の共有端点、選択親と点の対応、扇形の向き、継承、時間切れ、打切り後の残範囲、全不等式と判定を逐次再生する。全1,920親は扱わない。
第一段は q=14,16 の両方を各量で試す。全点で両量に完了票があり、交差後の全幅 C≤1/64、R≤1/16 が必要。第二段の NEXT_DESIGN は §8.6 の次段設計の条件だけを指す。REVIEW_FORMULA は非正値警告または狭い未決、REVIEW_COST_OR_WIDTH はそれ以外の不足。反例存在を認定するソルバーは持たない。区間がゼロを含むだけでは同時零としない。

## 開発結果

[開発記録](dev/REPORT.md) に全対象と失敗を含めて記載。厳しい点は混合差商の補助積分と角楕円の上界である。開発結果だけからは標本での合格を予測できない。今回の束で P を証明したとは主張しない。
