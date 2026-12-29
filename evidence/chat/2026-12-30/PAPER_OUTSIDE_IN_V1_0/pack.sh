#!/bin/bash
# usage: pack.sh "doi:..."
set -e
P=/home/claude/p9; N=Squeeze_it_outside_in_v1_0; A=$P/${N}_reproduction; rm -rf $A $A.zip; mkdir -p $A/paper/ja/figures $A/figures; cd /home/claude/tri-ev
X=':(exclude,glob)**/__pycache__/**'
get(){ c=$1; d=$2; shift 2; mkdir -p $A/$d; git archive $c -- "$@" "$X" | tar -x -C $A/$d; }
CX=evidence/codex/2026-12-30; CC=evidence/claude_code/2026-12-30; C9=evidence/chat/2026-12-29/SEED_SURFACE_INSIDE_OUTSIDE; C0=evidence/chat/2026-12-30
get 7178d9b5 7178d9b_theorem1_design_role $CX/UNIQUE_EXTENSION
get ce6b8589 ce6b858_theorem1_checking_role $CC/UNIQUE_EXTENSION
get 926075ef 926075e_theorem3_and_dimensions_design_role $CX/ONE_PAIR
get e0ba05d3 e0ba05d_theorem3_and_dimensions_checking_role $CC/ONE_PAIR
get 9c8558b2 9c8558b_theorems2_4_reviews_design_role $CX/OUTSIDE_IN_REVIEW
get b3ac6eef b3ac6ee_theorems2_4_reviews_checking_role $CC/OUTSIDE_IN_REVIEW
H=$(git rev-parse HEAD); get $H ${H:0:7}_audit_requests_drafts $C9/NOTE_AT_THE_SURFACE.md $C9/NOTE_LITERATURE_OUTSIDE.md $C9/NOTE_ONE_PAIR_PER_AXIS.md $C9/NOTE_UNIQUE_EXTENSION.md $C0/REQUEST_UNIQUE_EXTENSION $C0/REQUEST_ONE_PAIR $C0/PAPER_OUTSIDE_IN $C0/JUDGE_DECISION_BACK_FRONT.md $C0/PERPLEXITY_OUTSIDE/REQUEST.md
cp $P/figures/figures.py $P/en/figures_en.py $A/figures/
cp $P/en/${N}_EN.{pdf,md,tex} $P/en/header.tex $P/en/oi_en_fig*.pdf $A/paper/
cp $P/${N}_JA.{pdf,md} $P/head.tex $P/nobreak.py $A/paper/ja/; cp $P/figures/oi_fig*.pdf $A/paper/ja/figures/
cat > $A/README.md <<M
# Reproduction archive

K. Furuta, *Squeeze It, and They Come In from Outside: A Pair of Stationary Points of an Ellipsoid Comes from Infinity, Passes through the Surface, and Vanishes at the Centre*, v1.0, 2026. $1

All proofs in the paper are by hand. This archive holds the working record behind them; no computation is needed for the theorems.

Every directory whose name begins with seven hexadecimal digits holds files exactly as they are at that commit of <https://github.com/cotaxxxx/bg-triaxial-family>. The answers recorded first (ANSWER.md) are unchanged from the earlier commits listed in the paper. Most working documents are in Japanese.

| Directory | Content |
|---|---|
| \`paper/\` | the paper (English); \`paper/ja/\` holds the approved Japanese text |
| \`figures/\` | scripts for the figures (floating point, illustrations only): \`python3 figures_en.py\` (English), \`python3 figures.py\` (Japanese; needs the font Noto Sans CJK JP) |
| \`7178d9b_...\`, \`ce6b858_...\` | Theorem 1: independent answers of the design role and the checking role, and their comparisons with the audit role's proof |
| \`926075e_...\`, \`e0ba05d_...\` | Theorem 3 and other dimensions: the same. The proof for four and more dimensions (number of pairs and condition for their existence) is in Section 6 of the design role's ANSWER.md |
| \`9c8558b_...\`, \`b3ac6ee_...\` | Proposition 1, Theorem 2 (a) and Theorem 4: independent answers of the two roles; their reviews of draft v0.2 (REVIEW.md; the design role's holds the path and speed in Section 8) and checks of v0.4 in Japanese and English |
| \`${H:0:7}_audit_requests_drafts/\` | the audit role's first proofs, request texts, comparisons, rulings, drafts, responses to the reviews, notes on the literature |

The \`.py\` files in the check directories are auxiliary floating-point checks; the \`.log\` files are their recorded output.
M
cd $A; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
cd $P; find ${N}_reproduction -exec touch -d '2026-12-30 12:00:00' {} +; find ${N}_reproduction -type f | sort | zip -X -9 -q ${N}_reproduction.zip -@
ls -la $A.zip; find $A -type f | wc -l
