#!/bin/bash
# usage: build_en.sh [version] [doi]
cd /home/claude/p10/en; M=Note01_EN
python3 - "${1:-Draft v0.7}" "${2:-unpublished}" <<'P'
import re,sys
ja=open('../Note01_JA.md').read(); D=[d for d in re.findall(r'\$\$\n.*?\n\$\$',ja,re.S) if 'tag{' in d]; assert len(D)==6,len(D)
for a,b in (('速さ','speed'),('内','in'),('外','out')): D=[d.replace('\\text{%s}'%a,'\\text{%s}'%b) for d in D]
assert not any(re.search('[぀-ヿ一-龥]',d) for d in D)
s=open('src.md').read()
def put(m):
    d=D[int(m[1])-1]; b=d[3:-3]; t=re.search(r'\n(\\tag\{\d+\})$',b); tag=t[0]; b=b[:len(b)-len(tag)].rstrip(); return '$$\n'+b+(m[2] or '')+tag+'\n$$'
s=re.sub(r'@@(\d+)([.,]?)',put,s)
refs=ja[ja.index('## 文献'):].replace('## 文献','## References').rstrip().replace('doi:10.','doi:\\allowbreak{}10.').replace('CELE.0000','CELE.\\allowbreak{}0000').replace('rspa.2016','rspa.\\allowbreak{}2016')
ab=ja[ja.index('## 分かったこと'):ja.index('![](figures/note01_fig0')].replace('## 分かったこと','').strip()
app='\n\n\\newpage\n\n## Title and summary in Japanese\n\n\\begingroup\\jafont\\XeTeXlinebreaklocale "ja"\\XeTeXlinebreakskip=0pt plus 1pt\n\n**重力では、なめらかな境界で止まらない**\n\n**研究ノート 01：形を変えたとき、重力と自転のつり合う所は、表面をどう通るか**\n\n'+ab+'\n\n\\endgroup\n'
s=(s.rstrip()+'\n\n'+refs+app)
for a,b in (('VERSIONPLACEHOLDER',sys.argv[1]),('DOIPLACEHOLDER',sys.argv[2]),('ENGLISHNOTE',open('note.txt').read().strip()),('REVISEDNOTE',open('revised.txt').read().strip())): assert a in s; s=s.replace(a,b)
open('Note01_EN.md','w').write(s)
P
python3 ../nobreak.py $M.md $M.nb.md; pandoc $M.nb.md -s -o $M.tex -H header.tex -V geometry:a4paper,margin=25mm -V fontsize=11pt -V "mainfont=DejaVu Serif" -V "monofont=DejaVu Sans Mono" -V colorlinks=true -V linkcolor=black -V urlcolor=blue -f markdown+pipe_tables+tex_math_dollars-auto_identifiers+implicit_figures 2>&1 | tail -3
for k in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error $M.tex >/dev/null || tail -20 $M.log; done
echo missing: $(grep -c "Missing character" $M.log) undefined: $(grep -c undefined $M.log); grep "Missing character" $M.log | sort | uniq -c | head; grep Overfull $M.log | head -5; pdfinfo $M.pdf 2>/dev/null | grep Pages
