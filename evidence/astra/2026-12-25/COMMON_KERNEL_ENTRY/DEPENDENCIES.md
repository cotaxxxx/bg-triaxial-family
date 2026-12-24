# 作業機の外部開発ヘッダ

実行時ライブラリ：MPFR 4.2.2 (libmpfr.so.6.2.2), GMP 6.3.0。
作業機には libmpfr.so.6 はあるが mpfr.h と通常の開発用 symlink がなかったので、
GitHub 接続で次の二つの公開配布原本の GNU MPFR 4.2.2 の src/mpfr.h を読取り、
Git blob が完全に同じことを照合した。自作 ABI 宣言ではない。外部ヘッダ本体は
この研究リポジトリには再配布しない。

* TeX-Live/texlive-source@94d6c67fc96947d331bccc48f44cfce2441de1ed:
  libs/mpfr/mpfr-src/src/mpfr.h
* DragonFlyBSD/DragonFlyBSD@e8d31c9757951a5c4f922dd05f9d49d467d0b4eb:
  contrib/mpfr/src/mpfr.h
* 共通Git blob SHA-1: 117673b2c9833b855689748fccb8f0beae8cdfad
* 実際のローカルヘッダ SHA-256: 588c2bd606cba060afb49cd024f9119e996089a341a99d1dc7e0367622335a13

このヘッダの MPFR_VERSION_STRING は 4.2.2。build/version.txt も実行時に 4.2.2。
標準開発環境では sh build.sh、今回のローカル環境では
CPPFLAGS="-I<mpfr.h所在ディレクトリ>" MPFR_LINK=-l:libmpfr.so.6 sh build.sh。
計測は固定した build/entry を使う（再ビルドなし）。
