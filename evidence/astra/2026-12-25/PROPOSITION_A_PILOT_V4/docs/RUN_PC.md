# Dig：pilot v4 の一回限りの実行（まだ承認なし）

別途 Judge が指定する**実行承認 commit**、**束の commit**、**FROZEN.sha256 の SHA-256** を受けてから、指定 commit の PROPOSITION_A_PILOT_V4 ディレクトリを新しい作業場所へ取り出す。既存の資料・結果は読み取り専用。Linux x86_64、GNU C++17（開発 g++14.2）、Python 3.10 以上の標準ライブラリ、MPFR 4.2.2 と GMP 6.3.0 の開発ヘッダ＋ライブラリ。追加 Python パッケージ不要。ネット／pip／apt をこの束は呼ばない。依存が無い場合、勝手に導入・変更せず Judge に報告して停止。他版で一致するとは保証しない。開発環境に MPFR ヘッダがなかったため GNU MPFR4.2.2 の同一ヘッダを使用した（ENTRY_DEPENDENCIES.md）。研究PCでは正規開発ヘッダを使う。

外部で承認されたハッシュ、承認 commit を照合したうえで、新規の絶対出力先（束の外）を指定して **次の一命令だけ** を一度実行する。実行承認 SHA は範囲書や束 commit ではない。数値を再換算する bench は追加しない。機械・コンパイラ・ライブラリ・バイナリの情報を記録し、承認上限は直接のプロセスCPU秒を使う。

```bash
python3 -B campaign.py "$PROP_A_OUTPUT" --execution-approval "$PROP_A_EXECUTION_APPROVAL" --bundle-commit "$PROP_A_BUNDLE_COMMIT" --frozen-sha256 "$PROP_A_FROZEN_SHA256"
```

出力先は前もって作らない。最初にハッシュ・標本・ビルドを検査。その後 c5ee729 の八箱を q10 の同一入力で一回ずつ再測し、入口生票の**全ての有理端点と決定的メタデータ**（時計以外）を一致確認。1件でも不一致・失敗ならそこで停止、pilot 0件。ビルド/再現も全体予算に含む。再現合格後だけ、67件（再試験16、新規48、弧の追加3）を固定順で直列1（最大4以内）、1件120 CPU秒/300経過秒、全体4 CPU時間/6経過時間、各4GiB、深さ24、4095開箱。出力は都度保存。全体予算には構造検査・集計の時間も入れる。処理中の中止は端末 Ctrl-C 一回、終了と保存を待つ。強制停止の必要がある場合は、その時点の出力を保全し、欠損を報告。再開・再測しない。

返却するもの：出力ディレクトリ全体。START.json、END.json、CAMPAIGN_SHA256SUMS、build/（2実行ファイル、SHA、コンパイラ、ライブラリ、版とフラグ）、reproduction/（stdout/stderr、照合 summary）、result/（environment、run、全 JSONL、RESULT_SHA256SUMS）、verification.json、summary.json（存在するもの全部、欠損は明記）。監査者は保存ファイルに対し check.py を独立の新しい出力パスで使えるが、再積分は行わない。結果の採否は Judge。pilot に合否線なし。
