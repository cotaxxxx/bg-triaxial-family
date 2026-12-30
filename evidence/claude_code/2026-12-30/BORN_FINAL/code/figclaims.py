"""Figure 3 text: F(z)-F(0) on z in [.85,1.18] decreases with p from p* on; drop outside vs inside at equal distance; far away it rises."""
import sys
sys.argv=[sys.argv[0],"none","/dev/null"]+sys.argv[1:]
exec(open("vals.py").read().split("p0=")[0])
from multiprocessing import Pool
Z=[.85,.9,.94,.98,1.,1.02,1.06,1.1,1.18]; P=[5.2634310288,6,8,12,20,50]
if __name__=="__main__":
    with Pool(4) as q: v=np.array(q.starmap(val,[(p,z) for p in P for z in Z])).reshape(len(P),len(Z))
    print("z",Z)
    for p,r in zip(P,v): print(p,np.round(r,5))
    print("decreasing in p at every z:",(np.diff(v,axis=0)<0).all())
    d=v[0]-v; print("drop at 1.02-0.98, 1.06-0.94, 1.1-0.9 (positive = more outside):"); print(np.round(np.c_[d[:,5]-d[:,3],d[:,6]-d[:,2],d[:,7]-d[:,1]],5))
