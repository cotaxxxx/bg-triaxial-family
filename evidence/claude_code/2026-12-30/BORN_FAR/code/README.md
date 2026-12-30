依存：numpy, scipy, python-flint。`export OPENBLAS_NUM_THREADS=1` を付けて、この場所で実行する。
- `kp.py` 前回の BORN_ON_SURFACE の積分（p ≥ 2 と立方体に使用）。`kp2.py` p < 2 用（変数 τ、輪 τ = 1/ζ で分割）
- `far.py`, `far2.py` → `far.txt`, `far2.txt` 遠方の展開の検算
- `num.py 部分名` → `num_部分名.txt`（inout：p<2 の停留点、big：p≥2 の外の点、mono：単調性の格子、return：p→2⁻、cross：p_c と傾き）
- `rigorous.py`, `run_rigorous.sh` → `rigorous.txt` Arb の区間計算（数秒）
- `compare.py` → `compare.txt` NOTE_FAR_FIELD.md の数の検算（COMPARE.md 用）
