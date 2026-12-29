# 全次元の論文：先行研究のメモ

2026-12-29 ｜ Claude（監査） ｜ Perplexity の回答（著者が添付）を、開けた原典、要旨、書誌で確かめた。検索の範囲は限られる。

**A. 個数 2d − 1**：同じ量、同じ結果は見つかっていない。Sakata（arXiv:1603.02926、1603.08324）は R^m の体の中心の一意性の条件で、個数の上限ではない。

**B. 対数を一次元へ射影する方法**：先例がある。設計書の式 (4)〜(7) の考え方に近い。
- 元に近いのは J. A. Carrillo, R. Shu, Global minimizers of a large class of anisotropic attractive-repulsive interaction energies in 2D, Comm. Pure Appl. Math.（書誌は要確認）。平面で、核を一次元の対数核の重ね合わせで書き、楕円の射影が半円分布になることを使う（arXiv:2305.14474 の解説による。原典は未読）。
- 三次元：J. A. Carrillo, R. Shu, Minimizers of 3D anisotropic interaction energies, Adv. Calc. Var. 17 (2024), 775–803、arXiv:2206.14054。軸対称の場合。
- Cristoferi–Mora–Scardia（arXiv:2401.14485）は、第4節 Lemma 4.4 の証明の d = 2 の場合だけで射影を使う。各点のポテンシャルではなく、楕円上の積分のため。d = 3 では使っていない。Perplexity の「楕円体の射影が半円則」は、平面の楕円に限る。
- 書き方の案：「射影の方法は新しいものではない。新しいのは、一般次元の H_d の表示と、停留点の数え上げへの使い方」。後半も「見つかっていない」の範囲で書く。

**C. 中心の一意性**：Moszyńska, Geom. Dedicata 83 (2000), 131–147（書誌は Crossref で確認、本文は未読）。O'Hara, arXiv:1109.5069（平行体では一意、要旨で確認）。Sakata, arXiv:1103.1727 は、平面のコンパクト集合を高さ h の点から見た立体角の話で、錐の体積の重みとは別のもの。

**D. 軸の順位と指数**：DOI 10.1073/pnas.15.11.856 の著者は Birkhoff ではなく **Marston Morse**（Crossref、PNAS、PMC で確認）。Closed Extremals, Proc. Natl. Acad. Sci. 15 (1929), 856–859。楕円体の主楕円（二本の軸で張る平面での切り口）の型数の話で、「直径の型数」ではない。三次元空間で 1、2、3。公式の細部は未確認。
- もっと身近な古典：球面の上の二次形式 Σ l_i²ξ_i² は、第 i 軸の両端に指数 i − 1 の停留点を持つ（自分で確かめられる）。対が 2d 個、順位と指数が対応する、いちばん簡単な例。
