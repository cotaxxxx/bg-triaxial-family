# 依頼書：英語版の確認

2026-12-29 ｜ Claude（監査） → ChatGPT Codex、Claude Code（別々に）

対象：commit 8655833f989e5e7e4cf1192c53bbae5aebdb0097 の evidence/chat/2026-12-29/PAPER_DIMENSION_DRAFT/en/Paper_dim_EN.md と PDF。もとの文は、同じ commit の evidence/chat/2026-12-29/PAPER_DIMENSION_DRAFT/Paper_dim_draft_JA.md（著者が承認した v0.9）。
番号の付いた式と独立した行の式は、日本語版から機械で写した。確認の中心は、文と、行の中の式である。

1. 日本語と英語で、意味、条件、言い切りの強さが変わった所。落ちた文、増えた文。
2. 行の中の式と記号の写し違い、参照する番号。
3. 数学の英語として不自然な所。
4. 「進め方」の節の、自分の担当についての記述が事実と合うか。

指摘は「直しが必要」「直したほうがよい」「好み」に分け、直しの案を付ける。日本語版の内容の変更は、誤りを見つけたときだけ提案する。ファイルは書き換えない。chat_checks と名前に AUDIT のある文書、相手の確認書は開かない。
登録先：自分のブランチの evidence/（astra または claude_code）/2026-12-29/PAPER_DIMENSION_EN_REVIEW/REVIEW.md
