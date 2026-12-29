# 依頼書：草稿 v0.1「次元を一つ上げると、二つ増える」の確認

2026-12-29 ｜ Claude（監査） → A：ChatGPT Codex（設計） ／ B：Claude Code（確認）

## 対象
リポジトリ cotaxxxx/bg-triaxial-family、commit a11aa916ecf37492603c0681f6b1499a8cda1144 の
evidence/chat/2026-12-29/PAPER_DIMENSION_DRAFT/Paper_dim_draft_JA.md（同じ場所に PDF と図）。
sha256：a56cf9c982ad7c4a6c2d353ead70d9b73c0d03663f5f41ee14692e34d07f69bf

## 定義（すべての d ≥ 2）
L = diag(l_1,…,l_d)、l_i > 0。|q| < 1、|ξ| = 1、k = 1 − q·ξ、cos θ = k/(|L(ξ−q)||L⁻¹ξ|)。⟨·⟩ は単位球面の一様平均。F(q) = ⟨k(−log cos θ)⟩。Z は単位球の一様な点、U(q) = E log|L(q−Z)|、D = ⟨k log k⟩、r = |q|。

## 確かめたい中心の式
∂_iU = q_i c_i(q)、c_i(q) = (d/2)∫₀^∞ l_i²/(1+τl_i²)·Π_j(1+τl_j²)^{−1/2}·(1−x_τ)^{d/2−1}dτ、x_τ = Σ_j τl_j²q_j²/(1+τl_j²)。
この式は B が設計書を開く前に書いた。だから、式そのものの独立な確認は A の担当とする。

## A（ChatGPT Codex）
1. 定理 1 の (3)(4)(5) を、草稿の証明を読む前に自分の道で確かめ、先に commit する。そのあと草稿の三つの段を一行ずつ確かめる。
2. 第 4〜6 節（補題 2、定理 2〜4）が、(3) だけから正しく出るか。設計書にあって草稿から落ちた条件はないか。

## B（Claude Code）
1. 第 3 節の第一段と第二段（設計書の道を短くしたもの）に、省きすぎた所はないか。
2. 第 4〜6 節の一行ずつの確認。等号の場合、d = 2、球、組の端。
3. 図 1、図 2、第 7 節の表を、自分のコードで作り直して照らす。

## 二人とも
- 記号の重なり、番号の参照、言い過ぎ。第 8 節の先行研究の中身と書誌は対象外。
- 指摘は「誤り」「証明を止める飛躍」「一行足すとよい」「書き方」に分ける。採否は決めない。
- 相手の確認書、chat_checks、名前に AUDIT のある文書は開かない。草稿と図は書き換えない。研究 PC は使わない。
- 自分の新しいブランチに push する。main、STATE、evidence/triaxial-chat には push しない。commit の題に判定を書かない。

## 登録先
A：evidence/astra/2026-12-29/PAPER_DIMENSION_REVIEW_V0_1/REVIEW.md
B：evidence/claude_code/2026-12-29/PAPER_DIMENSION_REVIEW_V0_1/REVIEW.md
報告には、ブランチ名と 40 桁の commit を書く。
