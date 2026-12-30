依存：numpy, scipy, python-flint。`export OPENBLAS_NUM_THREADS=1` を付けて、この場所で実行する。
- `kp.py` 積分の本体（K_p と立方体）
- `q1.py` → `q1.txt` 問1の係数と比
- `q5b.py` → `q5b.txt` p* と停留点の高さ、軸の走査（約2分）
- `checks.py` → `checks.txt` 誕生の指数と比、H_T、p=4 の係数、一方向だけ平らな場合
- `affine.py` → `affine.txt` 軸方向に c 倍した K_{p,c}
- `extra.py` → `extra.txt` 別の座標による検算、平らさが保たれない模型
- `rigorous.py`, `run_rigorous.sh` → `rigorous.txt` Arb の区間計算（数秒）
- `nextterm.py` → `nextterm.txt` 次の項の係数（p=6、β=2）
- `compare.py` → `compare.txt` 監査の担当の下書きにある数の検算（COMPARE.md 用）
