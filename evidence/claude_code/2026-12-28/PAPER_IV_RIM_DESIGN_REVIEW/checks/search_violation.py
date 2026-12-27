# adversarial search for a violation of (R): own formula, own code
import numpy as np, own_rim as rim
from scipy.optimize import minimize
from concurrent.futures import ProcessPoolExecutor
def S(x):
    s=np.clip(x[0],1e-6,1-1e-6); y=np.clip(x[1],.3125,1); z=np.clip(x[2],1,6); b=np.arcsin(np.sqrt(s)); return rim.parts(b,y,z,56,2*int(max(60,9*z/y)))[3]/np.sin(2*b)
def go(seed):
    r=np.random.default_rng(seed); best=(-9,)
    X=np.c_[r.random(700),.3125+.6875*r.random(700),np.exp(np.log(6)*r.random(700))]; v=[S(x) for x in X]; o=np.argsort(v); out=[]
    for k,sg in [(i,-1) for i in o[-3:]]+[(i,1) for i in o[:2]]:
        m=minimize(lambda x:sg*S(x),X[k],method='Nelder-Mead',options=dict(xatol=1e-5,fatol=1e-9,maxiter=160)); out.append((sg*m.fun,np.round([np.clip(m.x[0],0,1),np.clip(m.x[1],.3125,1),np.clip(m.x[2],1,6)],4).tolist()))
    return min(v),max(v),out
if __name__=="__main__":
    with ProcessPoolExecutor(4) as e: R=list(e.map(go,range(4)))
    print("sample range",min(r[0] for r in R),max(r[1] for r in R)); a=sorted(o for r in R for o in r[2]); print("min",a[0],"max",a[-1])
