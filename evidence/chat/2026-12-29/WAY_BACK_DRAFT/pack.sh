#!/bin/bash
# usage: pack.sh "doi:..."
set -e
P=/home/claude/p8; N=Way_back_to_the_ball_v1_0; A=$P/${N}_reproduction; rm -rf $A $A.zip; mkdir -p $A/paper/ja/figures $A/figures; cd /home/claude/tri-ev
get(){ c=$1; d=$2; shift 2; mkdir -p $A/$d; git archive $c "$@" | tar -x -C $A/$d; }
AS=evidence/astra; CC=evidence/claude_code; CH=evidence/chat/2026-12-29
get 86f41043 86f4104_design $AS/2026-12-29/WAY_BACK_DESIGN
get 1c5252bb 1c5252b_answer_before_opening $CC/2026-12-29/WAY_BACK_CHECK
get 17de6a1a 17de6a1_check_design $CC/2026-12-29/WAY_BACK_CHECK
get e9a2619a e9a2619_review_v0_2_checking_role $CC/2026-12-29/WAY_BACK_DRAFT_REVIEW
get 9c335173 9c33517_check_v0_3_checking_role $CC/2026-12-29/WAY_BACK_DRAFT_REVIEW
get 25b15dd9 25b15dd_check_section8_checking_role $CC/2026-12-29/WAY_BACK_SECTION8
get fb55a86c fb55a86_check_v0_9_other_conversation $CC/2026-12-29/WAY_BACK_V0_9
get bde58e11 bde58e1_check_proposition2_other_conversation $CC/2026-12-29/WAY_BACK_PROP2
get 506e715b 506e715_check_v0_10_design_role $AS/2026-12-29/WAY_BACK_V0_10
get 27061075 2706107_review_english_other_conversation $CC/2026-12-30/WAY_BACK_EN_REVIEW
get 39b1b115 39b1b11_review_english_design_role $AS/2026-12-30/WAY_BACK_EN_REVIEW
H=$(git rev-parse HEAD); get $H ${H:0:7}_audits_rulings_drafts $CH/SHAPE_FLOW_PREP $CH/WAY_BACK_DRAFT
cp $P/figures/figures.py $P/figures/figures_en.py $A/figures/
cp $P/en/${N}_EN.{pdf,md,tex} $P/en/header.tex $P/en/wb_en_fig*.pdf $A/paper/
cp $P/${N}_JA.{pdf,md} $P/head.tex $P/nobreak.py $A/paper/ja/; cp $P/figures/wb_fig*.pdf $A/paper/ja/figures/
cat > $A/README.md <<M
# Reproduction archive

K. Furuta, *The Way Back to the Ball: Once a Pair of Stationary Points of an Ellipsoid Vanishes, It Never Returns*, v1.0, 2026. $1

All proofs in the paper are by hand. This archive holds the working record behind them; no computation is needed for the theorems.

Every directory whose name begins with seven hexadecimal digits holds files exactly as they are at that commit of <https://github.com/cotaxxxx/bg-triaxial-family>. Most working documents are in Japanese.

| Directory | Content |
|---|---|
| \`paper/\` | the paper (English); \`paper/ja/\` holds the approved Japanese text |
| \`figures/\` | scripts for the figures (floating point, illustrations only): \`python3 figures_en.py\` (English), \`python3 figures.py\` (Japanese; needs the font Noto Sans CJK JP) |
| \`86f4104_design/\` | the first proof in all dimensions (design role) |
| \`1c5252b_answer_before_opening/\` | answer of the checking role, recorded before opening the design |
| \`17de6a1_check_design/\` | independent check of the design |
| \`e9a2619_...\`, \`9c33517_...\`, \`25b15dd_...\` | reviews of the drafts by the checking role |
| \`fb55a86_...\`, \`bde58e1_...\` | checks by a Claude in another conversation, with Proposition 3 and a second proof of the sign in Proposition 2 |
| \`506e715_check_v0_10_design_role/\` | check of Theorem 5, Proposition 3 and the metric by the design role |
| \`*_review_english_*/\` | reviews of the English version |
| \`${H:0:7}_audits_rulings_drafts/\` | request for the design, trials, audits, rulings, requests, responses, drafts, the design role's reviews with the proofs of Proposition 2 and Theorem 6, notes on the literature, comments of outside readers |

The \`.py\` files in the check directories are auxiliary floating-point checks; the \`.log\` files are their recorded output.
M
cd $A; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
cd $P; find ${N}_reproduction -exec touch -d '2026-12-30 09:00:00' {} +; find ${N}_reproduction -type f | sort | zip -X -9 -q ${N}_reproduction.zip -@
ls -la $A.zip; find $A -type f | wc -l
