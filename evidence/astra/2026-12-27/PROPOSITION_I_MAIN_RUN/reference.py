"""Independent two-angle Arb quadrature; P R2-style real-part rectangle test.
Do not call the native kernel, K3, K4 or the primary panel list."""
from geometry import *
from cert import box_g, cH, split, replay_partition, UNIT
from points import ranges
def major(P,kind,c,H,d,J,direction):
    # Try the full bounding rectangle; if necessary four real subcells, as in P R2.
    neg=kind=="surface"
    def cell(a,h,b,j):
        z=anglebox(a,h,direction==0);phi=anglebox(b,j,direction==1)
        return box_g(P,kind,z,phi,A(1)/2,neg)
    w=cell(c,H,d,J)
    if w is not None:return w
    out=[]
    for i in (-1,1):
        for j in (-1,1):
            # split only real parts, preserve original imaginary radius
            U=H*(A(5)/4 if direction==0 else 1)
            V=J*(A(5)/4 if direction==1 else 1)
            z=Z(box(c+i*U/2,U/2),box(A(0),3*H/4) if direction==0 else 0)
            phi=Z(box(d+j*V/2,V/2),box(A(0),3*J/4) if direction==1 else 0)
            v=box_g(P,kind,z,phi,A(1)/2,neg)
            if v is None:return None
            out.append(v)
    return max(x.upper() for x in out)
Q=20
def bounds(P,kind,lo,hi,a,b,c,d):
    x,H=cH(lo,hi,a,b);y,J=cH(A(0),2*PI,c,d)
    M0=major(P,kind,x,H,y,J,0);M1=major(P,kind,x,H,y,J,1)
    if M0 is None or M1 is None:return None
    return (8*4*H*J*(M0+M1)/4**Q).upper()
def integrate_leaf(P,kind,lo,hi,rect):
    a,b,c,d=rect;x,H=cH(lo,hi,a,b);y,J=cH(A(0),2*PI,c,d)
    ans=[A(0)]*3
    phis=[(y+J*z,wt) for z,wt in gauss(Q)]
    for z,w in gauss(Q):
        data=coords(P["r"],P["delta"],x+H*z,kind)
        vals=[A(0)]*3
        for phi,wt in phis:
            f=integrand(data,P["basis"],phi,P["L"],True)
            for j in range(3):vals[j]+=wt*f[j]
        for j in range(3):ans[j]+=vals[j]*w*data[5]
    return [v*H*J/(2*PI) for v in ans]
def make(P,tick):
    out=[A(0)]*3;err=A(0);paths={}
    for kind,lo,hi in ranges(P):
        todo=[("",UNIT)];ps=[]
        while todo:
            tick();path,rect=todo.pop()
            a,b,c,d=rect;x,H=cH(lo,hi,a,b);y,J=cH(A(0),2*PI,c,d)
            M0=major(P,kind,x,H,y,J,0);M1=major(P,kind,x,H,y,J,1)
            if M0 is None or M1 is None:
                need(len(path)//2<48,"reference unresolved")
                # Split dominant failed direction; alternate if a long thin box fails
                # for the other direction too. Splitting either dimension is safe.
                axis=0 if (M1 is not None and H>=J/4) or (M0 is None and H>=J) else 1
                if M0 is not None and M1 is None and J>=H/4:axis=1
                if len(path)//2%4==3:axis=1-axis
                r0,r1=split(rect,axis)
                todo.extend([(path+str(axis)+"1",r1),(path+str(axis)+"0",r0)])
                need(len(ps)+len(todo)<100000,"reference panel limit")
                continue
            z=integrate_leaf(P,kind,lo,hi,rect)
            for j in range(3):out[j]+=z[j]
            err+=8*4*H*J*(M0+M1)/4**Q
            ps.append(path)
        paths[kind]=ps
    return [z+radius(err) for z in out],paths,err.upper()
def verify(P,paths):
    need(set(paths)=={k for k,_,_ in ranges(P)},"reference keys")
    err=A(0)
    for kind,lo,hi in ranges(P):
        err+=sum(replay_partition(paths[kind],UNIT,lambda a,b,c,d:bounds(P,kind,lo,hi,a,b,c,d)))
    return err.upper()
