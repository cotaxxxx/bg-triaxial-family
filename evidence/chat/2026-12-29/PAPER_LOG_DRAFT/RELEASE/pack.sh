#!/bin/bash
# usage: pack.sh "doi:..." [commit of the English review, 40 digits]   (after build_all.sh)
set -e
P=/home/claude/p6; N=Log_ruler_v1_0; A=$P/${N}_reproduction; rm -rf $A $A.zip; mkdir -p $A/paper/ja $A/figures; cd /home/claude/tri-ev
get(){ c=$1; d=$2; shift 2; mkdir -p $A/$d; git archive $c "$@" | tar -x -C $A/$d; }
AS=evidence/astra/2026-12-29; CC=evidence/claude_code/2026-12-29; CH=evidence/chat/2026-12-29
get 6006d00a 6006d00_proof_spheroids $AS/LOG_COST_SPHEROID_DESIGN
get 67c60432 67c6043_check_spheroids $CC/LOG_COST_SPHEROID_CHECK
get 86156645 8615664_proof_triaxial $AS/LOG_COST_TRIAXIAL_DESIGN
get 5e91d66c 5e91d66_check_triaxial $CC/LOG_COST_TRIAXIAL_CHECK
get 94f9163c 94f9163_proof_plane $AS/LOG_COST_PLANE_DESIGN
get 9633515e 9633515_proof_plane_audit_role $CH/ENTROPY_PREP/NOTE_LITERATURE_AND_PLANE_ELLIPSE.md
get 354040bd 354040b_review_v0_3_design_role $AS/PAPER_LOG_DRAFT_REVIEW_V0_3
get 04e2b9e4 04e2b9e_review_v0_3_checking_role $CC/PAPER_LOG_DRAFT_V03_REVIEW
get 3e1bd59b 3e1bd59_check_v0_4_changes $CC/PAPER_LOG_DRAFT_V04_CHECK
[ -n "$2" ] && get $2 ${2:0:7}_review_english $CC/PAPER_LOG_EN_REVIEW
H=$(git rev-parse HEAD); get $H ${H:0:7}_audits_rulings_drafts $CH/ENTROPY_PREP $CH/PAPER_LOG_DRAFT
cp $P/figures/figures.py $P/figures/figures_en.py $A/figures/
cp $P/en/${N}_EN.{pdf,md,tex} $P/en/header.tex $P/en/p6en_fig*.pdf $A/paper/
cp $P/${N}_JA.{pdf,md} $P/head.tex $P/nobreak.py $P/paper6_fig*.pdf $A/paper/ja/
cat > $A/README.md <<M
# Reproduction archive

K. Furuta, *The Ruler That Untangles: Measure the Angle by a Logarithm, and the Stationary Points of an Ellipsoid Can Be Counted by Hand*, v1.0, 2026. ${1:-doi to be assigned}

All proofs in the paper are by hand. This archive holds the working record behind them; no computation is needed for the theorems.

Every directory whose name begins with seven hexadecimal digits holds files exactly as they are at that commit of <https://github.com/cotaxxxx/bg-triaxial-family>. Most working documents are in Japanese.

| Directory | Content |
|---|---|
| \`paper/\` | the paper (English); \`paper/ja/\` holds the approved Japanese text |
| \`figures/\` | scripts for the figures and the approximate values (floating point, illustrations only): \`python3 figures_en.py\` (English), \`python3 figures.py\` (Japanese) |
| \`6006d00_proof_spheroids/\`, \`67c6043_check_spheroids/\` | proof for spheroids and its independent check |
| \`8615664_proof_triaxial/\`, \`5e91d66_check_triaxial/\` | proof for triaxial ellipsoids and its independent check |
| \`94f9163_proof_plane/\`, \`9633515_proof_plane_audit_role/\` | two separate proofs for the ellipse in the plane |
| \`354040b_...\`, \`04e2b9e_...\`, \`3e1bd59_...\` | reviews of the drafts by the design and checking roles |
| \`*_review_english/\` | review of the English version by the checking role |
| \`${H:0:7}_audits_rulings_drafts/\` | first trial, audits, rulings, requests, drafts, comments of outside readers |

The \`.py\` files in the check directories are auxiliary floating-point checks; the \`.out\` files are their recorded output.
M
cd $A; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
cd $P; find ${N}_reproduction -exec touch -d '2026-12-29 09:00:00' {} +; find ${N}_reproduction -type f | sort | zip -X -9 -q ${N}_reproduction.zip -@
ls -la $A.zip; find $A -type f | wc -l
