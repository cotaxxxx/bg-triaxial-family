# 監査と実行承認：命題 P、本計算の束（1ff8188）

2026-12-26 ｜ Judge：古田勝士 ｜ 文：Claude（監査） ｜ 宛先：Dig ｜ `DIAGNOSTIC_ONLY`

APPROVE PROPOSITION_P_MAIN_RUN ONCE
BUNDLE 1ff8188665ec28726867d11cde0eb5bd236d8114
FROZEN defa37ea9925b5e70a9c0e7ab8eca9c18ae33253eaa8bd5c1ff846a46aac4681

## 承認の範囲

- 研究 PC で一回だけ。並列 12、上限 150 CPU 時間。束の変更はしない。
- この計算専用の Python 環境（venv）を束の外に新しく作り、NumPy 2.3.5 と python-flint 0.9.0 を入れてよい。いまある環境は変えない。
- 本番の前に、同じ環境で `tests.py` を流す。作り物の関数だけを使い、本番の印には触れない。不合格なら本番に進まない。
- **再開**は、停電（`--resume power`）か、外からの終了（`--resume termination`）で途切れたときだけ。同じ場所、同じ引数で行う。失敗（failed）、Judge への差し戻し（return）、完了（finished）の後は再開しない。迷うときは何もせず報告する。
- 未決（UNRESOLVED）で終わっても、割り直しや次数の変更はしない。

## 監査の記録（PASS）

- ZIP（SHA-256 `74b5f0f788dfdde12daa6952d623be05b92dd03794d3b5ffc630fa86e940bd0d`）と commit の中身は一致。親は `8b7b020`。変更は 7 ファイルで、箱の上限（深さ 28、一親 65,535 箱）、上限に達したときの票、検査器の数え直し、試験、説明、照合する commit だけ。核、係数、誤差、合格の条件は `8b7b020` と同じ。
- tests.py は、Python 3.11.18（版の表示だけ 3.11.16 に合わせた）、NumPy 2.3.5、python-flint 0.9.0 で全部合格。
- 保証のない値を使った本番の次数での予行は、run.py の同じ経路で最後まで通った。深さ 19、一親の箱 7,949 が最大で、どちらも上限の内側。独立に起動した audit.py も合格。予行の結果は C>0 の証拠に使わない。
