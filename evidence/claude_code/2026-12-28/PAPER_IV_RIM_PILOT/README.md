# 第4論文 円板の縁の小試験の束（DIAGNOSTIC_ONLY）

**未実行、未承認。** この束は計算の方法と入口を固定するもので、36点の結果はない。
裁定 6e98fff56751a59f76c6dbb749f9f8a90ec0855d、設計 e6cf88ebc0f8a09aaacae9edaf0c2cd1da361a6e
(DESIGN_V2.md SHA-256 bc78feeed48b6dce5f91d3f3724ebf7ace51f5e4ece11e34efa4c146894f5510)。
[差分確認](REVIEW_V2.md)、[実装方式](METHOD.md)、[手元試験](TEST.md)、[出力](TEST.txt)。

## Judge の別承認が必要

完全履歴の clone で本束の commit を HEAD にする。既存の前計算の環境・結果を変更しない。
origin/evidence/triaxial-chat と設計の commit を fetch する。
専用 Linux x86_64、CPython 3.11.16、python-flint 0.9.0、flint.ctx.threads=1。
本束は純粋な Python/Arb で NumPy、GCC、objdump は使わない。CPU 初期制限なし、空き 5 GB 以上。
自動スリープ・再起動を防ぎ、同時に重い計算を流さない。

Judge が監査後、裁定より後の別 commit に、次の独立した行をそれぞれ1回含めること。
これは**承認案**であって承認ではない。

    APPROVE PAPER_IV_RIM_PILOT ONCE
    BUNDLE <束の40桁>
    FROZEN <FROZEN.sha256自体の64桁>
    CPU_SECONDS 36000
    FORECAST_CPU_HOURS 200

承認 commit は origin/evidence/triaxial-chat の祖先であり、上記裁定の子孫であること。
同じ clone 内の Git common dir の束別 once 印を消さない。別 clone で流し直さない。
点・予算・並列数・再開を変えるオプションはない。

## Dig の手順（別承認後に限る）

束のディレクトリで FROZEN のハッシュ自体と全ファイルのハッシュを確認する。
出力先 OUT は他の全成果物と束の外の絶対パス（未作成、親のみ作成済み）。
BUNDLE, APPROVAL, RULING, FROZEN, OUT は Judge の依頼の値。

    sha256sum FROZEN.sha256
    sha256sum -c FROZEN.sha256
    python3 -B run.py --judge-execution --bundle "$BUNDLE" --approval "$APPROVAL" --ruling "$RULING" --frozen "$FROZEN" --out "$OUT"

一回だけ直列で実行。接続切断に備え nohup 等で起動し、stdout/stderr は OUT の外。
実行上限 36,000 CPU秒（CPU時間を数え、停止記録の10秒の余裕を取る。RLIMIT_CPU も設定）。
本走の時間判断は表内点の照合・記録込みの最長 T から 1.25×8512×T/3600 ≤ 200 CPU時。
36点が全て通ったときだけ終了0、SUMMARY.json status=PENDING_JUDGE と FINISHED。
それは本走の承認でも (R) の証明でもない。条件外は終了2、STOP/EXHAUSTED、判明した点と理由を保存。
外部終了・停電・失敗・打切り・完了のいずれの後にも再開も再試行もしない。
CPU強制終了等で終端記録を書けないときもそのまま残して Judge に報告する。

終了後にファイルを変更しない。出力の全体を保存し、外で ZIP と SHA-256 を作成する。
監査側は次の読み取り専用構造検査を行える（核の再計算ではない）。

    python3 -B check.py "$OUT"

## 何を実装しないか
8512点の全表、DCT・係数・符号木、力学の証明、3D は実装対象外。
手元試験は `python3 -B tests.py`（別の3点、入力破壊と票の検査）であり36点を実行しない。
本番実行の門は固定版以外を拒否する。試験だけは手元 CPython 3.12.16 / python-flint 0.9.0 で行った。
