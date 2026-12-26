# 命題 P 本計算 R2：修正差分の記録

2026-12-26 ｜ Astra ｜ DIAGNOSTIC_ONLY ｜ 未実行・監査待ち
裁定 54db7db38ea99656f0a527a1bac9cda3bf1599ee、SHA-256 1fb18c910c91466db78377f5a6ddff6808dcca00dcca29484a4f8a122ac429c6 を照合済み。
コピー元 1ff8188665ec28726867d11cde0eb5bd236d8114、旧 FROZEN.sha256 の SHA-256 defa37ea9925b5e70a9c0e7ab8eca9c18ae33253eaa8bd5c1ff846a46aac4681。旧19ファイル全てのハッシュを照合してコピーした。
旧束・旧台帳は変更せず、旧結果を R2 に再利用しない。P と A＋P の確定は保留。A は変更しない。

## 1　数値経路の修正（指定された三か所だけ）

|ファイル|場所|旧 → 新|
|---|---|---|
|angular.py|good|abs(x.real).lower() → abs(x.real).lower().max(A(0))（二つの因子）|
|other.py|major 内の lower|同上（両因子）|
|axis.py|major 内の lower|同上（両因子）|

実部の絶対値の包囲の下端は、零をまたぐと負になる場合がある。負の下端を平方すると正の下界になってしまうため、平方の前に0で切る。

## 2　差分一覧（旧19ファイルと凍結表を比較）

|対象|差分|
|---|---|
|angular.py, other.py, axis.py|§1 の三行のみ。各行の二因子のみ修正|
|run.py|新 scope と親・フォルダ・承認トークン・R2 の本番および模擬印・info.run_id。計算と監督処理は維持|
|audit.py|専用の info.run_id を要求し承認トークンを R2 に変更。数値読み直し・判定は維持|
|tests.py|旧式では通る good の反例、other/axis の lower の零をまたぐ反例と正の対照を追加。後者は実際の局所定義を AST から取り出して評価し、複製した式では試験しない。求積を呼ばない。旧試験はそのまま|
|README.md, DEV.md|R2 の承認・識別・旧履歴の扱い・未実行状態を明記|
|tests.txt|旧試験の PASS を転用せず R2 の未実行記録に置換（旧出力は旧束に保持）|
|REPAIR.md|新規、この差分記録|
|FROZEN.sha256|新しい全20ファイルの SHA-256 に更新|
|METHOD.md, bounds.py, cover.py, cover.json, development.txt, development_before.txt, grid.py, kernel.py, poly.py, tree.py|バイト同一|

式、座標、楕円、次数、格子、誤差配分、分割順、箱の木（深さ28・一親65,535箱）、確認点、並列既定12、150 CPU時間は変更なし。

## 3　同種の箇所の調査

旧束の Python 12ファイルを静的に読み、下端取得、絶対値・平方、分母での使用、比較条件を確認した。
- 指定された三か所（旧 angular.py:29、other.py:29、axis.py:55）のみが、非負性を確認・補正せずに絶対値の下端を二乗していた。
- cover.py の x0=abs(x).lower().max(A(0)) は既に0で切り、正半径での使用は x0>0 を確認する。変更なし。
- bounds.py の D,S=abs(...).lower() は D>0、S>0 の必要な比較が成立する枝でのみ正の分母の下界として使用する。rigorous の半径下端 x も x>0 を確認してから二乗する。変更なし。
- loss の -w.real.lower() は0で切った上界のため、同種の下界の二乗ではない。poly.py と出力の lower は区間端として扱う。変更なし。
- ほかに同種の未補正の箇所は読んだ範囲で見つからなかった。本調査は他の種類の誤り全般を保証するものではない。

## 4　試験と状態

12 Pythonファイルの構文検査、局所定義の AST 抽出・コンパイル（数値評価なし）、指定三行とのバイト照合、run.py / audit.py の識別子差分のみであること、および凍結表の照合は合格。python-flint が開発環境にないため tests.py は未実行。回帰試験と従来の模擬試験は監査側で実施すること。旧試験・旧開発出力は R2 には採用しない。
新承認の対象は APPROVE PROPOSITION_P_MAIN_RUN_R2 ONCE、同じ R2 束 commit とその FROZEN.sha256 のハッシュを明示する必要がある。
R2 の本計算は改めて承認された後のみ。最初は新規 OUT、--resume なし。旧 DB の読み込み・旧印の使い回しは禁止。
研究 PC での実行、実核の評価、生産規模の予行なし。閲覧禁止資料は開いていない。
