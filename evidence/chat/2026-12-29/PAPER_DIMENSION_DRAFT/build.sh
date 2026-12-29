cd /home/claude/p7
N=${1:-Paper_dim_draft_JA}
python3 nobreak.py $N.md $N.nb.md; pandoc $N.nb.md -s -o $N.tex --shift-heading-level-by=-1 -H head.tex -V geometry:a4paper,margin=25mm -V fontsize=11pt -V mainfont="Noto Serif CJK JP" -V mainfontoptions="ItalicFont=*,ItalicFeatures={FakeSlant=0.2}" -V sansfont="Noto Sans CJK JP" -V monofont="DejaVu Sans Mono" -V colorlinks=true
for k in 1 2; do xelatex -interaction=nonstopmode -halt-on-error $N.tex >/dev/null || tail -25 $N.log; done
echo missing $(grep -c "Missing character" $N.log); grep "Missing character" $N.log | sort | uniq -c | head; grep Overfull $N.log | head; pdfinfo $N.pdf | grep Pages
