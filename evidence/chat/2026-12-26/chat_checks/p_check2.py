import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,p_check as p
def setq(nt,panels,NP):
    x,w=np.polynomial.legendre.leggauss(nt);e=np.linspace(0,1,panels+1);tau=np.concatenate([(e[i]+e[i+1])/2+(e[i+1]-e[i])/2*x for i in range(panels)]);tw=np.concatenate([(e[i+1]-e[i])/2*w for i in range(panels)])
    p.TH=np.pi*tau**2;p.WT=2*np.pi*tau*tw*np.sin(p.TH)/2;p.NP=NP;p.PH=2*np.pi*(np.arange(NP)+.5)/NP
for q in((60,1,96),(40,4,256),(40,8,512),(40,8,1024)):
    setq(*q);print(q,[tuple(round(float(v),6) for v in p.allC(*a)) for a in((3.2,6.,0,.05,.03),(3.2,6.,0,.25,.0),(3.2,6.,0,1.,.03),(3.2,6.,1,1.,.03),(1.5,3.,0,.05,.03))])
setq(40,4,384);b=[]
for s in(1.,1.05,1.3,1.6,2.1,2.65,3.2):
    for t in(1.,1.5,2.07,3.,4.7,6.):
        for i in(0,1):
            for r in(.06,.25,.5,.75,.9,.97,1.):
                for w in(0.,.1,.4,1.):
                    c=p.allC(s,t,i,r,w,3 if w else 1);b.append((float(c[2]),s,t,i+1,r,w,float(c[3])))
b.sort();print(len(b),'min C',b[:6]);print({r:round(min(x[0] for x in b if x[4]==r),4) for r in(.06,.25,.5,.75,.9,.97,1.)})
print('min C by s',{s:round(min(x[0] for x in b if x[1]==s),4) for s in(1.,1.3,1.6,2.1,2.65,3.2)});print('smallest |R| in corner r=1,w=0 near bp',[x for x in b if x[4]==1 and x[5]==0 and x[2]==2.07 and x[1]<=1.3])
