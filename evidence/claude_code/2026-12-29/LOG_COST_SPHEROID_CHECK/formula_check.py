"""設計書の (1),(3),(5)-(8),(15)、型の表、§6 の検算。左辺は常に元の定義（球面表示）から作る。"""
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np
from multiprocessing import Pool
from fractions import Fraction as Q
from pre_read_check import hz,he,Sz,Se,root
TN=60   # 式(3)の τ 積分の点数（λ が極端なときの (3) の差はこれで決まる）
gl,gw=np.polynomial.legendre.leggauss(400)
T=(gl+1)/2; TW=gw/2                      # [0,1]
P=(np.arange(256)+.5)*2*np.pi/256
def sph(e,ep,graded=True):
    """e を極にした求積点。graded なら s=1 の近くを細かく。"""
    s=1-2*T**2 if graded else gl; w=TW*4*T/2 if graded else gw/2
    s=s[:,None]; c=np.sqrt(1-s*s); f=np.cross(e,ep)
    x=s[...,None]*e+(c*np.cos(P))[...,None]*ep+(c*np.sin(P))[...,None]*f
    return x,w[:,None]/256
def frame(al): return np.array([np.cos(al),0,np.sin(al)]),np.array([-np.sin(al),0,np.cos(al)])
def FG(l,q,al):
    """定義から F と勾配（被積分関数を q で微分）"""
    x,w=sph(*frame(al)); L=np.array([1,1,l]); y=L*(x-q); D2=(y**2).sum(-1); k=1-x@q
    lg=.5*np.log(D2)+.5*np.log(((x/L)**2).sum(-1))-np.log(k)
    F=(w*k*lg).sum()
    g=-x*lg[...,None]-(k/D2)[...,None]*(L*y)+x
    return F,(w[...,None]*g).sum((0,1))
def K(l,r,al):
    n,w=sph(*frame(al),graded=False); e,ep=frame(al); u,v=n@e,n@ep; h=1-r*r; D=l*l-1
    Yp=(u*np.sin(al)+v*np.cos(al))**2; Ym=(u*np.sin(al)-v*np.cos(al))**2
    t,tw=np.polynomial.legendre.leggauss(TN); t=(t+1)/2; tw=tw/2
    I=sum(b/(1+D*((1-a)*Ym+a*Yp)) for a,b in zip(t,tw))
    return (w*r*r*u*u*(9*h+12*r*r*u*u)/np.sqrt(h+r*r*u*u)*v*v*I).sum()
def W(i,l,t): D=l*l-1; return l*l/(1+D*t*t) if i=='z' else 1/np.sqrt(1+D*(1-t*t))
def B(s):
    if s==0: return 1/3
    if s==1: return .5
    r=np.sqrt(s); return .5-(1-s)/(2*s)*(np.arctanh(r)/r-1)
A=lambda i,s,l:3*(TW*T*T*W(i,l,T)*np.sqrt(1-s+s*T*T)).sum()
G=lambda i,s,l:A(i,s,l)-B(s)
def dG(i,s,l): return -1.5*(TW*T*T*(1-T*T)*W(i,l,T)/np.sqrt(1-s+s*T*T)).sum()-.5*(TW*T*T*(1-T*T)/(1-s*T*T)**2).sum()
def F1(l,q,al):
    """式(1)の右辺（体積平均 U と D0 から）"""
    r=np.linalg.norm(q); n,w=sph(*frame(al),graded=False); L=np.array([1,1,l]); u=n@frame(al)[0]
    R=r*u+np.sqrt(1-r*r+r*r*u*u)
    U=(w*R**3*(np.log(R)+.5*np.log(((L*n)**2).sum(-1))-1/3)).sum()
    c=(w*.5*np.log(((n/L)**2).sum(-1))).sum(); k=1-r*gl
    return 1/3+c+U-(gw/2*k*np.log(k)).sum()
