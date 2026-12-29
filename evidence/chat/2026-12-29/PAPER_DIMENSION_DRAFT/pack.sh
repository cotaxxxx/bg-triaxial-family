#!/bin/bash
# usage: pack.sh "doi:..." <EN review commit, checking role> <EN review commit, design role>   ("-" if none)
set -e
P=/home/claude/p7; N=Two_more_one_island_v1_0; A=$P/${N}_reproduction; rm -rf $A $A.zip; mkdir -p $A/paper/ja $A/figures; cd /home/claude/tri-ev
get(){ c=$1; d=$2; shift 2; mkdir -p $A/$d; git archive $c "$@" | tar -x -C $A/$d; }
AS=evidence/astra/2026-12-29; CC=evidence/claude_code/2026-12-29; CH=evidence/chat/2026-12-29
get 628af801 628af80_design $AS/LOG_COST_DIMENSION_DESIGN
get 1aab7776 1aab777_answer_before_opening $CC/LOG_COST_DIMENSION_CHECK
get 368cac5c 368cac5_check_design $CC/LOG_COST_DIMENSION_CHECK
get ef7cd080 ef7cd08_review_v0_2_checking_role $CC/DIMENSION_DRAFT_REVIEW
get a7337933 a733793_review_section7_checking_role $CC/PAPER_DIMENSION_SECTION7_V0_4
get b43a4aaa b43a4aa_check_theorem6_and_english_checking_role $CC/PAPER_DIMENSION_EN_REVIEW
get 2beab761 2beab76_check_proposition2_checking_role $CC/PAPER_DIMENSION_PROPOSITION2
get 9c49a812 9c49a81_check_theorem7_checking_role $CC/PAPER_DIMENSION_ISLAND_COUNT
[ -n "$2" ] && [ "$2" != - ] && get $2 ${2:0:7}_review_english_checking_role $CC/PAPER_DIMENSION_EN_REVIEW
[ -n "$3" ] && [ "$3" != - ] && get $3 ${3:0:7}_review_english_design_role $AS/PAPER_DIMENSION_EN_REVIEW
H=$(git rev-parse HEAD); get $H ${H:0:7}_audits_rulings_drafts $CH/DIMENSION_PREP $CH/PAPER_DIMENSION_DRAFT $CH/SHAPE_FLOW_PREP/MAX_COUNT_REGION_PROOF_CODEX_AS_RECEIVED.md
cp $P/figures/figures.py $P/figures/figures_en.py $A/figures/
cp $P/en/${N}_EN.{pdf,md,tex} $P/en/header.tex $P/en/p7en_fig*.pdf $A/paper/
mkdir -p $A/paper/ja/figures; cp $P/${N}_JA.{pdf,md} $P/head.tex $P/nobreak.py $A/paper/ja/; cp $P/figures/paper7_fig*.pdf $A/paper/ja/figures/
cat > $A/README.md <<M
# Reproduction archive

K. Furuta, *Two More Points Each Time, Still One Island: Stationary Points of Ellipsoids in Every Dimension, and the Shapes with the Most of Them*, v1.0, 2026. ${1:-doi to be assigned}

All proofs in the paper are by hand. This archive holds the working record behind them; no computation is needed for the theorems.

Every directory whose name begins with seven hexadecimal digits holds files exactly as they are at that commit of <https://github.com/cotaxxxx/bg-triaxial-family>. Most working documents are in Japanese.

| Directory | Content |
|---|---|
| \`paper/\` | the paper (English); \`paper/ja/\` holds the approved Japanese text |
| \`figures/\` | scripts for the figures and the approximate values (floating point, illustrations only): \`python3 figures_en.py\` (English), \`python3 figures.py\` (Japanese) |
| \`628af80_design/\` | the first complete proof (design role) |
| \`1aab777_answer_before_opening/\` | answer of the checking role, recorded before opening the design; formula (3) of the paper is here |
| \`368cac5_check_design/\` | independent check of the design |
| \`ef7cd08_...\`, \`a733793_...\`, \`b43a4aa_...\`, \`2beab76_...\`, \`9c49a81_...\` | reviews of the drafts by the checking role |
| \`*_review_english_*/\` | reviews of the English version |
| \`${H:0:7}_audits_rulings_drafts/\` | first trial, audits, rulings, requests, drafts, the design role's reviews with the proofs of Theorems 5, 6 and 7 (the lower bound of Theorem 7 was Proposition 2 in earlier drafts), comments of outside readers |

The \`.py\` files in the check directories are auxiliary floating-point checks; the \`.log\` files are their recorded output.
M
cd $A; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
cd $P; find ${N}_reproduction -exec touch -d '2026-12-30 09:00:00' {} +; find ${N}_reproduction -type f | sort | zip -X -9 -q ${N}_reproduction.zip -@
ls -la $A.zip; find $A -type f | wc -l
