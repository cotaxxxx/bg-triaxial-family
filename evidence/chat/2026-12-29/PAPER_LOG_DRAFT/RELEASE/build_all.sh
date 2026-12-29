#!/bin/bash
# usage: build_all.sh "doi:10.5281/zenodo.NNN"   (approved Japanese text + reviewed English text -> release files)
set -e
cd /home/claude/p6; N=Log_ruler_v1_0; D="${1:-DOI は登録時に付ける}"
sed "s#^date: .*#date: \"バージョン 1.0 · 2026年12月29日 · $D\"#" Paper_log_draft_JA.md > ${N}_JA.md
bash build.sh ${N}_JA 2>&1 | grep -v Syntax || true
cd en; bash build_en.sh "Version 1.0" "$D" 2>&1 | grep -v Syntax || true
cp Paper_log_EN.pdf ${N}_EN.pdf; cp Paper_log_EN.md ${N}_EN.md; cp Paper_log_EN.tex ${N}_EN.tex
