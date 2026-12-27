from design_formulas import *   # |K| on the proposed ellipses, samples only
b=np.linspace(0,np.pi/2,9); e=np.log(5/3)/2; print("c",max(abs(K8(np.cos(2*(x+1j*e)),np.sin(2*(x+1j*e)),y,z,60,260)) for x in b for y,z in ((.3125,6.),(.3125,1.),(.5,3.))))
for nm,l,m,r in (("s",np.log(3.2)/2,np.log(3.2)/2,4.),("t",np.log(6)/2,np.log(6)/2,2.8)):
    v=0
    for t in np.linspace(0,np.pi,9):
        x=m+l*(r*np.exp(1j*t)+np.exp(-1j*t)/r)/2
        for c in (np.cos(np.pi/64),0.,-np.cos(np.pi/64)):
            for o in (0,1): v=max(v,abs(K8(c,np.sqrt(1-c*c),np.exp(-x) if nm=="s" else (.3125,1.)[o],(1.,6.)[o] if nm=="s" else np.exp(x),60,320)))
    print(nm,v)
