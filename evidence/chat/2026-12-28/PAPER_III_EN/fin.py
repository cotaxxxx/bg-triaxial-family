ja=open('../Paper_III_draft_v0_1_JA.md').read()
refs=ja[ja.index('## 文献'):].replace('## 文献','## References').rstrip()
ab=ja[ja.index('## 要旨')+len('## 要旨'):ja.index('## 1 はじめに')].strip()
app='''

## Appendix. Title and abstract in Japanese

\\begingroup\\jafont\\XeTeXlinebreaklocale "ja"\\XeTeXlinebreakskip=0pt plus 1pt

**1個、3個、5個、そして外にはなにもない**

**三軸楕円体の角度エネルギーの停留点を数える**

'''+ab+'\n\n\\endgroup\n'
import sys
doi=sys.argv[1] if len(sys.argv)>1 else 'doi to be assigned'
open('Paper_III_v1_0_EN.md','w').write((open('body1.md').read()+open('body2.md').read()+refs+app).replace('DOIPLACEHOLDER',doi))
