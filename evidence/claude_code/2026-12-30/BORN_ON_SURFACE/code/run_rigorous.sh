#!/bin/bash
# G<0 on [3,7.3] in four parallel parts, then Phi enclosures
for r in "3 4 1/200" "4 5 1/200" "5 6 1/200" "6 73/10 1/200"; do python3 rigorous.py G $r 150 & done; wait
for p in 3 4 5 5.2; do python3 rigorous.py PHI $p 700 500 & done; wait
for p in 5.25 5.28 5.33 5.5; do python3 rigorous.py PHI $p 700 500 & done; wait
