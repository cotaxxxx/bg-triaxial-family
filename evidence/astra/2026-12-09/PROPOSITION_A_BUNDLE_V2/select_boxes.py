"""Offline geometry selector. No V2 kernel, timings or certified test outputs are inputs."""
import json
from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from geometry import SHAPES, CURVES, geometry, sign_rows, key, daughters, rect, rectangle_cover

def locate(axis,s,t):
    # Diagnostic scalar first derivative of the original energy at a fixed shape.
    nodes,weights=roots_legendre(96)
    w=(1+nodes)[:,None]
    phi=(1+nodes)*np.pi/4
    c=1-w*w/2
    v=w*w*(1-w*w/4)
    a,b,d=np.roll([1,float(s),float(s*t)],1-axis)
    norm=np.sqrt((c/a)**2+v*((np.cos(phi)/b)**2+(np.sin(phi)/d)**2))
    transverse=v*((b*np.cos(phi))**2+(d*np.sin(phi))**2)
    weight=w*weights[:,None]*weights[None,:]/4
    def gradient(r):
        D=a*a*(r-c)**2+transverse
        U=1/(np.sqrt(D)*norm)
        k=1-r*c
        g=np.clip(k*U,0,1)
        theta=np.arccos(g)
        fp=-2/np.sinc(theta/np.pi)
        dg=-c*U-g*a*a*(r-c)/D
        return float(np.sum(weight*(-c*theta**2+k*fp*dg)))
    return brentq(gradient,1e-5,1,xtol=1e-12)

def child(root,s,t,r,depth):
    parent=b=geometry(root)
    path=""
    for _ in range(depth):
        col,mid,left,right=daughters(b,parent)
        side=[s,t,r][col//2]>=mid
        path+="1" if side else "0"
        b=right if side else left
    return {"path":path,"box":list(map(str,b))}

def select():
    crossing=[];controls=[]
    for i in (1,2):
        for j,l in product(*SHAPES):
            b=geometry((i,j,l,0))
            s,t=[b[k]+(b[k+1]-b[k])*F(17,32) for k in (0,2)]
            point=(s,s,t,t,0,0)
            rows={q:{} for q in CURVES[i]}
            for q,_,name,pred in sign_rows((i,j,l,0),point):
                if "sign" in pred:rows[q][name]=pred["sign"]
            signs=[set(v.values()) for v in rows.values()]
            if signs==[{1},{-1}]:
                rr=F(str(locate(i,s,t)));target=crossing
            elif signs==[{-1},{-1}]:
                rr=F(11,32)+F(1,1024);target=controls
            else:continue
            root=(i,j,l,int(16*rr))
            outer=tuple(map(F,child(root,s,t,rr,9)["box"]))
            full_rows=list(sign_rows(root,outer))
            if not all(rectangle_cover(rect(outer),[b for n,b,_,p in full_rows if n==q and p.get("sign") in sg])
                       for q,sg in zip(CURVES[i],signs)):
                continue
            target.append({"root":root,"key":key(root).hex(),"s":str(s),"t":str(t),"locating_r":str(rr),
                           "sign_rows":rows,"d9":child(root,s,t,rr,9),"d12":child(root,s,t,rr,12)})
    order=sorted(crossing,key=lambda x:(x["key"],x["root"]))
    fixed=[next(e for e in order if e["root"][0]==i) for i in (1,2)]
    fixed.append(next(e for e in order if e not in fixed))
    return {"crossings":sorted(fixed,key=lambda e:e["key"]),"control":min(controls,key=lambda e:e["key"]),
            "eligible":[[e["root"],e["key"]] for e in order]}
if __name__=="__main__":
    print(json.dumps(select(),sort_keys=True,indent=2))
