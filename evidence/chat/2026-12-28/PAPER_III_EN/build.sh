python3 fin.py "$@"
pandoc Paper_III_v1_0_EN.md -s -o Paper_III_v1_0_EN.tex -H header.tex -V geometry:a4paper,margin=25mm -V fontsize=11pt -V "mainfont=DejaVu Serif" -V "monofont=DejaVu Sans Mono" -V colorlinks=true -V linkcolor=black -V urlcolor=blue --toc --toc-depth=2 -f markdown+pipe_tables+tex_math_dollars-auto_identifiers+implicit_figures 2>&1 | tail -3
for k in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error Paper_III_v1_0_EN.tex >/dev/null || tail -20 Paper_III_v1_0_EN.log; done
echo missing: $(grep -c "Missing character" Paper_III_v1_0_EN.log) undefined: $(grep -c undefined Paper_III_v1_0_EN.log); grep Overfull Paper_III_v1_0_EN.log
