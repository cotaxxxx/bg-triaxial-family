"""v0.6 第 8 節の照合。浮動小数の補助で、証明ではない。
    python3 section8_check.py      （NumPy が要る）"""
import numpy as np
rng=np.random.default_rng(8)
xg,wg=np.polynomial.legendre.leggauss(400); u=np.sinh(3.2*xg)*np.pi/2; Y=np.exp(u); DY=wg*3.2*np.cosh(3.2*xg)*np.pi/2*Y
def pibar(l): return np.array([.5*np.sum(DY/(li**2+Y)*np.prod([lj/np.sqrt(lj**2+Y) for lj in l],0)) for li in l])
def pi(l): return np.array([.5*np.sum(DY*li**2/(1+Y*li**2)*np.prod([1/np.sqrt(1+Y*lj**2) for lj in l],0)) for li in l])
def sphere(n,d): z=rng.normal(size=(n,d)); return z/np.linalg.norm(z,axis=1,keepdims=True)
def haar(d): q,r=np.linalg.qr(rng.normal(size=(d,d))); return q*np.sign(np.diag(r))
for l in ([.4,1.3],[.5,1.,3.],[.7,.9,2.,2.5]):
    l=np.array(l); d=len(l); D=np.prod(l); X=sphere(2_000_000,d); LX=X*l; n=np.linalg.norm(LX,axis=1); Z=LX/n[:,None]
    f=lambda z:1/(D*np.linalg.norm(z/l,axis=1)**d)
    phi1=np.log(n).mean(); phi2=np.log(np.linalg.norm(X/l,axis=1)).mean()
    # 密度：E g(zeta) と E g(xi) f(xi)、および全質量
    print("d=%d 積=%.3f | 全質量 %.4f | E zeta_i^2: 直接 %s 密度 %s"%(d,D,f(X).mean(),np.round((Z**2).mean(0),4),np.round((X**2*f(X)[:,None]).mean(0),4)))
    k1=(f(X)*np.log(f(X))).mean(); k2=-np.log(f(X)).mean()     # 二つの相対エントロピー（一様な点だけで積分）
    print("   KL(偏|一様)=%.4f 式 %.4f | KL(一様|偏)=%.4f 式 %.4f | 和 %.4f  d*Phi %.4f"%(k1,d*phi1-np.log(D),k2,d*phi2+np.log(D),k1+k2,d*(phi1+phi2)))
    # リアプノフ指数：QR
    N=60000; Q=np.eye(d); s=np.zeros(d); h=np.zeros((N,d))
    for t in range(N):
        Q,R=np.linalg.qr(l[:,None]*(haar(d)@Q)); h[t]=np.log(abs(np.diag(R)))
    s=h.mean(0); e=h.std(0)/np.sqrt(N)
    print("   指数 %s (誤差 %s) | 最大 %.4f 最小 %.4f の予想 | 差 %.4f Phi %.4f"%(np.round(s,4),np.round(e,4),phi1,-phi2,s[0]-s[-1],phi1+phi2))
    w=(X/l)**2; w/=w.sum(1)[:,None]; print("   反磁場の積分 %s 取り分 pibar の平均 %s 和 %.6f | pi(l)=N(1/l): %s %s"%(np.round(pibar(l),4),np.round(w.mean(0),4),pibar(l).sum(),np.round(pi(l),5),np.round(pibar(1/l),5)))
