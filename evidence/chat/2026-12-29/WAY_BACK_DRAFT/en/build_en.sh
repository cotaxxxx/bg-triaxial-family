#!/bin/bash
# usage: build_en.sh [version] [doi]
cd /home/claude/p8/en; M=Way_back_EN
python3 - "${1:-Draft for checking}" "${2:-unpublished}" <<'P'
import re,sys
ja=open('../Way_back_draft_JA.md').read()
D=re.findall(r'\$\$\n.*?\n\$\$',ja,re.S); assert len(D)==49,len(D)
assert not any(re.search('[぀-ヿ一-龥]',d) for d in D)
s=open('src1.md').read()+open('src2.md').read(); used=re.findall(r'@@(\d+)',s); assert used==[str(i) for i in range(1,50)],used
def put(m):
    d=D[int(m[1])-1]; p=m[2] or ''; b=d[3:-3]; t=re.search(r'\n(\\tag\{\d+\})$',b); tag=t[0] if t else ''; b=b[:len(b)-len(tag)].rstrip()
    end='\\end{aligned}'
    if p and b.endswith(end): b=b[:-len(end)]+p+end
    elif p and b[-1] not in '.,': b+=p
    elif p and b[-1]!=p: b=b[:-1]+p
    return '$$\n'+b+tag+'\n$$'
s=re.sub(r'@@(\d+)([.,]?)',put,s); s=s.replace('\n$$ ∎','\\qquad\\rule{0.55em}{0.55em}\n$$')
refs=ja[ja.index('## 文献'):].replace('## 文献','## References').rstrip().replace('doi:10.','doi:\\allowbreak{}10.')
ab=ja[ja.index('## 要旨')+5:ja.index('## 1 はじめに')].strip()
app='\n\n\\newpage\n\n## Title and abstract in Japanese\n\n\\begingroup\\jafont\\XeTeXlinebreaklocale "ja"\\XeTeXlinebreakskip=0pt plus 1pt\n\n**球への帰り道**\n\n**楕円体の停留点の対は、一度消えたら、もう戻らない**\n\n'+ab+'\n\n\\endgroup\n'
note=open('note.txt').read().strip()
s=(s.rstrip()+'\n\n'+refs+app).replace('VERSIONPLACEHOLDER',sys.argv[1]).replace('DOIPLACEHOLDER',sys.argv[2]).replace('ENGLISHNOTE',note)
open('Way_back_EN.md','w').write(s)
P
python3 ../nobreak.py $M.md $M.nb.md; pandoc $M.nb.md -s -o $M.tex -H header.tex -V geometry:a4paper,margin=25mm -V fontsize=11pt -V "mainfont=DejaVu Serif" -V "monofont=DejaVu Sans Mono" -V colorlinks=true -V linkcolor=black -V urlcolor=blue -f markdown+pipe_tables+tex_math_dollars-auto_identifiers+implicit_figures 2>&1 | tail -3
for k in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error $M.tex >/dev/null || tail -20 $M.log; done
echo missing: $(grep -c "Missing character" $M.log) undefined: $(grep -c undefined $M.log); grep "Missing character" $M.log | sort | uniq -c | head; grep Overfull $M.log | head -20; pdfinfo $M.pdf 2>/dev/null | grep Pages
