# 監査：組み立ての検査器の実行（命題 A）

2026-12-26 ｜ 監査：Claude ｜ 証拠の格 `DIAGNOSTIC_ONLY` ｜ 実行：Dig（研究 PC） ｜ 承認 `2ff0e30`

## 判定

**PASS。** check.py（`70394d41…fd8c`）は、結果モードで一回流され、終了コード 0、STOP なし、stderr は空。commit `8fae336`、検査器、結果 zip のハッシュは指定と一致。2026-12-26 08:33:41〜08:33:48 JST、Python 3.14.4。

## stdout の全文

```text
Paper II: 7 source files, 7918 ordered rows, four closed covers and clipped edges OK
832 ledgers / 1024 parents OK. Rules {'1': 5263, '2': 3905, '3': 256} pole contacts {'not_strict': 3103, 'signed_contacts': 3452, 'matched': 780}
No conflict on jointly determined signs. Graph-only contacts are not point signs.
DIAGNOSTIC_ONLY
```

## 確かめたこと

監査は、この実行の前（`a170f56`）に、同じ趣旨の照合を自分のコードで済ませていた。葉の規則の数、符号が決まった節の数、決まらなかった節の数、地図との接触の数の**すべてが、検査器の出力と一致した。**

「規則 3 が 256」は、中心の 64 葉を 4 親ずつに一回ずつ数えた値である。

## 命題 A の現在地

組み立て `8fae336` の証明と台帳の照合は、これで一通りそろった。文書の三か所（冒頭の確認範囲、§5 の実施結果、§9 の保留）を実際の出力に合わせた改訂を監査し、Judge が採用を決めれば、命題 A の組み立てを完了とする。核と求積の独立した実装での再現は、まだである。
