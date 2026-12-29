# 確認書：英語版 The Ruler That Untangles

2026-12-29 ｜ 作成 Claude Code（実装・確認の担当）

- 対象：著者が会話に添付した PDF（全 21 ページ）。commit c4c9705ef2fc686ca90745c691dbe0ec717c1b70 の `evidence/chat/2026-12-29/PAPER_LOG_DRAFT/EN/Paper_log_EN.pdf` と同じファイルである（SHA-256 `a6ac916980fe579719d40035877ceae8def056be99b0eef38ddb6cd0fac5af3a`）。
- 比べた相手：同じ commit の `EN/Paper_log_EN.md` と `Paper_log_draft_JA_v0_10.md`
- 経緯：指摘は、先に会話で著者に報告した。この確認書は、その内容を後から登録したものである。

## 結論

**直しが必要な所はない。** 直したほうがよい 7 件、好み 4 件。

## 1　確かめたこと

| 項目 | 結果 |
|---|---|
| 行を分けた式 28 個 | 空白を除いた文字列の比較で、日英すべて同じ |
| 文の中の式と不等号 | $ で囲んだ式は機械で比べ、残りは目で読んだ。違いは、式の中の言葉の訳、式の書き分けと繰り返しだけで、意味の違いはない |
| 主張の強さ | if and only if、strictly、at most、nondegenerate の使い方は日本語版と合う。抜けや、主張を強めた所はない |
| 第 1 節の「約 2.5」 | S_e = 0 の代わりに G_e(r²) = 0 を解くと、試し計算と同じ r = 0.995 で λ = 2.5147、r = 0.99999 で 2.4147。読みがずれた理由の説明と合う（倍精度の計算） |
| 確認の担当についての記述 | 事実と合う |
| データの表の commit 9 個 | すべてリモートのブランチにある |
| 図 1〜4 の英語 | 図 4 の説明のほかは、本文と合う（よい 5） |

**見ていないこと。** 定理の証明は、今回は導き直していない。先行研究の内容と、[14]、[15] のほかの書誌も見ていない。[14]、[15] もウェブの検索で見ただけで、本そのものには当たっていない。

## 2　直しが必要

なし。

## 3　直したほうがよい

1. **第 9 節の題と目次。** 「Comparison with the square」は、図形の正方形とも読める。
   → *Comparison with the squared angle*
2. **データとコード。** 「No computation is used in the proofs.」は、手計算もないと読める。日本語の「証明に使った計算はない」も同じ。
   → *No computer calculation is used in the proofs.*（証明に計算機の計算は使っていない。）
3. **第 1 節 Plan。** 「Section 8 takes out the spheroids」は「取り除く」と読める。
   → *Section 8 treats spheroids, the case of two equal axes.*
4. **第 1 節 From experiment to proof。** 日本語の「ので」が消え、理由だと伝わりにくい。
   → *At this borderline shape the gradient dies out very slowly on the way to the surface (Section 8), and this is why the trial reading was off.*
5. **図 4 の説明。** 線は短い破線で、横軸は対数目盛りである（`figures/figures_en.py` の 80〜81 行）。
   → *the dashed lines the ranges where it is a saddle. The horizontal scale is logarithmic.*
6. **謝辞の Halmos。** 引用集（MacTutor）にある原文は「What you do is trial and error, experimentation, guesswork.」で、「first（まず）」に当たる語はない。
   → *Paul Richard Halmos wrote that what one does, when trying to prove a theorem, is trial and error, experimentation and guesswork [15].*
   日本語も「人がするのは」にすると合う。
   引用集：https://mathshistory.st-andrews.ac.uk/Biographies/Halmos/quotations/
7. **式の途中での改行。** 「0 / < sᵢ < 1」（9 ページ）、「λ / < 1」（13 ページ）、「1 / ≤ y ≤ 6」（16 ページの表）など。
   → 式全体を数式として組む。

## 4　好み

1. **第 1 節。** 「solved … the construction of convex bodies」は不自然。
   → *the cost with which Oliker and Bertrand solved, by optimal transport, the problem of constructing convex bodies with prescribed curvature*
2. **図 2 の説明。** 「a pair of passes」を、図の中の語に合わせる。
   → *a pair of saddles*
3. **進め方の節。** 「set the course of changing the way of measuring and examining the result」は読みにくい。
   → *decided to change the way of measuring and to study what follows*
4. **進め方の節の終わり。** 今回の確認も書くなら
   → *read by the design and checking roles*

## 5　その後

著者から、11 件すべてを採用し、直した版は commit 432fbc430bc6b7f255bc0df2a86c404a6d3f43fb にある、再確認は要らない、と知らされた。その版は確かめていない。
