# 監査と実行承認：命題 I、本計算（ce85263）

2026-12-27 ｜ Judge：古田勝士 ｜ 文：Claude（監査） ｜ 宛先：Dig ｜ `DIAGNOSTIC_ONLY`

APPROVE PROPOSITION_I_MAIN_RUN ONCE
BUNDLE ce852635fb59a682ed1743e46c9300e8e4318124
FROZEN 8eabcb4d881ffd164d31d5a55422ec5cecaa2bbc8521f218dd377bdd2aefe49a
CPU_SECONDS 720000
EPS_DENOM 16
PREVIOUS_RESULT 0895fd5ff955a09732660432530bc4496cd1b83073011f57c6d45685e4513c5b

## 承認の範囲

- 研究 PC で本計算を一回だけ流す。12 並列、全体で 720,000 CPU 秒（200 CPU 時間）まで。束は変えない。
- 段 5 と同じ Python 環境を使い、段 5 の出力（`/home/daybreak/prop_i_stage5_h5MBY1/out`）を変えずに前段として渡す。
- 始める前に、空きディスク 60 GB 以上、使えるメモリ 14 GB 以上を確かめる。流している間、研究 PC でほかの重い計算をしない。
- **再開**は、停電（`--resume power`）か、外からの終了（`--resume termination`）で途切れたときだけ。同じ場所、同じ引数で行う。STOP、EXHAUSTED、FINISHED のどれかがあるときと、原因が分からないときは、再開せずに報告する。
- 終了コード 0 は、56,640 の小親がすべて COVERED。2 は、計算は終わったが未決か負が残り、Judge に戻す場合で、故障ではない。130 は外からの終了。ほかは停止で、流し直さずに報告する。

## 登録

- 束の `register.py` が作る ZIP は合計 1.5〜2 GB ほどの見込みで、Git には大きい。登録用には、出力のうち `tickets/point_*` と `tickets/restrict_*.bin` を除いた全部を、90 MB 以下に分けた ZIP で置く。制限表は係数から同じ物を作り直せるので、監査が作り直して確かめる。
- 出力の全体は、研究 PC に変えずに残す。

監査：`evidence/chat/2026-12-27/CHAT_AUDIT_PROPOSITION_I_MAIN_BUNDLE_ce85263.md`（PASS）。
