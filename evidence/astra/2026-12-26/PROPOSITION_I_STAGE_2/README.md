# PROPOSITION_I_STAGE_2
DIAGNOSTIC_ONLY / 試験専用 / 2026-12-26

## 現在の状態
段2の束だけ。段1・段3以降・本計算を含まない。研究PCでは流していない。
開発環境に python-flint がないため、Arbを要する拒否試験、40点の数値試験、予行、時間測定はすべて未実行。
Cのnative/AVX2ビルドと禁じた命令の静的検査、Python構文、係数の厳密有理検査のみ実施（DEV.md）。
設計書・裁定の他の材料を変更しない。

## 必要な環境
Linux x86_64、Ubuntu、Ryzen 9 9900X (AVX2)、別のAVX2機。
CPython 3.12、python-flint 0.8.0 を想定（Arb/acbの128 bit、Legendre根と重み、fmpq API）。監査側の確定版を実行記録に残し、未確認の互換性を合格扱いしない。
GCC 13以上、binutils objdump 2.40以上、Git 2.39以上、glibc。FLINT開発ヘッダーは不要。既存のpython-flintのWheelだけを使う。インストールやネット接続を束から行わない。開発のGCC/OSと研究PCの実版は別物。
Cでは -O3 -ffp-contract=off -fno-fast-math -fno-reciprocal-math -fno-associative-math -mfpmath=sse、-march=native または x86-64-v3。近似命令/x87を拒み、MXCSRの丸めとFTZ/DAZを始めと終わりに確認。

## 監査の入口
監査側でまず係数、構文、Cビルド、拒否試験を独立に確認する。依存物がそろった監査環境用:
    python3 -B coefficients.py
    python3 -B rejection.py
    python3 -B build.py /tmp/prop-i-stage2-audit-build avx2

この入口試験は研究PC用本番の承認ではない。研究PCでの実行は改めてJudgeが承認すること。
凍結されたリポジトリの当該commitをクリーンに checkout し、evidence/triaxial-chat を fetch した状態で、承認文に次の独立した行が必要（値は実ハッシュ）:
    APPROVE PROPOSITION_I_STAGE_2 ONCE
    BUNDLE <40桁commit>
    FROZEN <FROZEN.sha256のSHA-256>
    CPU_SECONDS 17100

実行承認commit・裁定へのパスを指定し、束のディレクトリ外に新規の成果物ディレクトリを作る。
    python3 -B run.py --judge-execution --bundle ... --approval ... --ruling evidence/chat/.../JUDGE_....md --frozen ... --out /absolute/new-output

同じ出力への再開・再試行なし。同じ Git common directory に承認commitごとの排他的な消費票を置く（別cloneをまたぐ一回性はJudgeと監査の運用条件）。主プロセスのCPU上限は4時間45分。別機械の照合に15分を予約し、合計5 CPU時間。子コンパイラ分もCPU時計に加え、RLIMIT_CPUを設定する。時間超過や不等式未決で停止し、残ったファイルを証拠として保存。OSによる強制終了ではSTOP.jsonの生成を保証できないが、既に同期した点の票は残る。出力に SUMMARY.json がなければ完了扱いしない。
監査の別環境で保存票の覆いを再検査する場合、python3 -B audit.py OUTPUT_DIRECTORY を用いる（主実行内にも全40件で同じ検証を呼ぶ）。

## 別機械照合
主の SUMMARY.json が PENDING_EXTERNAL_REPRO の時だけ。出力のRESULT.sha256と束の同一性を確認し、別のAVX2 machine-idを持つ環境で、別の承認を行う（実際の別機械かは監査も確認）。
承認文の行は APPROVE PROPOSITION_I_STAGE_2 PEER ONCE と CPU_SECONDS 900、同じBUNDLE/FROZEN。
    python3 -B peer.py --judge-execution --bundle ... --approval ... --ruling evidence/chat/.../JUDGE_....md --frozen ... --out /absolute/new-peer-output --primary /absolute/primary-output

主の40点と別機械の40件のビットが一致し、両方の台帳が監査されるまで段2完了とはしない。
時間は TIMING.json の行長別の値、各点のprep_cpu/native_cpuを確認する。W₃ は記録のみ。上限200時間との判定、ε選択、段3以降の作成はしない。

## 費用の見当と弱点
未測定。40点の実節点が10^5〜6×10^5、同一節点Arbが最大約2400万節点、別求積と複素箱の再認定が主費用。既存PとR2の見当から主試験は概ね0.5〜4 CPU時間程度を想定するが、複素箱の数とpython-flintの実効速度は未測定であり、4時間45分の予約内に収まる保証はない。上限は固定。別機械は40点のC再生だけで15分以内が目標。
最も不確か：開発未実行のArb API、複素箱の細分と二角の独立求積がすべて収束すること・その費用。小さいφ角の丸めや認定も監査で確認する。CPU時間について見かけの成功を作らない。
