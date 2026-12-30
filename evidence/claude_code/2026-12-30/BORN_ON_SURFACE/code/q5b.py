from kp import *
from scipy.optimize import brentq
def zeros(F,lab):
    # scan in e on both sides: e in (0,1) and e<0 out to zeta=200
    out=[]
    ins=np.concatenate([np.geomspace(1e-12,0.5,200),1-np.geomspace(0.5,1e-4,100)[1:]])
    ous=-np.geomspace(1e-12,199,300)
    for g in (ins,ous):
        v=np.array([F(x) for x in g])
        for i in range(len(g)-1):
            if v[i]*v[i+1]<0: out.append(brentq(F,g[i],g[i+1],xtol=1e-16,rtol=1e-14))
    return out
pst=brentq(lambda p:f3VA(p,None,e=0.0,n=24,ratio=.3),5,6,xtol=1e-15)
print("p* =",repr(pst), "coarse", repr(brentq(lambda p:f3VA(p,None,e=0.0,n=12,ratio=.45),5,6,xtol=1e-15)))
if __name__=="__main__":
  print("f(0;p) on a grid (p, f0):")
  print([(p,round(f(p,e=0.0),6)) for p in (2,2.5,3,3.5,4,4.5,5,5.25,5.5,6,7,8,10,20,50,100)])
  for p in [2,3,4,5,5.2,5.3,5.5,6,8,20,100]:
    a=zeros(lambda e:f3VA(p,None,e=e),p); b=zeros(lambda e:f3VA(p,None,e=e,n=24,ratio=.3),p)
    print(p,"zeros on zeta>0:",[f"{1-x:.13f}" for x in a],"diff to finer rule:",[f"{x-y:.1e}" for x,y in zip(a,b)] if len(a)==len(b) else b)
  a=zeros(lambda e:cube3V(1-e),0);b=zeros(lambda e:cube3V(1-e,n=30,ratio=.2),0)
  print("cube",[f"{1-x:.13f}" for x in a],[f"{x-y:.1e}" for x,y in zip(a,b)])
  print("large p vs cube at .5,.9,1.2,2:",[(p,z,f3VA(p,z)*A(p)-cube3V(z)) for p in (400,4000) for z in (.5,.9,1.2,2)])
