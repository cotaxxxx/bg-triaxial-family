依存：numpy, scipy。`export OPENBLAS_NUM_THREADS=1`。
- `review.py 部分名 [tracks.csv]` → `out_部分名.txt`（tracks：高さと間隔、cross80：二点が並ぶ p、cube：立方体、B：定理 5(d) の微分係数、table2・ends：表 2、pair：箱 0.6）
- `vals.py p tracks.csv` → `vals.txt`（値の検算）
- `low.py box|cyl c p...` → `low.txt`（低い箱と円柱の停留点を p ごとに追う）
- `ellfar.py` → `ellfar.txt`（回転楕円体の遠方の係数）
- `kp.py`, `kp2.py` は BORN_FAR と同じ