def errs(l):
    e1=e3=e5=0; mk=9e9; mg=9e9
    for r in (.1,.3,.5,.7,.9,.97):
        for al in np.linspace(0,np.pi/2,9):
            e,ep=frame(al); f,g=FG(l,r*e,al); k=K(l,r,al)
            e1=max(e1,abs(f-F1(l,r*e,al))); mk=min(mk,k/r**2)
            e3=max(e3,abs(r*(g@ep)-(l*l-1)*np.sin(al)*np.cos(al)*k))
            if .1<al<1.5: mg=min(mg,np.linalg.norm(g))
        for i,al in(('x',0),('z',np.pi/2)):
            e5=max(e5,abs(FG(l,r*frame(al)[0],al)[1]@frame(al)[0]-r*G(i,r*r,l)))
    return e1,e3,e5,mk,mg
if __name__=='__main__':
    a,b,c,d=root(hz,.1,.9),root(Sz,.1,.9),1+2**.5,root(he,1.5,30)
    with Pool(min(4,os.cpu_count())) as p: R=np.array(p.map(errs,(.1,.25,a,.45,b,.8,1.3,2,c,3.5,d,10),1))
    (e1,e3,e5),(mk,mg)=R[:,:3].max(0),R[:,3:].min(0)
    print(f'最大差 (1) {e1:.1e}  (3) {e3:.1e}  (5)-(7) {e5:.1e};  min K/r² {mk:.4f}, 斜め |勾配| の最小 {mg:.2e}')
    print('(8) 差',max(abs((G(i,s+1e-5,l)-G(i,s-1e-5,l))/2e-5-dG(i,s,l)) for i in 'xz' for s in(.1,.5,.9) for l in(.3,1,4)),
          ' (10) 2Gx+Gz-2:',max(abs(2*G('x',0,l)+G('z',0,l)-2) for l in(.05,.3,1,4,20)))
    print('r=1 での min K',min(K(l,1.,al) for l in(.1,b,c,10) for al in np.linspace(0,np.pi/2,9)))
    print('型の表（根は G_i、ヘッセ行列は定義の勾配の差分）')
    for l in (.2,.4,.55,.8,1,2,2.45,4,5.5,8):
        H=lambda q,al:np.linalg.eigvalsh(sum(((lambda m:(m+m.T)/2)(np.stack([(FG(l,q+h*E,al)[1]-FG(l,q-h*E,al)[1])/(2*h) for E in np.eye(3)])) for h in(1e-4,)),np.zeros((3,3))))
        out=[f'中心 {np.round(H(np.zeros(3),0.),4)}']
        for i,al in(('z',np.pi/2),('x',0.)):
            if G(i,0,l)>0>G(i,1,l):
                s=root(lambda s:G(i,s,l),0,1); q=np.sqrt(s)*frame(al)[0]
                out.append(f'{i}: s={s:.5f} |∇|={np.linalg.norm(FG(l,q,al)[1]):.0e} {np.round(H(q,al),4)}')
        print(f'  λ={l}:','; '.join(out))
    print('(15) [G-(δ/4)log(1/δ)]/δ が有界か')
    for i,l in(('z',b),('x',c)):
        print(' ',i,[f'{(G(i,1-x,l)-x/4*np.log(1/x))/x:+.4f}' for x in(1e-2,1e-3,1e-4)])
    # §6 有理数の最後の比較
    assert Q(3)**2/2>(Q(4)-Q(17,9))**2                       # 4-3/√2<17/9
    assert 1+Q(3,4)/3+Q(9,16)/5>Q(4,3) and Q(49,48)>Q(688,675)
    assert Q(17,12)**2>2 and Q(3,10)-Q(1,24)>Q(19,75) and Q(66,245)-Q(1,36)<Q(79,324)
    assert 1/3<a<1/2<b<3/5 and 2<c<5/2 and 5<d<6
    print('§6 の有理比較：すべて成立')
