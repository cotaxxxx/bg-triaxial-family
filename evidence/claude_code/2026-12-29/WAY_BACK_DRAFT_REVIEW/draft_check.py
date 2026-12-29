"""「球への帰り道」草稿 v0.2 の図と、第 4 節の終わりの主張の照合。自分のコード。浮動小数の補助であり、証明ではない。"""
import sys; sys.argv=[sys.argv[0],'none']
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'second_stage_check.py')).read().split('mode=sys.argv[1]')[0])
L=lambda l:(lambda a:(a-a.mean())[None])(np.log(np.array(l,float)))
ts,o=flow(L((1,1.4,60)),dt=.05,T=8,stop=False); b,e=events(ts,o)[0]; print("図1 誕生",b.round(3),"退出",e.round(3),"（中間軸、最短軸）")
for l in ((1,1.152,2.009,61.947),(1,1.745,2.726,65.49),(1,12.467,13.907,584.861),(1,1.09,6.896,230.377),(1,4.19,11.969,266.319)):
    ts,o=flow(L(l),T=40); w=word(*events(ts,o)[0]); n=[1]
    for c in w: n.append(n[-1]+(2 if c=="(" else -2))
    print("図2",l,w,"-".join(map(str,n)))
def z(a):  # 三次元の目盛り。自分の p, A(1) を使わず、α、β を Q_p から直接に解く
    la=a-a.max(); u=np.arange(-60,60,.1)
    Q=lambda p,x:1.5*.1*np.exp(u-p*np.logaddexp(0,u)-.5*np.logaddexp(0,2*(la-x)[:,None]+u).sum(0)).sum()
    al,be=(np.exp(brentq(lambda x:Q(p,x)-c,-25,0)) for p,c in ((1.,1/3),(1.5,.5))); return np.interp(np.exp(la[:2]),[0,al,be,1],[0,1,2,3])
lam,eps=10.,.02
def H(a): w=np.exp(-lam*(a-a.min(1,keepdims=True))); return 1/3-w/w.sum(1,keepdims=True)+eps*g(a)
t0=brentq(lambda t:z(np.array([0,3,3+t]))[1]-2.03,.05,5); a=np.array([[0,3,3+t0]]); a-=a.mean()
ts,o=flow(a,H,dt=.02,T=90,stop=False); q=[PS(x) for x in o]
for nm,F in (("C_2",[3*x[0][0,1]-1/3 for x in q]),("S_2",[x[1][0,1]-.5 for x in q]),("C_1",[3*x[0][0,0]-1/3 for x in q]),("S_1",[x[1][0,0]-.5 for x in q])):
    s=CubicSpline(ts,F); r=s.roots(extrapolate=False); print("図3右",nm,"=0:",[("%.3f"%x,"増" if s(x,1)>0 else "減","z=%s"%z(np.array([CubicSpline(ts,o[:,0,i])(x) for i in range(3)])).round(3)) for x in r])
dC=lambda a:((PS(a-1e-5*g(a))[0]-PS(a+1e-5*g(a))[0])*3/2e-5)[0,1]
for a in ((-.05,0,.05),(-.05,.0005,.0495),(-.05,.01,.04),(-.01,0,.01),(-.01,1e-6,.009999)): a=np.array([a]); print("第4節の終わり a",a[0],"dC_2/dt %.2e"%dC(a))
# 図 3 の右の ①：出発点から過去へ延ばす
ts,o=flow(a0:=np.array([[0,3,3+t0]])-np.mean([0,3,3+t0]),lambda x:-H(x),dt=.05,T=90,stop=False); s=CubicSpline(ts,[PS(x)[1][0,1]-.5 for x in o]); r=s.roots(extrapolate=False)
print("図3右 過去での S_2=0（さかのぼる時間）",r.round(3),"そこで過去へ減る",[bool(s(x,1)<0) for x in r],"z",[z(np.array([CubicSpline(ts,o[:,0,i])(x) for i in range(3)])).round(3) for x in r],"終わりの z_2 %.2f"%z(o[-1,0])[1])
