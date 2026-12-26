# 命題 P 時間測定　DIAGNOSTIC_ONLY

裁定 362441a2f7ae3786fa4b39bbd9b28bba86876d49。例外は測定まで。実行未承認。
[登録](REGISTER.md)・[全区画の形と点数](registry.json)・[順序](plan.py) を参照。配列は A,B,G,F,F′ 順。
6918de297a7d4e33e8b00abe0a299ede3b414025 の PROPOSITION_P_COST_REVISION から
angular.py, other.py, bounds.py, cover.py, cover.json を無変更で同梱。
段1は cover.design の全整数を保存値と照合。新しい上界探索は行わない。
総数 39040,93328,149745,2408,2408。積の切上げ最大 68,75,83,22,22。

## 入力と検査

measure.sample で s と K=st を入力。A/B/F/旧は other.calc、G/F′は angular.integrate。
後者は中央角で元の vectors、両軸寄りでは other.calc 内と同じ一般角の回転を
正規化済み弦と法線に入力するため呼出中だけ vectors に割り当てる。
中央で 1 の sin(2β) を分母に復元。核・小片認定・誤差則は共通。次数 24/20/16/16/16。
旧は16、切れ目は 1/3 と 1/3+1/1024。楕円検査は両方の経路で実行。
各回に verify.py 由来の固定座標のエネルギー勾配を倍精度で独立積分し開区間内を要求。
width は半幅、quad は求積秒、ns は一点の総 CPU ナノ秒。上限は半幅を浮動小数点で
一つ上へ動かして判定。照合は数値診断であり独立した区間証明ではない。
各区画・各回の新旧と切れ目対照の共通部分を検査し、不合格なら進行判定は出さない。

## 開発記録

dev.jsonl は事前登録形のみ。19/19 合格、最大半幅 2.970e−6 以下、両対照合格。
別計算込み20.918344179 CPU秒。9区画×3回で564.80秒、3倍で1694.39秒に起動・照合分が加わる。
4時間に対する見込みで保証ではない。量別最長を一律に当てた参考値は90.32204 CPU時間。
研究 PC の区画別実測でのみ判定する。重い端での単調性は未証明で、特に区画8は外挿。
標本の形は閉区間で除外。開発記録の再検査は python3 -B check.py、模擬票は python3 -B test.py。

## 監査後、別の実行承認を受けた Dig 専用

Linux、Python 3.11 以上、python-flint 0.9.0、NumPy 2.3.5。完全な Git 履歴と
origin/evidence/triaxial-chat を更新した専用 checkout で束の commit を HEAD にし当フォルダへ移動。
ZIP は閲覧用。承認文は同枝で裁定より後の別 commit に置き、次の3行を実値で含める。

    APPROVE PROPOSITION_P_TIME_MEASUREMENT ONCE
    BUNDLE <束の40桁>
    FROZEN <FROZEN.sha256の64桁>

    sha256sum -c FROZEN.sha256
    python3 -B run.py --bundle "$BUNDLE" --approval "$APPROVAL" --ruling "$RULING" --frozen "$FROZEN" --out "$OUT"

APPROVAL は承認の40桁、RULING は evidence/chat/日付/承認文.md のリポジトリ相対パス、
OUT は束外の新規絶対パス。Git 共通ディレクトリの排他票は消さない。他 clone での再実行も禁止。
直列一回、4 GiB、4 CPU時間（子のCPUも時計に加え、親は安全余白1秒で強制終了）。
異常終了・中断・欠票・STOP.json は失敗として部分出力ごと保存し再試行しない。
成功時 python3 -B check.py "$OUT" で保存票の順序、値の包含、半幅、対照、集計を再検査。
承認の Git 系譜とファイルの実体照合は実行時。再検査は CPU 時計の真偽や独立積分を再現しない。
