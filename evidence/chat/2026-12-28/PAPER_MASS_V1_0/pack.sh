#!/bin/bash
# usage: pack.sh "doi:..."   (after build_all.sh)
set -e
P=/home/claude/p5; A=$P/Spheroid_tilt_v1_0_reproduction; rm -rf $A $A.zip; mkdir -p $A/paper/ja $A/figures; cd /home/claude/tri-ev
get(){ c=$1; d=$2; shift 2; mkdir -p $A/$d; git archive $c "$@" | tar -x -C $A/$d; }
AS=evidence/astra/2026-12-28; CC=evidence/claude_code/2026-12-28; CH=evidence/chat/2026-12-28
get 04a993e 04a993e_design_two_shapes $AS/MASS_THIN_OBLATE_DESIGN
get fd16269 fd16269_check_and_bundle $CC/MASS_THIN_OBLATE_HAND_CHECK $CC/MASS_THIN_OBLATE_T2
get b0c5169 b0c5169_result evidence/codex/2026-12-28/MASS_THIN_OBLATE_T2
get 058d220 058d220_type_of_centre $AS/MASS_CENTRE_SADDLE_DESIGN
get 5c2e2c8 5c2e2c8_design_general_cost $AS/MASS_GENERAL_COST_DESIGN
get 287d2cf 287d2cf_check_general_cost $CC/MASS_GENERAL_COST_CHECK
get 678f5f8 678f5f8_comments_design_role $AS/PAPER_MASS_DRAFT_REVIEW
get 143e469 143e469_comments_implementing_role $CC/PAPER_MASS_DRAFT_V0_1_REVIEW
get 69c7e9c 69c7e9c_audits_rulings_drafts $CH/MASS_PREP $CH/PAPER_MASS_DRAFT
cp /home/claude/tri-ev/$CH/PAPER_MASS_V1_0/REVIEW_EN_AND_FIXES.md $A/paper/
cp $P/figures/figures.py $A/figures/
cp $P/en/Spheroid_tilt_v1_0_EN.{pdf,md,tex} $P/en/header.tex $P/en/p5en_fig*.pdf $A/paper/
cp $P/Spheroid_tilt_v1_0_JA.{pdf,md} $P/head.tex $P/paper5_fig*.pdf $A/paper/ja/
cat > $A/README.md <<M
# Reproduction archive

K. Furuta, *The Sphere and Just One More: Spheroids Whose Centre Stays Stationary When the Density Is Tilted*, v1.0, 2026. ${1:-doi to be assigned}

Every directory whose name begins with seven hexadecimal digits holds files exactly as they are at that commit of <https://github.com/cotaxxxx/bg-triaxial-family>. Most working documents are in Japanese.

| Directory | Content |
|---|---|
| \`paper/\` | the paper (English); \`paper/ja/\` holds the approved Japanese text; \`REVIEW_EN_AND_FIXES.md\` records the last review |
| \`figures/\` | script for the figures (floating point, illustrations only): \`python3 figures.py\` |
| \`04a993e_design_two_shapes/\` | proof that there are exactly two shapes; design of the interval computation |
| \`fd16269_check_and_bundle/\` | independent check of that proof; bundle of the computation: code, checker, tests, frozen hashes |
| \`b0c5169_result/\` | result of the one production run, with the logs |
| \`058d220_type_of_centre/\` | type of the centre, from Paper I |
| \`5c2e2c8_design_general_cost/\` | proofs for general ways of measuring the angle |
| \`287d2cf_check_general_cost/\` | independent check of those proofs |
| \`678f5f8_...\`, \`143e469_...\` | comments on the draft by the design and implementing roles |
| \`69c7e9c_audits_rulings_drafts/\` | audits, rulings, drafts, comments of outside readers |

## Checking the result

The checker uses only the Python standard library. In \`fd16269_check_and_bundle/.../MASS_THIN_OBLATE_T2\`:

    sha256sum -c FROZEN.sha256
    python3 -B check.py <path of b0c5169_result/.../OUT>

It should end with \`CHECK PASS\`. With python-flint 0.9.0 installed, \`python3 -B run.py --test --out NEWDIR\` runs the same programs at the test shapes 1/200 and 1/100, and \`python3 -B rerun.py\` in the top directory of this archive repeats the enclosures at the two production end points and compares them with the record.
M
cat > $A/rerun.py <<'M'
"""Repeat the two production enclosures of J0*S and compare them with the recorded ones.
    python3 -B rerun.py        needs python-flint (tested with 0.9.0)
The approval gate of the bundle guarded the one registered run; this script only repeats it and writes nothing."""
import glob, json, os, sys
top = os.path.dirname(os.path.abspath(__file__))
code = glob.glob(os.path.join(top, "fd16269_*", "**", "MASS_THIN_OBLATE_T2"), recursive=True)[0]
out = glob.glob(os.path.join(top, "b0c5169_*", "**", "OUT"), recursive=True)[0]
sys.path.insert(0, code)
import config as C, check, primary, second
C.unlock()
tab = primary.table()
A = [primary.enclose(l, tab) for l in (C.LEFT, C.RIGHT)]
B = [second.enclose(l) for l in (C.LEFT, C.RIGHT)]
state, notes = check.judge({"nodes": tab[0], "weights": tab[1], "A": A, "B": B}, C.LEFT, C.RIGHT)
print("\n".join(notes)); print("RERUN " + state)
for side, a, b in zip(("left", "right"), A, B):
    for k, r in (("A", a), ("B", b)):
        rec = json.load(open(os.path.join(out, "%s_%s.json" % (k, side))))
        print(k, side, "identical to the record:", json.loads(json.dumps(r)) == rec)
M
cd $A; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
cd $P; find Spheroid_tilt_v1_0_reproduction -exec touch -d '2026-12-29 09:00:00' {} +; find Spheroid_tilt_v1_0_reproduction -type f | sort | zip -X -9 -q Spheroid_tilt_v1_0_reproduction.zip -@
ls -la $A.zip; find $A -type f | wc -l
