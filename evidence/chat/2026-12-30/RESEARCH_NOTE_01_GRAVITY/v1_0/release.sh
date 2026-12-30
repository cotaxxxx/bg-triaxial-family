#!/bin/bash
# usage: release.sh "doi:10.5281/zenodo.NNN"
set -e
P=/home/claude/p10; N=Research_note_01_gravity_v1_0; D="$1"; cd $P
sed "s#^date: .*#date: \"バージョン 1.0 · 2026年12月30日 · $D\"#" Note01_JA.md > ${N}_JA.md
bash build.sh ${N}_JA; bash en/build_en.sh "Version 1.0" "$D"; for e in pdf md tex; do cp en/Note01_EN.$e en/${N}_EN.$e; done
A=$P/${N}_reproduction; rm -rf $A $A.zip; mkdir -p $A/paper/ja/figures $A/programs; cd /home/claude/tri-ev
get(){ c=$1; d=$2; shift 2; mkdir -p $A/$d; git archive $c -- "$@" ':(exclude,glob)**/__pycache__/**' | tar -x -C $A/$d; }
get 1b96902c423795b9a3995b1cd5c25cf4c85c2ce6 1b96902_design_role evidence/codex/2026-12-30/RESEARCH_NOTE_01
get 3c33629ab13e98f6b6b2f2af344bc03fd0bf7127 3c33629_checking_role evidence/claude_code/2026-12-30/RESEARCH_NOTE_01
H=$(git rev-parse HEAD); G=evidence/chat/2026-12-30/RESEARCH_NOTE_01_GRAVITY; get $H ${H:0:7}_audit_requests_drafts $G
cp $G/{gravity_note01,note01_tables,note01_extra,note01_tips,note01_figures}.py $G/note01_extra.log $G/note01_tips.log $G/gravity_note01_speeds.csv $A/programs/
cp $P/en/${N}_EN.{pdf,md,tex} $P/en/header.tex $P/en/note01_en_*.png $A/paper/; cp $P/${N}_JA.{pdf,md} $P/head.tex $P/nobreak.py $A/paper/ja/; cp $P/figures/note01_fig*.png $A/paper/ja/figures/
cat > $A/README.md <<M
# Reproduction archive

K. Furuta, *With Gravity, Balance Points Do Not Stop at a Smooth Boundary. Research Note 01: How the Balance Points of Gravity and Spin Pass through the Surface when the Shape Changes*, v1.0, 2026. $D

This is a research note based on computation in floating point. Proofs are left to specialists.

Every directory whose name begins with seven hexadecimal digits holds files exactly as they are at that commit of <https://github.com/cotaxxxx/bg-triaxial-family>. Most working documents are in Japanese.

| Path | Content |
|---|---|
| \`paper/\` | the note (English); \`paper/ja/\` holds the approved Japanese text |
| \`programs/note01_tables.py\` | the tables of Sections 3 and 4 |
| \`programs/note01_extra.py\` | other spins, density highest in between, the conical tip, the direct sum over 6 million points (output: \`note01_extra.log\`) |
| \`programs/note01_tips.py\` | tips of other sharpness, and formulas (2), (3) against the separate computation (output: \`note01_tips.log\`) |
| \`programs/note01_figures.py\` | all figures: \`python3 note01_figures.py en OUTDIR\` (or \`ja\`; needs the font Noto Sans CJK JP) |
| \`programs/gravity_note01.py\` | gravity of bodies made of similar ellipsoidal layers (used by the others) |
| \`1b96902_design_role/\` | design role: independent computation (ANSWER.md), review of v0.1 (REVIEW.md), final check of v0.5 (FINAL_CHECK.md) |
| \`3c33629_checking_role/\` | checking role: the same |
| \`${H:0:7}_audit_requests_drafts/\` | the audit role's notes, request texts, rulings, drafts v0.1–v0.7, responses to the reviews, the outside reader's report |

Formula numbers in the reviews are those of the drafts: (2), (3), (4) of v0.1–v0.6 are (4), (5), (6) of version 1.0.

The programs need Python 3 with numpy, scipy, mpmath and matplotlib.
M
cd $A; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
cd $P; find ${N}_reproduction -exec touch -d '2026-12-30 12:00:00' {} +; find ${N}_reproduction -type f | sort | zip -X -9 -q ${N}_reproduction.zip -@
ls -la $A.zip; find $A -type f | wc -l
