# 依頼書：草稿 v0.4 第 7 節だけの確認（Claude Code）

対象：commit a3b73b8b3a1e3f807ee887f002d848b87122d13f の evidence/chat/2026-12-29/PAPER_DIMENSION_DRAFT/Paper_dim_draft_JA.md、第 7 節。REQUEST_REVIEW_V0_3_DESIGN.md の依頼は、これで置きかえる（Codex への追加の依頼はない）。

定義：短い軸 d − 1 本が 1、一本が T ≥ 1 の楕円体。A(0) = (d/2)∫₀^∞(1+y)^{−(d+1)/2}(1+y)^{d/2−1}(1+y)^{−(d−2)/2}(1+T²y)^{−1/2}dy、A(1) は (1+y)^{d/2−1} を除いたもの。C = A(0) − 1/d、S = A(1) − 1/(d−1)。T_C は C = 0、T_S は S = 0 の根。

1. 命題 1 の証明と、三次元以上で逆が成り立たない理由。
2. 定理 5 の証明：式 (13)、d についての狭義の単調性（T_S(2) = 1 の端も）、優収束の抑え、極限の値。証明は設計の担当による。
3. 定理 2 の 4 と定理 4 の、中心の型の書き直し。

指摘は「誤り」「飛躍」「一行足すとよい」「書き方」に分け、採否は決めない。草稿は書き換えない。chat_checks と名前に AUDIT のある文書は開かない。
登録先：自分のブランチの evidence/claude_code/2026-12-29/PAPER_DIMENSION_SECTION7_V0_4/REVIEW.md
