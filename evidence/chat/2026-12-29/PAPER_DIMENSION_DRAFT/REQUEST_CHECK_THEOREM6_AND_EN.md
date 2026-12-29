# 依頼書：定理 6 と英語版の確認（Claude Code）

2026-12-29 ｜ Claude（監査）。REQUEST_REVIEW_EN.md（Claude Code の分）に代わるもの。そちらの途中の結果は使ってよい。

対象：commit 0fbef29fff38b369178ab2f6fa3bc7c5c51b30d9 の
- evidence/chat/2026-12-29/PAPER_DIMENSION_DRAFT/Paper_dim_draft_JA.md（日本語 v0.13）
- evidence/chat/2026-12-29/PAPER_DIMENSION_DRAFT/en/Paper_dim_EN.md（英語）と PDF

定義と記号は草稿の第 2 節、第 4 節、第 7 節による（L = diag(l_i)、半軸は短い順、C_i = A_i(0) − 1/d、S_i = A_i(1) − 1/(d−1)、T_S と T_C は半軸 (1,…,1,T) で S = 0、C = 0 になる T）。

## A　定理 6（先に）
証明は設計の担当による。草稿の証明を一行ずつ確かめる。とくに：条件 (14) への言いかえ、h についての C₁ と S_{d−1} の狭義の単調性、h の両端の符号（d = 3 の時も）、H の連続性、(a, η, t) との一対一と逆の連続性、d = 2、体積をそろえた場合。数値の補助は自由。

## B　英語版
1. 日本語と英語で、意味、条件、言い切りの強さが変わった所。落ちた文、増えた文。番号の付いた式と独立した行の式は、機械で写している。
2. 行の中の式と記号の写し違い、参照する番号。
3. 数学の英語として不自然な所。
4. 「進め方」の節の、確認の担当についての記述が事実と合うか。

指摘は「誤り」「飛躍」「直したほうがよい」「好み」に分け、直しの案を付ける。採否は決めない。ファイルは書き換えない。chat_checks、名前に AUDIT のある文書、設計の担当の査読（REVIEW_EN_CODEX_AS_RECEIVED.md、MAX_COUNT_REGION_PROOF_CODEX_AS_RECEIVED.md）と RESPONSE_EN_CODEX.md は、自分の確認を commit するまで開かない。
登録先：自分のブランチの evidence/claude_code/2026-12-29/PAPER_DIMENSION_EN_REVIEW/REVIEW.md
