# 極薄扁平形の中心は密度を片寄せても峠にとどまる

2026-12-28 ｜ ChatGPT Codex（Astra）｜ DIAGNOSTIC_ONLY ｜ S1・S2 の出典と適用条件

[依頼書](https://github.com/cotaxxxx/bg-triaxial-family/blob/cb33a07400ed748072882d77c0b8be19ba791e9b/evidence/chat/2026-12-28/MASS_PREP/REQUEST_DESIGN_CENTRE_SADDLE.md)の基点は cb33a07400ed748072882d77c0b8be19ba791e9b。

**判定。S1 は論文 I §5 で証明済み。S2 はその結果と採用済みの中心応答の式 (2) から従う。** 一次密度 $\rho(x)=1+\varepsilon a\cdot x$、$|a|=1$、$0<|\varepsilon|\le1$ の全範囲で、$\lambda=\lambda_*$ の中心は停留点にとどまり、負の固有値が一つ、正の固有値が二つの非退化鞍点である。追加の符号証明・区間計算は不要である。

## 1　採用記録と論文の適用範囲

- [二形の採用裁定](https://github.com/cotaxxxx/bg-triaxial-family/blob/cb33a07400ed748072882d77c0b8be19ba791e9b/evidence/chat/2026-12-28/MASS_PREP/JUDGE_ADOPTION_MASS_TWO_SHAPES.md)（cotaxxxx/bg-triaxial-family、cb33a07400ed748072882d77c0b8be19ba791e9b）は、球と $0.007918096115<\lambda_*<0.007918096116$ の扁平な一形で全方向・全許容振幅について中心が停留するとしている。位置の記録は b0c516936a6a2079356d193cf3634afd616a37db。**中心の型はこの裁定の範囲外**であり、以下では論文 I をその根拠とする。
- [論文 I v1.0 公開版 PDF](https://github.com/cotaxxxx/bg-spheroid-family/blob/124d31b2183a3f196158f607504ab917df8a733c/manuscripts/2026-11-24/Paper_I_v1_0_Final_Publication/Paper_I_v1_0_Final_Publication_EN.pdf)（cotaxxxx/bg-spheroid-family、124d31b2183a3f196158f607504ab917df8a733c、[DOI 10.5281/zenodo.24495446](https://doi.org/10.5281/zenodo.24495446)）の §5 “Analytic closure of the flat end” は $0<\lambda\le1/32$ を解析的に扱う。**p.15 の式 (5.10) と補題5.2の証明に続く段落、§6 の直前**に、中心の面内二方向が正、軸方向が負で指数1の非退化鞍点と明記されている。全形状の分類表に付く計算仮定 C1–C6 はこの引用箇所には要らない。
- [論文 II v1.0](https://github.com/cotaxxxx/bg-triaxial-family/blob/cb33a07400ed748072882d77c0b8be19ba791e9b/manuscripts/paper-ii-v1.0/Paper_II_v1_0_EN.md)（同じ三軸リポジトリ、cb33a07400ed748072882d77c0b8be19ba791e9b）§§2–3 の定理1は $R=[1/4,1]\times[1,7]$ に限る。扁平辺では $(y,z)=(\lambda,1)$ なので $\lambda_*$ は範囲外であり、ここへ符号を外挿しない。

論文 I の PDF は同じ commit の [ARTIFACT_SHA256SUMS.txt](https://github.com/cotaxxxx/bg-spheroid-family/blob/124d31b2183a3f196158f607504ab917df8a733c/manuscripts/2026-11-24/Paper_I_v1_0_Final_Publication/ARTIFACT_SHA256SUMS.txt) と照合した。SHA-256 は c0e8fa980cb540670a773a78077f3dcba58118f790b582ea1461b15dee898a87。

## 2　S1　論文 I の既証結果をそのまま適用する

論文 I §2.2、pp.7–8、式 (2.3)–(2.6) は $M_\lambda=\lambda^{-1/3}L$、$L=\operatorname{diag}(1,1,\lambda)$ を用い、相似不変性により参照球座標 $q$ で $\widehat E_\lambda(q)=\langle k f(\gamma)\rangle$ としている。$\gamma$ は採用設計の $g$ であり、$\widehat E_\lambda=E$ は同じ一様密度のエネルギーである。論文 I の $\rho$ は面内半径、$z$ は $q_3$ である。本書では密度との混同を避けて面内半径を $r$ と書く。

| 引用箇所 | 適用条件と内容 |
|---|---|
| 補題5.1、p.13、式 (5.1) | $0<\lambda<1,\ 0<r\le1$ で $\partial_r E_\lambda(r,0)\ge\lambda r/24$ |
| 補題5.2、p.13、式 (5.6)、証明 pp.14–15 | $0<\lambda\le1/32,\ r^2+z^2<1$ で $\partial_{zz}E_\lambda(r,z)\le-6\lambda/55$ |
| §5 最終段落、p.15 | 上記の薄い範囲で中心は指数1の非退化鞍点 |

採用区間が丸ごと $(0,1/32]$ に含まれる。よって論文 I の中心における結論をそのまま使える。式 (5.1) は $r>0$ の評価であり、中心の面内曲率は $\partial_r E_\lambda(r,0)/r$ の $r\downarrow0$ の極限で読む。面内回転と鏡映対称性を含め、採用設計の記号では

$$
D_q^2 E(0)=\operatorname{diag}(A_\perp,A_\perp,A_\parallel),\qquad
A_\perp\ge\frac{\lambda_*}{24}>0,\qquad
A_\parallel\le-\frac{6\lambda_*}{55}<0 .
$$

この量的評価は球に写した $q$ 座標のもの。物理座標への変換ではヘッセ行列の慣性は保たれる。

## 3　S2　密度を片寄せたときの結論

[採用設計 DESIGN.md](https://github.com/cotaxxxx/bg-triaxial-family/blob/04a993e89e0038b088d4c1dcf2e6bf4f3f01babd/evidence/astra/2026-12-28/MASS_THIN_OBLATE_DESIGN/DESIGN.md)（cotaxxxx/bg-triaxial-family、04a993e89e0038b088d4c1dcf2e6bf4f3f01babd）§1 式 (2) は、錐の重さで平均する一次密度について

$$
\nabla_q E_\varepsilon(0)=\tfrac34\varepsilon C(\lambda)a,\qquad
D_q^2 E_\varepsilon(0)=D_q^2 E(0)
$$

を与える。第一式と採用済みの $C(\lambda_*)=0$ により中心が停留する。第二式により混合成分も含めて S1 の行列がそのまま残る。したがって、偏りの向きが回転軸と一致しない場合も、$|\varepsilon|=1$ の場合も、中心は指数1、核次元0の峠である。偏りを加えたエネルギー全体に回転対称性を仮定していない。

一様密度の符号評価は薄い範囲全体に成り立つ。一方、偏りを加えた後に中心を峠と呼ぶには、同時に中心で勾配が零であることが必要である。薄い範囲でその条件を満たすのは $\lambda_*$ だけである。

## 4　到達範囲

S1・S2 の論証に未決の符号は残らない。依頼書の概算値は符号と矛盾しないが、各二階微分の近似値そのものは未検証である。新たな求積、実装、本番計算は行っていない。この文書は既存結果の適用関係を記録するもので、S1・S2 の新たな採用裁定は含まない。
