#!/bin/bash
# usage: build_all.sh "doi:10.5281/zenodo.NNN"
set -e
cd /home/claude/p9; N=Squeeze_it_outside_in_v1_0; D="$1"
sed "s#^date: .*#date: \"バージョン 1.0 · 2026年12月30日 · $D\"#" Outside_in_draft_JA.md > ${N}_JA.md
bash build.sh ${N}_JA
bash en/build_en.sh "Version 1.0" "$D"; cd en; for e in pdf md tex; do cp Outside_in_EN.$e ${N}_EN.$e; done
