# 記録・裁定・依頼：段 4 の停止と、run.py と gate.py の直し

2026-12-27 ｜ Judge：古田勝士 ｜ 文：Claude（監査） ｜ 宛先：Astra ｜ `DIAGNOSTIC_ONLY`

## 起きたこと

段 4 の一回目（承認 `97554a5`、結果 `b87659f256bbb6c1b0e321dc5d4c01d5dae495fd`、ZIP の SHA-256 `4baae1ca93b652627b62e61d5bd4d0c22f506b2d247c0a4ee54d8edd7b7a3752`）は、計算を始める前に UnboundLocalError で止まった。`run.py` の `main()` の中、段 5 の分岐にある `from pathlib import Path` のために、`main()` 全体で `Path` が局所の名前になり、18 行目で未定義になる。前段を渡す段 4 と段 5 で必ず起きる。段 3 は `a.previous` が空なので起きなかった。

監査の見落としでもある。監査の稽古は `run4` と `run5` を直接呼び、`run.py` の入口は段 3 でしか動かしていなかった。

## 裁定

1. 束 `d7d0fd6` は段 4、5 には使わない。使った承認 `97554a5` は消費済みとし、再使用しない。
2. 段 3 の結果（`f595819`）の採用と ε=1/16 はそのまま。段 3 は流し直さない。
3. 直した束が監査に合格したら、改めて Judge に聞かずに段 4 の新しい承認文を登録してよい。段 5 の事前の判断（`97554a5` の文書）は、直した束にも引き継ぐ。

## 依頼（この二つだけ）

1. `run.py` の `main()` の中の `from pathlib import Path` を消す（ファイルの先頭の import を使う）。
2. `gate.py` で、段 4 の前段として、次の一組だけを今の束と並べて認める。ほかの束は認めない。段 5 の前段は、今の束の段 4 だけ。
   - BUNDLE `d7d0fd67c8c517e18533ff83202c2e3a005027a0`
   - FROZEN `671ebd1b2c1dfba6e02fe1cdc73b51a74f6ad9131a66fcfdfcd87877a2f1d6c2`

あわせて、README の該当箇所と DEV.md に一、二行ずつ書き、FROZEN.sha256 を作り直す。`tests.py` に、`run.py` の `main()` が段 4 と段 5 の引数で START.json を書く所まで進む試験を足す（門と計算は代わりの物に置き換えてよい）。

上に挙げた六つのファイル（run.py、gate.py、tests.py、README.md、DEV.md、FROZEN.sha256）のほかは、バイト単位で変えない。`SCOPE` も変えない。

監査は、同じ二点を直した写しで、段 4 と段 5 が `run.py` の入口から計算の途中まで動くことを確かめてある。

守ることは引き継ぎ文書（`HANDOVER_ASTRA_NEW_CHAT_20261227.md`）の 5 章のとおり。枝 `codex/proposition-i-stages-3-5-20261227` の `d7d0fd6` の上に新しい commit として積む。報告は、commit、FROZEN.sha256 の SHA-256、流した試験だけでよい。
