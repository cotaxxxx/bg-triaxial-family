#!/bin/bash
# usage: build_all.sh "doi:10.5281/zenodo.NNN"
set -e
cd /home/claude/p7; N=Two_more_one_island_v1_0; D="${1:-DOI は登録時に付ける}"; DE="${1:-DOI to be assigned}"
sed "s#^date: .*#date: \"バージョン 1.0 · 2026年12月30日 · $D\"#" Paper_dim_draft_JA.md > ${N}_JA.md
bash build.sh ${N}_JA 2>&1 | grep -v Syntax || true
cd en; bash build_en.sh "Version 1.0" "$DE" 2>&1 | grep -v 'Syntax\|Overfull' || true
cp Paper_dim_EN.pdf ${N}_EN.pdf; cp Paper_dim_EN.md ${N}_EN.md; cp Paper_dim_EN.tex ${N}_EN.tex
