# 命題 I 本計算　DIAGNOSTIC_ONLY

裁定 6a18b3d753520285f4d9397b6b4c9dca7bd3e6be、依頼書 SHA-256
a5155d8f3d121336a00a1129f167144e87fc7899b96a00b2b07b67067cfe3c70 を照合した。
親 493052be81cde4deb06ea3e65aefe5d735277a09。束作成のみ。実行には監査と別の Judge 承認が必要。
主張は 1≤s≤16/5、1≤t≤6 と設計の閉じた位置領域の全域で W₃>0。
全32×1770小親が COVERED の場合に限る。ε=1/16、20,732,885点。
設計の細部は [方式と誤差](METHOD.md)、[共通写像](COMMON_MAPS.md)、試験は [記録](TEST.md)。

## 承認

専用 Linux x86-64-v3、CPython 3.11.16、python-flint 0.9.0、NumPy 2.3.5、
gcc 15.2.0、objdump 2.46。CPU の既存制限なし。ローカルディスクを使用。
承認を消費する前に上記版、AVX2、空き容量20 GB、利用可能メモリ14 GBを照合する。
再開時のディスクは既存出力込みの容量で判定。cgroup v2 があればその残メモリも使う。
完全履歴を持つ checkout で束を HEAD にし origin/evidence/triaxial-chat を更新。
承認はその枝の裁定より後の別 commit に以下を独立した行で含める。

    APPROVE PROPOSITION_I_MAIN_RUN ONCE
    BUNDLE <束の40桁>
    FROZEN <FROZEN.sha256自体の64桁>
    CPU_SECONDS 720000
    EPS_DENOM 16
    PREVIOUS_RESULT 0895fd5ff955a09732660432530bc4496cd1b83073011f57c6d45685e4513c5b

段5の前段として受け入れる組は束 493052be81cde4deb06ea3e65aefe5d735277a09、
凍結 549e9230aeeee153ab38efc23f349d2ebfd04560ce28480179aab8e2fe3813d7 のみ。
前段 RESULT.sha256 と全ファイル、START、SUMMARY、承認の祖先関係を検査する。

## Dig が承認後に限り行う手順

当フォルダから実行。APPROVAL は実行承認の40桁、RULING は evidence/chat/日付/JUDGE_....md、
PREVIOUS は段5出力、OUT は束と前段の外の未作成ディレクトリ。親ディレクトリは作成済みとする。
ログのリダイレクト先は OUT の外に置く。出力内に無関係のファイルを足さない。

    sha256sum -c FROZEN.sha256
    python3 -B run.py --judge-execution --bundle "$BUNDLE" --approval "$APPROVAL" --ruling "$RULING" --frozen "$FROZEN" --previous "$PREVIOUS" --out "$OUT" --workers 12

Git common dir に束ごとの排他印を置く。別 clone の使用、印の消去は禁止。
点と全点検算に各12プロセス、重い配列の変換・制限・箱は同時メモリを抑えるため最大2プロセス。
点作成と点検算は別プール。プロセス内の BLAS は1スレッド。
正常完了には FINISHED、summary.json、正しい終了コードが必要。
0 は全小親 COVERED。未決又は負があれば残りも完了して2。数値異常・検算の不一致・予算超過は障害停止。
STOP、EXHAUSTED、FINISHED の後は再開しない。

## 中断

停電なら同じコマンドに --resume power、外部終了なら --resume termination だけを追加する。
理由は実行者が確認する。SIGTERM と SIGINT は新規投入を止め、処理中の票を確定して130で終了する。
元のホスト・引数・出力・承認・束と再ビルドした核のハッシュを照合する。
各票は一時ファイルを同期して置換し、別途 SHA-256 の確定票を同様に置く。
確定済みの全票は読んでハッシュと所属を確認して飛ばす。確定前の .part や本体だけの票は上書きする。
初期化中の中断で印・identity・charge が揃わない場合、原因不明の終了、台帳欠損・破損は Judge に戻す。
再開イベント、各票のCPUとRSSは metrics.jsonl。子の異常終了も計算失敗扱いとする。

全体で720000 CPU秒。親＋終了子の rusage＋生存中の全プール子の Linux プロセス時計を合算。
charge は秒切上げと安全余白（660＋生存子数×95秒）を原子的に保存し、再開時に全額引き継ぐ。
親600秒、子90秒先に RLIMIT_CPU を更新。監督の停止に備え、親消失時の子は終了する。
計時、再開履歴とホスト情報を数値票から分離している。登録・監査の別コマンドは本計算外。

## 出力と監査

    python3 -B register.py "$OUT" "$NEW_ZIP_DIR"
    python3 -B audit.py --zip "$NEW_ZIP_DIR"
    python3 -B audit.py --full "$OUT"

1行目は終了0/2後に実行。新規フォルダの index.zip の SHA-256 を別に記録して全部のZIPを登録する。
2行目は同一の凍結束と登録用ZIPだけを使う。TMPDIR に展開場所を用意する。
3行目は全点台帳がある場所の追加監査用。研究PCでの無承認再実行には使わない。
検査器は実行時のGit系譜やCPU時計の真偽を再証明しない。登録物の真正性は登録 commit と
index.zip の外部ハッシュで確認する。ZIPに含まれない点の核の独立確認には全点台帳が必要。

## 資源見込み

段5採用見積もり27.6 CPU時間（点12.8、検算12.6、変換0.16、制限1.9、箱0.12）。
点2段を12並列、残りを2並列とした理想実時間約3.2時間。同期、圧縮、実係数の疎密、負荷偏りは別。
段5の12並列メモリ見積もり10.3 GB。実表の保持項が多いと箱で増えるので保証値ではない。
点台帳約5.6 GB。整数中心0.166 GB、係数0.915 GB、32親の制限表17.14 GBは非圧縮換算。
これらで約23.8 GB、さらに箱、抽出票、計測、ZIP作成用の容量を要する。票は圧縮するが圧縮率は未知。
開始時の最低20 GBとは別に、登録用コピーを含め空き60 GB以上を推奨する。最大の不確実性は
実係数の保持項数と二分の深さの組合せによる箱計算・箱台帳の増加。
