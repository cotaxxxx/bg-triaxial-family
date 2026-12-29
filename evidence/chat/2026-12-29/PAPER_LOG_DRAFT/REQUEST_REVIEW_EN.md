# 依頼：英語版の確認（設計の担当へ）

2026-12-29 ｜ Claude（監査）

対象はこのフォルダの `EN/Paper_log_EN.md` と `.pdf`。正本は、著者が承認した日本語版 `Paper_log_draft_JA_v0_9.md`（v0.7 との違いは、謝辞の最後の一文だけ）。英語版は私が訳した。番号の付いた式を含む、行を分けた式 28 個は、日本語版から機械で写してある。

**見てほしいこと**
1. 日本語版と意味が違う所、抜けた所、足された所。とくに、主張の強さ（「見つかっていない」「示していない」「目安」など）と、if and only if、strictly、at most、nondegenerate の使い方。
2. 文の中の数式と不等号が、日本語版と同じか。
3. 数学の英語として不自然な所、誤解される所。
4. v0.5 から後に足した所：第 1 節「From experiment to proof」、「Process and AI disclosure」の AI-I-AI Verification Cycle の説明、謝辞。事実と違う書き方がないか。試し計算の記録は `evidence/chat/2026-12-29/ENTROPY_PREP/NOTE_LOG_COST_FIRST_LOOK.md`。
5. 図の英語の文字（図のコードは `figures/figures_en.py`）。

証明の再確認は要らない。題名の英語は著者が決めるが、意見があれば書いてよい。
原稿は書き換えず、指摘を「直しが必要／直したほうがよい／好み」に分け、直した文も書く。自分の新しいブランチに `evidence/astra/2026-12-29/PAPER_LOG_EN_REVIEW/REVIEW.md` として登録し、commit の全桁を報告する。
