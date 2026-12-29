#!/bin/bash
# usage: build_all.sh "doi:10.5281/zenodo.NNN"
set -e
cd /home/claude/p8; N=Way_back_to_the_ball_v1_0; D="$1"
sed "s#^date: .*#date: \"バージョン 1.0 · 2026年12月30日 · $D\"#" Way_back_draft_JA.md > ${N}_JA.md
bash build.sh ${N}_JA
cd en; bash build_en.sh "Version 1.0" "$D"; for e in pdf md tex; do cp Way_back_EN.$e ${N}_EN.$e; done
