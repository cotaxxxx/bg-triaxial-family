# 引き継ぎ：Astra（新しいチャット）

2026-12-27 ｜ Judge：古田勝士 ｜ 文：Claude（監査） ｜ 宛先：Astra ｜ `DIAGNOSTIC_ONLY`

この文書だけで今の仕事を始められるように書いた。細部は、挙げた文書を GitHub で読む。前のチャットの記憶に頼る必要はない。

## 1. 研究と役割

- リポジトリ：`cotaxxxx/bg-triaxial-family`。軸の長さが 1 : s : st の三軸楕円体（1≤s≤16/5、1≤t≤6）の内部にある停留点の数を、保証付きの計算で決める。
- **Judge（古田）**：裁定と承認。
- **Claude（監査）**：監査、裁定の記録、依頼文。記録は枝 `evidence/triaxial-chat`。
- **Astra（あなた）**：実装と、独立な検証。
- **Dig**：承認された計算を研究 PC で流す。
- **Claude Code**：設計。今は依頼なし。

## 2. 今の到達点

- **定理 A＋P は確定。** 短軸と中間軸が張る開円板の内部で、停留点の数は形ごとに 1、3、5 のどれか。組み立ては `1e6a6fae8b4a76c3a1854bb13392cef487c3e6e5`、確定の記録は `evidence/chat/2026-12-27/CHAT_CLOSE_THEOREM_A_PLUS_P_20261227.md`。
- **残りは命題 I。** W₃ = E₃/q₃ > 0 を示し、円板の外に停留点がないことを言う。A＋P＋I で内部全体が閉じる。
- 命題 I の段 2（点の計算核の試験）は PASS、採用済み。
- 命題 I の段 3〜5 の束 `742b89f` は監査で直しが要ると分かり、実行していない。**この修正が今の仕事である。**

|段|内容|状態|
|---|---|---|
|2|点の計算核|PASS、採用済み|
|3|50 点の最小 m から ε を選ぶ|束の修正待ち、未実行|
|4|一つの形で表を作り、88 件を比べる|同上|
|5|作り物の係数の全寸法試験、実表の箱、費用の見積もり|同上|
|本計算|段 5 の見積もりが 200 CPU 時間以下なら準備に進む|未着手|

## 3. 今の仕事：段 3〜5 の束の修正

**依頼の正本**：`evidence/chat/2026-12-27/JUDGE_RULING_AND_REQUEST_ASTRA_PROPOSITION_I_STAGES_3_5_REPAIR_20261227.md`
（枝 `evidence/triaxial-chat`、commit `0140e0111f09a64fdce091c891d34f12beb89fb4`、SHA-256 `342a3fe688ff7f1394a347e54d28e50cd38ad417411bc7347460dc42dddbc5c4`）

**直す対象**：枝 `codex/proposition-i-stages-3-5-20261227`、commit `742b89f94c7e18c5d5a65c7104076867b4e7e0e5`、`evidence/astra/2026-12-27/PROPOSITION_I_STAGES_3_5/`

要点（食い違うときは正本に従う）：

1. `stages34.py` の `layer_eval` が `Fraction * arb` を計算し、TypeError で段 4 が必ず止まる。`aa(1-theta)`、`aa(theta)` にする。同じ型の誤りを探し、合成係数の試験を `tests.py` に足す。
2. 段 3 の上限を 3,600 から 10,800 CPU 秒にする（`gate.py` の CAPS、承認の行、文書）。
3. β だけが違う点で、分割、次数、z の表、三角関数の表、誤差を一度だけ作って共有する。
   - `primary.py` と `cert.py` の `make_panels`、`degree`、`prepare`、`qual`、`round_error` は、形、r、δ、q₃、球面かどうかだけで決まる。点ごとに違うのは basis と核の出力。
   - 監査の試作では、点の作成が 1 点あたり約 28 ms から 4.4 ms になり、抜き取った 73 点で表は完全に一致した。
   - `primary.py` と `cert.py` は変えてはいけない 10 ファイルに入る。共有は `evaluate.py`、`stages34.py` の側で行う。`audit.py` の側もそろえる。
4. 段 5 の MEASURE に、表ごとの残した項の数と、箱 1 つ・1 項あたりの時間を書く。

`gate.py` の `SCOPE` は、新しい裁定の commit `0140e0111f09a64fdce091c891d34f12beb89fb4` に改める。

