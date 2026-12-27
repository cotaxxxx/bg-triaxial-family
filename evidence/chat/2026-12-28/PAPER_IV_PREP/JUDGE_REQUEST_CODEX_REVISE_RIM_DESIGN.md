# 依頼：縁の設計の改訂（ChatGPT Codex）

2026-12-28 ｜ もとの設計 `17cbd09d2a85f3c0a5faef5b18c159bfcbbff1b9`

## 読むもの
- Claude Code の枝 `claude-code/paper-iv-rim-review-20261228`、commit `1605b2ec8f5f974d18dba0b28b680802a70f4ad8` の `evidence/claude_code/2026-12-28/PAPER_IV_RIM_DESIGN_REVIEW/` にある `REVIEW.md`（§0、§5、§6、§8）と `HANDOFF_BOUND_B.md`
- このフォルダの `CHAT_AUDIT_RIM_REVIEW_1605b2e.md` と、`CHAT_AUDIT_RIM_DESIGN_17cbd09.md` の末尾の訂正

## してほしいこと
1. `REVIEW.md` §0 の必須の直し1〜4を設計に入れる。
2. 上界 (B) と 32×14×19 = 8,512 点の表を設計に採り入れる。(B) は監査が一度導き直している。写す前に自分でも確かめ、違うと思えばそう書く。
3. 判定線 −1/128 は変えない。節点の許容誤差は 2⁻¹⁴、角積分の予算は節点あたり 2⁻¹⁶ とする。
4. 本走の前の小さな試しの中身を決める。どの節点を何点流し、何を測るか、続けるか止めるかの基準。形の端と薄い形を含める。
5. もとからの変更点の一覧を、改訂版の先頭に置く。§6.1 の T_x>0、T_y<0 の根拠は、(R) のままでも論文 II の定理 1 でもよい。C>0 は根拠にならない。

## 制約
計算は流さない。コードは書かない（実装は Claude Code）。自分の新しい枝に `evidence/astra/2026-12-28/PAPER_IV_RIM_DESIGN/DESIGN_V2.md` として push する。もとの `DESIGN.md` は変えない。main、STATE、`evidence/triaxial-chat` には push しない。`chat_checks` は開かない。

## そのあと
Claude Code が変更点だけを確かめ、監査が見て、Judge が採否を決める。それから実装に入る。
