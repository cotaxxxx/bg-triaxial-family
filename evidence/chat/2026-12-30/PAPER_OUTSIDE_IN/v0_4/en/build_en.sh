#!/bin/bash
# usage: build_en.sh [version] [doi]
cd /home/claude/p9/en; M=Outside_in_EN
python3 - "${1:-Draft for checking}" "${2:-unpublished}" <<'P'
import re,sys
ja=open('../Outside_in_draft_JA.md').read(); D=re.findall(r'\$\$\n.*?\n\$\$',ja,re.S); assert len(D)==20,len(D)
D=[d.replace('\\text{定数}','\\text{constant}') for d in D]; assert not any(re.search('[぀-ヿ一-龥]',d) for d in D)
s=open('src.md').read(); assert re.findall(r'@@(\d+)',s)==[str(i) for i in range(1,21)]
def put(m):
    d=D[int(m[1])-1]; p=m[2] or ''; b=d[3:-3]; t=re.search(r'\n(\\tag\{\d+\})$',b); tag=t[0] if t else ''; b=b[:len(b)-len(tag)].rstrip()
    return '$$\n'+b+(p if b[-1] not in '.,' else '')+tag+'\n$$'
s=re.sub(r'@@(\d+)([.,]?)',put,s)
refs=ja[ja.index('## 文献'):].replace('## 文献','## References').rstrip().replace('doi:10.','doi:\\allowbreak{}10.')
ab=ja[ja.index('## 要旨')+5:ja.index('## 1 はじめに')].strip()
app='\n\n\\newpage\n\n## Title and abstract in Japanese\n\n\\begingroup\\jafont\\XeTeXlinebreaklocale "ja"\\XeTeXlinebreakskip=0pt plus 1pt\n\n**潰すと、外から中に入ってくる**\n\n**楕円体の停留点の対は、無限の遠くから来て、表面を通り、中心で消える**\n\n'+ab+'\n\n\\endgroup\n'
s=(s.rstrip()+'\n\n'+refs+app).replace('VERSIONPLACEHOLDER',sys.argv[1]).replace('DOIPLACEHOLDER',sys.argv[2]).replace('ENGLISHNOTE',open('note.txt').read().strip())
open('Outside_in_EN.md','w').write(s)
P
python3 ../nobreak.py $M.md $M.nb.md; pandoc $M.nb.md -s -o $M.tex -H header.tex -V geometry:a4paper,margin=25mm -V fontsize=11pt -V "mainfont=DejaVu Serif" -V "monofont=DejaVu Sans Mono" -V colorlinks=true -V linkcolor=black -V urlcolor=blue -f markdown+pipe_tables+tex_math_dollars-auto_identifiers+implicit_figures 2>&1 | tail -3
for k in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error $M.tex >/dev/null || tail -20 $M.log; done
echo missing: $(grep -c "Missing character" $M.log) undefined: $(grep -c undefined $M.log); grep "Missing character" $M.log | sort | uniq -c | head; grep Overfull $M.log | head -20; pdfinfo $M.pdf 2>/dev/null | grep Pages
