# 命題 P 本計算 R2　DIAGNOSTIC_ONLY

作成のみ。別の監査・実行承認が必要。命題は閉領域上で C>0。R2 の判定結果はまだない。
裁定 54db7db38ea99656f0a527a1bac9cda3bf1599ee（SHA-256 1fb18c910c91466db78377f5a6ddff6808dcca00dcca29484a4f8a122ac429c6 照合済み）。R2 束の親はこの裁定。
旧束 1ff8188 を写し、実部絶対値の下界を三か所だけ0で切る。旧結果 31d73ca は誤りのある核の記録であり、R2 の証拠ではない。
旧裁定 9483506、上限改訂 539f14b、土台 ed5c3ad、第二部 c1f021b、範囲 421d7d8 を維持する。時間測定 fbf35d5 は失敗。
旧束の費用見積り41.2 CPU時間と12並列の見込みは参考履歴のみ。修正後の費用・実時間は未測定で、保証しない。上限150 CPU時間。
命題 P と定理 A＋P は保留中。命題 A は変更しない。

## 実行前

専用 Linux の完全な Git checkout、束の commit が HEAD、origin/evidence/triaxial-chat を更新。
このディレクトリから実行する。ZIP は照合用。Python 3.11.16、NumPy 2.3.5、python-flint 0.9.0、
CPU ソフト・ハード制限なし。DB は SQLite のファイルロック・同期を保証するローカルディスクへ。
実行承認は裁定より後の同枝上の別 commit に次の3行を実値で含める。

    APPROVE PROPOSITION_P_MAIN_RUN_R2 ONCE
    BUNDLE <束の40桁>
    FROZEN <FROZEN.sha256の64桁>

Dig 専用。BUNDLE, FROZEN は上記、APPROVAL は承認の40桁、RULING は承認文の
evidence/chat/日付/ファイル名.md、OUT は束外の未使用絶対パス。旧承認は使えない。未承認のまま実行しない。
旧 OUT、旧 DB、旧印を一切使用せず、空の R2 を --resume なしで始める。

    sha256sum -c FROZEN.sha256
    python3 -B run.py --bundle "$BUNDLE" --frozen "$FROZEN" --approval "$APPROVAL" --ruling "$RULING" --out "$OUT" --workers 12

環境、点数、承認系譜、Git の全ファイルとダイジェストを照合後、Git 共通ディレクトリに R2 専用の束別の印。
info の run_id は PROPOSITION_P_MAIN_RUN_R2。再開・監査では旧束の識別子を拒む。
別 clone や印の削除で回避しない。workers は1～64、既定12。数値処理は各プロセス1スレッド。
親が SQLite FULL 同期で各票を確定。結果・検査資料は OUT/run.db。終了後の読取り検査は
下記。実核は呼ばない。実行中の予算には同一検査を両段とも含める。

    python3 -B audit.py "$OUT/run.db"

## 順序・不合格

1. cover.py の整数全行と次数・積を再現。1ff8188 の bounds.py, cover.py, cover.json はバイト同一。
   angular.py, other.py, axis.py は指定された実部下界だけ修正。一般角は fbf35d5 の回転、中央は専用式。
2. F,F′ 各2408点、係数、320個の形・扇形・w 箱で両面、表外4点、台帳検査。
   未決もここで停止。ここで登録12点は使わない。
3. A 39040、B 93328、G 149745。先行分を含む286929点。全係数確定後に1920親と表外検査。
   登録12親に特別な分岐はない。出力の COVERED は全葉、UNRESOLVED は未決葉一覧 done0 を参照。
4. 全段とも半幅超過、非有限、認定・検査不合格、予算切れは失敗で停止。q 追加なし。
   上端に1/128を加えても非正の部分があれば親IDと二分路を return に保存して Judge に戻す。
   票の順は非決定的、合成順・結果はID順。時計を数値検査に使わない。

## 再開

停電なら同じコマンドに --resume power、外部終了なら --resume termination を追加する。
同じ R2 の印、同じ R2 の OUT・承認・環境が必要。原因は実行者が確認し、events に時刻・理由・並列数・
持越し・既存票数を記録。印作成から DB 初期化完了までの中断で DB が不完全なら Judge に戻す。
failed, return, finished 後の再開禁止。破損や数値不合格、子単独の異常終了でもやり直さない。
主キーと SHA-256 を検査し確定票は再利用。未確定点だけを補い、途中の係数・木の未確定単位は
保存票から再構成。確定後に欠落した票は段別の封印と照合して拒否。中断時は DB の付随ファイルも保存。

親CPU＋終了子の rusage＋生存子の Linux process CPU clock を加算。内訳の大小比較なし。
約1 CPU秒ごとまたは段の境で予算を保存。監督停止時用の RLIMIT_CPU は親300秒、各子60秒先に更新。
親消失時は子に SIGKILL。余白 360+65×workers 秒を上限の内側で確保し、再開時は前回余白も全額課金。
12並列の中断一回で最大約19分保守側に寄る。総CPUは finished.cpu_ns、再開時は課金込み。
Linux fork と CPython のプール内部 PID 取得に依存する。

## 検査と限界

[数式・票](METHOD.md)、[旧開発記録の扱い](DEV.md)、[試験状態](tests.txt)、[旧束との差分](REPAIR.md)。
python3 -B tests.py は三か所の下界の回帰試験を先に行い、一時ディレクトリで同じ run.py --mock を起動し本番の印を使わない。
旧模擬試験の環境、監督、プール、保存、二段、検査は共通。実行承認・Git照合と実核の求積・本番次数・登録点は模擬試験の対象外。
試験中の cpu_ns は中断余白込み。R2 は python-flint がない開発環境で作成したため回帰試験・模擬試験とも未実行。研究PCではまだ実行しない。
実機の停電耐性、全次数の制限速度、実関数の被覆は未確認。
