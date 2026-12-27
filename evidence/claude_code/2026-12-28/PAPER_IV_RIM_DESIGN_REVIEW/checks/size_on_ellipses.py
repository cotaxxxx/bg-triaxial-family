# actual size on the design's ellipses (samples, no proof)
from design_formulas import *
th=np.linspace(0,np.pi,25)
def m(gen): return max((abs(K8(*p,48,260,ab=True)[0]),K8(*p,48,260,ab=True)[1],p) for p in gen)[:2]
b=np.linspace(0,np.pi/2,9); e=np.log(1.6)/2
print("angle ellipse: |K|, mean of |integrand|",[max(v) for v in zip(*[m([(np.cos(2*(x+1j*e)),np.sin(2*(x+1j*e)),y,z) for x in b]) for y,z in ((.3125,6.),(.3125,2.),(.3125,1.),(.5,3.))])])
for nm,l,r in (("s",np.log(3.2)/2,2.1),("t",np.log(6)/2,1.7)):
    out=[]
    for c in (np.cos(np.pi/112),0.,-np.cos(np.pi/112)):
        for o in (0,1):
            P=[]
            for t in th[::2]:
                x=l+l*(r*np.exp(1j*t)+np.exp(-1j*t)/r)/2; P.append((c,np.sqrt(1-c*c),np.exp(-x),(1.,6.)[o]) if nm=="s" else (c,np.sqrt(1-c*c),(.3125,1.)[o],np.exp(x)))
            out.append(m(P))
    print(nm,"ellipse:",[max(v) for v in zip(*out)])