**環境について**：研究 PC の実際の環境は Python 3.11.16、python-flint 0.9.0、gcc 15.2.0、objdump 2.46（Ryzen 9 9900X）。監査側は Python 3.11、python-flint 0.9.0、NumPy 2.3.5。README の「CPython 3.12、python-flint 0.8.0」は実際に合わせて直す。NumPy が研究 PC の環境にあるかは未確認なので、必要な物として README に明記する。

## 4. 変えないもの

- 核の 10 ファイル（段 2 の束 `07a56823709589407c418a939e8a8829c9531a82` とバイト単位で同じ）：build.py、cert.py、coefficients.json、coefficients.py、geometry.py、kernel.c、native.py、points.py、primary.py、reference.py。`rejection.py` も同じまま。
- 数学、点数（ε=1/128、1/32、1/16 の順に 41,780,669、25,830,192、20,732,885）、共通の目盛りの幅 Y、比較 88 件、480 論理親と 1,770 小親。
- ε の規則：ε は 1/16、1/32、1/128 のうち 4ε≤m を満たす最大のもの。m<1/32 なら Judge に戻す。
- 箱の規則と、段 5 の合格線：未決 0、箱と制限の費用が全体の 2 割以下、見積もり 200 CPU 時間以下。
- 段 4、5 の上限は各 36,000 CPU 秒。

## 5. 守ること

- `chat_checks`、`CHAT_NOTE_PROPOSITION_I_FEASIBILITY.md`、`CHAT_REFEREE_PROPOSITION_I_DESIGN_8b27339.md` は開かない。
- main、STATE、`evidence/triaxial-chat` には push しない。
- 研究 PC では何も流さない。実行には、束の監査と、別の Judge の承認が要る。承認は一回限りで、止まっても流し直さない。
- 段 6 と本計算の束は作らない。
- W₃ の値は、段 3 の ε の規則のほかには、方針の判断に使わない。
- 実部の下界は `mag_lo` だけを通す。`abs(x.real).lower()` の負の下端を二乗した誤りが過去にあり、命題 P を計算し直した。
- 流していない試験を合格と書かない。python-flint がなければ「未実行」のまま渡してよい。監査が流す。
- 証明、合否の線、上限に関わる疑問は、止めて報告する。それ以外の細かい値は、一つに決めて理由を一行書き、進めてよい。

## 6. 読む順

1. 上の依頼の正本。
2. `evidence/chat/2026-12-27/CHAT_AUDIT_PROPOSITION_I_STAGE_2_RESULT_AND_STAGES_3_5_BUNDLE_20261227.md`（監査。何を確かめ、何が未実行か）
3. 束の README.md、COMMON_MAPS.md、DEV.md。続けて evaluate.py、stages34.py、mesh.py、stage5.py、audit.py、gate.py、primary.py、cert.py。

必要になったら：

|内容|場所|
|---|---|
|段 3〜5 の最初の依頼|`evidence/chat/2026-12-27/JUDGE_REQUEST_ASTRA_LEMMA_L_AND_STAGES_3_5_20261227.md`|
|共通の目盛りの裁定|`evidence/chat/2026-12-27/JUDGE_RULING_AND_REQUEST_ASTRA_PROPOSITION_I_COMMON_MAPS_20261227.md`|
|命題 I の設計稿|枝 `claude-code/proposition-i-design-20261226`、`8b27339`、`evidence/claude-code/2026-12-26/PROPOSITION_I_DESIGN/DESIGN.md`|
|核の設計 R2（設計稿の訂正を含む）|枝 `claude-code/proposition-i-kernel-design-20261226`、`a922cee`、`evidence/claude-code/2026-12-26/PROPOSITION_I_KERNEL_DESIGN/DESIGN_R2.md`|
|上界と点数|核の設計と同じ枝の `431c1de`、BOUNDS_AND_COUNTS.md と counts.py|
|補題 L の確認（前のチャットの Astra）|`8c4bad6`、`evidence/astra/2026-12-27/PROPOSITION_I_BOUNDS_REVIEW/REVIEW.md`|
|段 2 の結果|枝 `evidence/dig/proposition-i-stage2-20261227`、`94d9270`|

## 7. 登録と報告

枝 `codex/proposition-i-stages-3-5-20261227` の `742b89f` の上に、新しい commit として積む。履歴は書き換えない。`FROZEN.sha256` を作り直す。

報告は日本語で、次だけでよい。

- 束の commit（40 桁）と `FROZEN.sha256` の SHA-256
- 直した所と、β の共有でよいことの短い証明の場所
- 流した試験と、流していない試験
- 段ごとの CPU 時間の見込み
- いちばん不確かな所
