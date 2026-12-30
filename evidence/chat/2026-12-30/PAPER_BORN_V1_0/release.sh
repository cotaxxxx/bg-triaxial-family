#!/bin/bash
# usage: release.sh "doi:10.5281/zenodo.NNN"
set -e
P=/home/claude/p11; N=Born_on_the_surface_v1_0; D="$1"; cd $P
sed "s#^date: .*#date: \"バージョン 1.0 · 2026年12月30日 · $D\"#" Born_JA.md > ${N}_JA.md
bash build.sh ${N}_JA; bash en/build_en.sh "Version 1.0" "$D"; for e in pdf md tex; do cp en/Born_EN.$e en/${N}_EN.$e; done
A=$P/${N}_reproduction; rm -rf $A $A.zip; mkdir -p $A/paper/ja/figures $A/programs; cd /home/claude/tri-ev
get(){ c=$1; d=$2; shift 2; mkdir -p $A/$d; git archive $c -- "$@" ':(exclude,glob)**/__pycache__/**' | tar -x -C $A/$d; }
E=evidence/codex/2026-12-30; F=evidence/claude_code/2026-12-30
for c in 93bf684 eb72663 6b60a27 d6769b9 42227a4 6659011; do get $c $c"_design_role" $(git ls-tree --name-only $c $E/ | grep BORN); done
for c in f16d924 4f2b940 a81dfe9 8248462 43bb1f1 dae81ac; do get $c $c"_checking_role" $(git ls-tree --name-only $c $F/ | grep BORN); done
get 5856250d7badcccb9ff1f2c3c8709870bf0390d2 5856250_literature evidence/dig/2026-12-30/BORN_LITERATURE
H=$(git rev-parse HEAD); G=evidence/chat/2026-12-30; U=$G/UNSEEN_SHAPE; get $H ${H:0:7}_audit_requests_drafts $U $G/BORN_DRAFT
cp $U/{born_axis,tracks,other_shapes,tetra_family,make_figures}.py $U/{born_axis,other_shapes,tetra_family}.log $U/tracks.csv $A/programs/
cp $P/en/${N}_EN.{pdf,md,tex} $P/en/header.tex $P/en/fig?_EN.png $A/paper/; cp $P/${N}_JA.{pdf,md} $P/head.tex $P/nobreak.py $A/paper/ja/; cp $P/figures/fig?_JA.png $A/paper/ja/figures/
cat > $A/README.md <<M
# Reproduction archive

K. Furuta, *Born on the Surface, Parting Inside and Out: What a Stationary Point Does at the Surface Is Decided by How Flat the Surface Is*, v1.0, 2026. $D

Every directory whose name begins with seven hexadecimal digits holds files exactly as they are at that commit of <https://github.com/cotaxxxx/bg-triaxial-family>. Most working documents are in Japanese.

| Path | Content |
|---|---|
| \`paper/\` | the paper (English); \`paper/ja/\` holds the approved Japanese text |
| \`programs/born_axis.py\` | the slope on the axis of K_p, and the values p* and p1 (output: \`born_axis.log\`) |
| \`programs/tracks.py\` | the paths of the stationary points (output: \`tracks.csv\`) |
| \`programs/other_shapes.py\`, \`programs/tetra_family.py\` | boxes, cylinders and the regular tetrahedron, Table 2 (outputs: the \`.log\` files) |
| \`programs/make_figures.py\` | the figures (arguments: JA or EN, output folder) |
| \`93bf684_design_role/\`, \`f16d924_checking_role/\` | first task (Theorems 1 to 3): the independent answers of the two roles |
| \`eb72663_design_role/\`, \`4f2b940_checking_role/\` | the same, with the comparisons written afterwards |
| \`6b60a27_design_role/\`, \`a81dfe9_checking_role/\` | second task (Theorems 4 and 5): the independent answers |
| \`d6769b9_design_role/\`, \`8248462_checking_role/\` | the same, with the comparisons |
| \`42227a4_design_role/\`, \`43bb1f1_checking_role/\` | reviews of draft 0.3 |
| \`6659011_design_role/\`, \`dae81ac_checking_role/\` | final checks of draft 0.5 |
| \`5856250_literature/\` | search for earlier work |
| \`${H:0:7}_audit_requests_drafts/\` | the audit role's notes, request texts, rulings, the last draft, responses to the reviews, the outside reader's report |

What is proved by hand, what by interval arithmetic and what is only computed in floating point is listed in Section 9 of the paper. The earlier notes of the audit role contain statements that were later corrected; the paper is the final text.

The programs need Python 3 with numpy, scipy, mpmath and matplotlib.
M
cd $A; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
cd $P; find ${N}_reproduction -exec touch -d '2026-12-30 12:00:00' {} +; find ${N}_reproduction -type f | sort | zip -X -9 -q ${N}_reproduction.zip -@
ls -la $A.zip; find $A -type f | wc -l
