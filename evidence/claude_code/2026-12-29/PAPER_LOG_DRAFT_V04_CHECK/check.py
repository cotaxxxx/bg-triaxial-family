"""草稿 v0.4 の新しい数学の検算（浮動小数、補助）。形は (x,1,y)、G_i は草稿の第 5 節の定義。"""
import numpy as np
g,w=np.polynomial.legendre.leggauss(300); T=((g+1)/2); W=w/2
def G(i,s,l):
    m=np.square(np.array(l,float)); j,k=[a for a in range(3) if a!=i]; t=T*T; ww=2*T*W
    B=1/3 if s==0 else .5 if s==1 else .5-(1-s)/2/s*(np.arctanh(s**.5)/s**.5-1)
    return 3*(ww*t*t*np.sqrt(1-s+s*t*t)*m[i]/np.sqrt((m[i]*t*t+m[j]*(1-t*t))*(m[i]*t*t+m[k]*(1-t*t)))).sum()-B
def root(f,a,b):
    fa=f(a)
    for _ in range(70):
        c=(a+b)/2; a,b=(c,b) if f(c)*fa>0 else (a,c)
    return a
l3=1+2**.5; l4=root(lambda y:G(0,0,(1,1,y)),2,20)
for n,y in(('λ3',l3),('λ4',l4),('間 3',3.)):
    for x in(.9,.99,.999):
        o=[]
        for i in(0,1):
            c,s=G(i,0,(x,1,y)),G(i,1,(x,1,y)); o.append(f'軸{i+1} C={c:+.4f} S={s:+.4f} '+(f'対 s={root(lambda z:G(i,z,(x,1,y)),0,1):.4f}' if c>0>s else '対なし'))
        print(n,x,' | '.join(o))
print('例 (0.32,2.31): C1',G(0,0,(.32,1,2.31)),'S2',G(1,1,(.32,1,2.31)))
# S2=0 の x→0 の極限と上界 5
print('S2=0, x=1e-4:',root(lambda y:G(1,1,(1e-4,1,y)),1,20))
r=np.array([.05,.1,.2]); e=np.sqrt(1-r*r); print('t=1/3: (F-F0)/r^4*32',32*(r*r/4-(1-e+np.log((1+e)/2)))/r**4)
# 中間軸の対のある x の範囲（格子）
for y in(2.31,2.5,3,3.4,5,6,7.5): 
    v=[G(1,0,(x,1,y))>0>G(1,1,(x,1,y)) for x in np.linspace(.01,1,200)]; print('y',y,'区間の数',sum(b and not a for a,b in zip([False]+v,v)))
