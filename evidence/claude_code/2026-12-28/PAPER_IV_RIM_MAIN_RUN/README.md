# 第4論文 縁の補題の本走の束　DIAGNOSTIC_ONLY

**未実行、未承認。** 裁定と依頼は `2d00fc3de8278a1759c92e05c95653f50ed41042`、設計は `e6cf88ebc0f8a09aaacae9edaf0c2cd1da361a6e`。
主張は「[5/16,1]×[1,6] の全形、縁の全角で K<0」。状態が `PASS` のときに限る。
方式は [METHOD.md](METHOD.md)、手元の試験は [TEST.md](TEST.md) と [TEST.txt](TEST.txt)。

## 1　Judge の承認

監査のあと、次の五行をそれぞれ一度だけ含む裁定を、`evidence/triaxial-chat` に別の commit で置く。これは案であって承認ではない。

    APPROVE PAPER_IV_RIM_MAIN ONCE
    BUNDLE <束の40桁>
    FROZEN <FROZEN.sha256 自体の64桁>
    DESIGN_SHA256 bc78feeed48b6dce5f91d3f3724ebf7ace51f5e4ece11e34efa4c146894f5510
    CPU_SECONDS 36000

## 2　Dig の手順（承認のあとだけ）

必要なもの：Linux x86_64、CPython 3.11.16、python-flint 0.9.0、空きメモリ4 GB、空きディスク3 GB、CPU 時間の制限なし。NumPy と gcc は使わない。

1. 完全な履歴を持つ clone で `git fetch origin` し、束の commit を checkout する。
2. この束のフォルダに入り、二つを確かめる。

       sha256sum FROZEN.sha256
       sha256sum -c FROZEN.sha256

3. 流す。`OUT` は repo の外の、まだ無い絶対パス。親フォルダは作っておく。画面の記録は `OUT` の外に置く。

       python3 -B run.py --judge-execution --bundle "$BUNDLE" --approval "$APPROVAL" --ruling "$RULING" --frozen "$FROZEN" --out "$OUT" --workers 12

4. 終わったら終了コードと最後の一行を写す。`FINISHED` があれば（終了0または2）、続けて次を流す。

       python3 -B check.py --full "$OUT"
       python3 -B register.py "$OUT" "$ZIPDIR"

5. `ZIPDIR` の中身を全部登録する。各ファイルは90 MB 未満。`register.py` が出す SHA-256 も添える。

Dig は合否を判定しない。`OUT` の中身を変えない。束のフォルダに余分なファイル（`__pycache__` など）を作らない。`-B` を必ず付ける。

## 3　止まったとき

命題 I の束と同じ扱いである。

|様子|すること|
|---|---|
|停電|同じコマンドに `--resume power` だけを足す|
|外から終了させた（終了130）|同じコマンドに `--resume termination` だけを足す|
|`STOP`、`EXHAUSTED`、`FINISHED` がある|再開しない。そのまま Judge に返す|
|原因が分からない、始まる途中で止まった|再開しない。Judge に返す|

SIGTERM と SIGINT を受けると、計算中の票を書き終えてから130で終わる（長くて十数秒）。確定した票は確かめて飛ばす。機械、引数、出力先、束が違うと再開できない。一回限りの印は clone の `.git` の中にある。消さない。別の clone で流し直さない。

**`UNDECIDED`、`STOP`、`EXHAUSTED` は (R) の反例ではない。** 反例にあたるのは `ABOVE` だけである（METHOD §5）。

## 4　時間と量の見込み

手元の環境（4並列）で、本走の節点ではない240点と12点を全工程に通して測った。

|項目|見込み|
|---|---|
|主経路|約0.53 CPU秒×8,512点＝1.3 CPU時|
|照合|約0.68 CPU秒×8,512点＝1.6 CPU時|
|表外、変換、木、検査|1分ほど|
|合計|**約3 CPU時**。12並列なら実時間で15〜20分ほど|
|上限の案|**36,000 CPU秒（10 CPU時）**。見込みの約3.4倍|
|票の量|約75 MB。メモリは1プロセス50 MB 未満|

上限には、前もって積む余裕（300秒＋並列1本ごとに95秒）を含む。再開するたびに、この余裕も使ったものとして足される。測った点と本走の節点は違うので、保証ではない。

## 5　監査の道具

    python3 -B check.py --zip "$ZIPDIR"        登録した ZIP だけで検査する
    python3 -B replay.py "$ZIPDIR" 20          点票を20枚おきに凍結した核で作り直し、比べる
