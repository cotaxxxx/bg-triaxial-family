#!/bin/bash
python3 rigorous.py JP 1.006 1.35 700 & python3 rigorous.py JP 1.35 2 200 & python3 rigorous.py CUBE 100 & python3 rigorous.py PHI 1.35 300 200 & wait
for p in 1.5 1.8 1.25 1.262; do python3 rigorous.py PHI $p 700 500 & done; wait
