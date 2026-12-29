#!/bin/bash
# usage: build_en.sh [version] [doi]
cd /home/claude/p7/en; M=Paper_dim_EN; 
python3 - "${1:-Draft for checking}" "${2:-unpublished}" <<'P'
import re,sys
ja=open('../Paper_dim_draft_JA.md').read()
D=re.findall(r'\$\$\n.*?\n\$\$',ja,re.S); assert len(D)==37,len(D)
D=[d.replace('\\text{定数}','\\text{const}').replace('かつ','and') for d in D]
assert not any(re.search('[぀-ヿ一-龥]',d) for d in D)
s=open('src1.md').read()+open('src2.md').read(); used=re.findall(r'@@(\d+)',s); assert used==[str(i) for i in range(1,38)],used
s=re.sub(r'@@(\d+)',lambda m:D[int(m[1])-1],s)
refs=ja[ja.index('## 文献'):].replace('## 文献','## References').rstrip()
refs=refs.replace('doi:10.','doi:\\allowbreak{}10.').replace('10.1112/S','10.1112/\\allowbreak{}S')
ab=ja[ja.index('## 要旨')+5:ja.index('## 1 はじめに')].strip()
app='\n\n\\newpage\n\n## Appendix. Title and abstract in Japanese\n\n\\begingroup\\jafont\\XeTeXlinebreaklocale "ja"\\XeTeXlinebreakskip=0pt plus 1pt\n\n**次元を一つ上げると、二つ増える**\n\n**対数で測った角度と、すべての次元の楕円体の停留点**\n\n'+ab+'\n\n\\endgroup\n'
note='This English version was translated from the approved Japanese text by the audit role and read by the design and checking roles.'
s=(s.rstrip()+'\n\n'+refs+app).replace('VERSIONPLACEHOLDER',sys.argv[1]).replace('DOIPLACEHOLDER',sys.argv[2]).replace('ENGLISHNOTE',note)
open('Paper_dim_EN.md','w').write(s)
P
python3 ../nobreak.py $M.md $M.nb.md; pandoc $M.nb.md -s -o $M.tex -H header.tex -V geometry:a4paper,margin=25mm -V fontsize=11pt -V "mainfont=DejaVu Serif" -V "monofont=DejaVu Sans Mono" -V colorlinks=true -V linkcolor=black -V urlcolor=blue --toc --toc-depth=2 -f markdown+pipe_tables+tex_math_dollars-auto_identifiers+implicit_figures 2>&1 | tail -3
for k in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error $M.tex >/dev/null || tail -20 $M.log; done
echo missing: $(grep -c "Missing character" $M.log) undefined: $(grep -c undefined $M.log); grep "Missing character" $M.log | sort | uniq -c | head; grep Overfull $M.log | head -20; pdfinfo $M.pdf 2>/dev/null | grep Pages
