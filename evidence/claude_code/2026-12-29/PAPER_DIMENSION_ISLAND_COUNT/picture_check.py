"""添付画像（図 4 の別の版）の色を、計算した個数と照らす。引数に画像の場所。"""
import sys, numpy as np
from PIL import Image
from island_check import ab
im=np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int); print(im.shape)
sc=im.shape[1]/2000
col={1:(237,239,240),3:(201,220,238),5:(246,185,139)}
def cls(px): return min(col,key=lambda k:sum(abs(px[i]-col[k][i]) for i in range(3))), min(sum(abs(px[i]-c[i]) for i in range(3)) for c in col.values())
# 軸の目盛りの位置（画像 2000 px 幅で読み取り）
L=lambda x,y:(172.5+(978-172.5)*x, 911-(911-106)*y); R=lambda x,y:(1145+(1950-1145)*x/3, 911-(911-106)*y/3)
for name,T,hi in (("左",L,1.),("右",R,3.)):
    g=np.linspace(.01,.99,60)*hi; ok=bad=skip=0; B=[]
    for y in g:
        for x in g:
            if x>=y-.02*hi: continue
            u,v=T(x,y); px=im[int(round(v*sc)),int(round(u*sc))]; k,e=cls(px)
            if e>25: skip+=1; continue
            if hi==1:
                a,b=ab(np.array([x,y,1.])); t=1+2*sum(a<w<b for w in (x,y))
            else: t=1+2*sum(1<w<2 for w in (x,y))
            if t==k: ok+=1
            else: bad+=1; B.append((round(x,3),round(y,3),k,t))
    print(name,"一致",ok,"不一致",bad,"線や文字で判定しない点",skip,B[:8])
# 左の図で合わなかった点は、境目からどれだけ離れているか
for x,y in ((.027,.292),(.259,.542)):
    a,b=ab(np.array([x,y,1.])); print("点",(x,y),"alpha %.4f beta %.4f"%(a,b),"境目までの差の最小 %.4f"%min(abs(w-t) for w in (x,y) for t in (a,b)))
