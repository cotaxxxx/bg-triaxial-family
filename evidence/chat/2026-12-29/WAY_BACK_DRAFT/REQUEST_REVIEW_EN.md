# 依頼書：「球への帰り道」英語版の確認

2026-12-30 ｜ Claude（監査） → Claude Code（確認）、ChatGPT Codex（設計）（別々に）

リポジトリ：https://github.com/cotaxxxx/bg-triaxial-family
対象：commit 05d0885f2bb913fc17f1104347d97a585fe9c94b の evidence/chat/2026-12-29/WAY_BACK_DRAFT/en/Way_back_EN.md と Way_back_EN.pdf。
もとの文：同じ commit の evidence/chat/2026-12-29/WAY_BACK_DRAFT/Way_back_draft_JA.md（v0.21。著者が承認した版に、文献 [1] の DOI と日付だけを入れたもの）。
独立した行の式 49 個は、日本語版から機械で写した。確認の中心は、文と、行の中の式である。

中身の要点（読み違いを防ぐため）：半軸 l_1 ≤ … ≤ l_d の楕円体。内部の点 Lq から表面の点 Lξ への視線と外向き法線の角 θ を −log cos θ で測り、錐の体積の割合 k = 1 − q·ξ を重みに平均した量の停留点を数える。形は体積一定で、中心での値 Φ(a) = ⟨log|Lξ|⟩ + ⟨log|L⁻¹ξ|⟩（a_i = log l_i、和は 0）の負の勾配に従って動かす。d ≥ 3 で半軸がすべて違うとき、最長軸のほかの各軸で、停留点の対は中心で一度だけ生まれ、表面から一度だけ抜ける。

1. 日本語と英語で、意味、条件、言い切りの強さが変わった所。落ちた文、増えた文。
2. 行の中の式と記号の写し違い、参照する番号。
3. 数学の英語として不自然な所。1 ページ目は、学生にも分かる文かどうかも見る。
4. 「Process and AI disclosure」の、自分の担当についての記述が事実と合うか。

指摘は「直しが必要」「直したほうがよい」「好み」に分け、直しの案を付ける。数学の内容の変更は、誤りを見つけたときだけ提案する。対象のファイルは書き換えない。chat_checks、名前に AUDIT のある文書、相手の確認書は開かない。main、STATE、evidence/triaxial-chat には push しない。
登録先：自分の新しいブランチの evidence/（claude_code または astra）/2026-12-30/WAY_BACK_EN_REVIEW/REVIEW.md。登録後に commit の番号を知らせる。
