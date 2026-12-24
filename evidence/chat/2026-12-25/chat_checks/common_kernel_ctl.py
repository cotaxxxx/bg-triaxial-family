from common_kernel_anc import *
# root-free boxes: does H = e'/r exclude zero? three controls: the registered one and two neighbours in radius
for nm,ax,p,path,f in [("control",1,(0,4,5),"111000000",12.),("mid r",2,(3,6,5),"110000000",16.8),("mid r",2,(2,5,6),"110001001",17.4),("short, large",1,(3,7,8),"111000000",12.)]:
    for d in (9,6,3):
        b=anc(p,path[:d]); c=[float((x[0]+x[1])/2) for x in b]; h=[float((x[1]-x[0])/2) for x in b]; E,H=jets(ax,*c); v=H[0,0,0][0]
        print(nm,p,"d",d,"H centre %+.4f"%v,"direct half width ~%.3f"%(f*sum(h[i]*H[U[i]][1] for i in range(3)))," ".join("m=%d C1 half %.3f C2 half %.3f"%(m,up(H,h,m*f)[1],up(H,h,m*f)[2]) for m in (1,2)))
