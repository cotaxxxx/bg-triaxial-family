# 依頼：論文 v0.4「潰すと、外から中に入ってくる」の最後の確認（日本語の直した所と、英語版）

同じ文を、設計役（Codex）と確認役（Claude Code）の両方に渡しています。別々に進めてください。

- リポジトリ：cotaxxxx/bg-triaxial-family
- 枝：前の査読で自分が使った枝に続けて push する
  - Codex：codex/outside-in-review-v0-2
  - Claude Code：claude-code/outside-in-review-v0-2
- 新しい文書：evidence/<codex または claude_code>/2026-12-30/OUTSIDE_IN_REVIEW/FINAL_CHECK_V0_4.md

## 0. 守ること
- 自分の FINAL_CHECK_V0_4.md を push するまで、もう一方の担当の枝と、v0_3/RESPONSE_TO_REVIEWS.md を開かない。chat_checks と、名前に AUDIT が付く文書も開かない。
- 自分の前の文書（ANSWER.md、REVIEW.md など）は書き換えない。main、STATE、evidence/triaxial-chat には push しない。
- 研究 PC の本走はしない。手元で数分以内に終わる計算だけにする。
- コミットの題に、正しい・誤りなどの判定を書かない。

## 1. 読むもの
  git fetch origin
  C=c147d11e3378f65194afdda187631781028d9337
  P=evidence/chat/2026-12-30/PAPER_OUTSIDE_IN
  git show $C:$P/v0_4/Outside_in_draft_JA.md      （日本語 v0.4。承認ずみ）
  git show $C:$P/v0_4/en/Outside_in_EN.md         （英語版）
  git diff $C:$P/v0_2/Outside_in_draft_JA.md $C:$P/v0_4/Outside_in_draft_JA.md   （v0.2 からの変更）
図は、同じフォルダの PDF で見られる。

## 2. 定義
- d ≥ 2。L = diag(l₁,…,l_d)、l_i > 0。表面の点は Lξ（|ξ| = 1）、基点は Lq。|q| < 1 が境界内、|q| = 1 が境界、|q| > 1 が境界外。
- ⟨ ⟩：単位球面の上の一様な平均。k = 1 − q・ξ、cos θ = k / (|L(ξ − q)| |L⁻¹ξ|)、F(q) = ⟨k (−log|cos θ|)⟩。k = 0 では積を 0 と読む。
- 三次元の第 i 軸の上：q = s e_i、f(s) = F(s e_i)、a = l_j²/l_i²、b = l_k²/l_i²、κ = lim_{s→0} f′(s)/s。a + b > 8/3 かつ κ > 0 のとき、f′(s) = 0 となるただ一つの s > 0 を s* と書く。

## 3. 見てほしい所
1. **前の指摘**：自分が「必ず直す」とした所が、直っているか。一つずつ「直った／足りない」と書く。
2. **新しく足した所**を一行ずつ：定理1 の証明の (d − 1)/2 階の積分の所、式 (5) と E′ の連続、定理2 のあとの三つの形の例（1、3、5 個）、第5節の (c) の端の議論、第6節の補足（s* ≠ 1 で f″ < 0）と「止まるのは一度だけ」、第7節の系の証明、第8節の平面の証明、第9節の Hobson と Carrillo ほかの書き方。
3. **英語版**：日本語と同じ意味か。とくに、定理・命題・系の仮定と結論、「〜のとき、そのときに限る」、不等号の「狭義」、式の番号、commit の番号。英語だけ読んで誤解する言い方がないか。定理1 の「約束」は agreement と訳した。
4. **自分の担当の書き方**が事実と合っているか（「進め方と AI の使用について」、英語版の Process and AI disclosure）。
5. 要旨と一枚目が、証明したことより強く言っていないか。

指摘は「必ず直す」「直すとよい」「好み」に分け、節の番号と、置き換える文（日本語と英語の両方）を付ける。

## 4. 最後の報告（日本語で、短く）
1. 前の「必ず直す」は、すべて直ったか。
2. 新しい「必ず直す」の一覧と、置き換える文（日本語と英語）。なければ「なし」。
3. 「直すとよい」の一覧。
4. 日本語版と英語版を、このまま公開してよいと考えるか。
5. 枝の名前、コミット番号。
6. できなかったこと。
