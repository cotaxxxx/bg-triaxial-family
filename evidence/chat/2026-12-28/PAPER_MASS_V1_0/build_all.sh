#!/bin/bash
# usage: build_all.sh ["doi:10.5281/zenodo.NNN"] ["doi of Paper IV"]
cd /home/claude/p5; N=Spheroid_tilt_v1_0
sed "s#DOIPLACEHOLDER#${1:-DOI は登録時に付ける}#; s#P4DOI#${2:-doi は公開時に付ける}#" Paper_V_JA.src.md > ${N}_JA.md; bash build.sh ${N}_JA 2>&1 | grep -v Syntax
cd en; cp ../figures/p5en_fig*.pdf .; cp /home/claude/p4/en/header.tex .
grep -q newunicodechar{κ} header.tex || true
python3 - "${1:-doi to be assigned}" "${2:-doi to be assigned}" <<'P'
import sys
ja=open('../Paper_V_JA.src.md').read()
refs=ja[ja.index('## 文献'):].replace('## 文献','## References').rstrip().replace('doi:10.5281/zenodo.25695235','doi:\\allowbreak{}10.5281/zenodo.25695235')
ab=ja[ja.index('## 要旨')+5:ja.index('## 1 はじめに')].strip()
app='\n\n\\newpage\n\n## Appendix. Title and abstract in Japanese\n\n\\begingroup\\jafont\\XeTeXlinebreaklocale "ja"\\XeTeXlinebreakskip=0pt plus 1pt\n\n**球と、もう一つだけ**\n\n**密度を片寄せても中心が動かない回転楕円体**\n\n'+ab+'\n\n\\endgroup\n'
open('Spheroid_tilt_v1_0_EN.md','w').write((open('body.md').read().rstrip()+'\n\n'+refs+app).replace('DOIPLACEHOLDER',sys.argv[1]).replace('P4DOI',sys.argv[2]))
P
M=${N}_EN
pandoc $M.md -s -o $M.tex -H header.tex -V geometry:a4paper,margin=25mm -V fontsize=11pt -V "mainfont=DejaVu Serif" -V "monofont=DejaVu Sans Mono" -V colorlinks=true -V linkcolor=black -V urlcolor=blue --toc --toc-depth=2 -f markdown+pipe_tables+tex_math_dollars-auto_identifiers+implicit_figures 2>&1 | tail -3
for k in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error $M.tex >/dev/null || tail -20 $M.log; done
echo missing: $(grep -c "Missing character" $M.log) undefined: $(grep -c undefined $M.log); grep "Missing character" $M.log | sort | uniq -c | head; grep Overfull $M.log | head; pdfinfo $M.pdf | grep Pages
