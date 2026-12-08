import sys,json,itertools,subprocess,concurrent.futures as cf
from fractions import Fraction as F
sys.path.insert(0,'/tmp'); 
def run(a):
    p=subprocess.run(["/tmp/pa/build/axis",*map(str,a)],capture_output=True,text=True)
    if p.returncode: return a,None
    return a,{k:(F(v[0]),F(v[1])) for k,v in json.loads(p.stdout).items()}
S=["1","3/2","2","13/5","16/5"]; T=["1","2","7/2","5","6"]; R=["0","1/8","3/8","5/8","7/8","1"]
jobs=[]
for ax in (1,2):
    for s in S:
        for t in T:
            for r in R:
                z=0 if F(r)<=F(1,4) else (1 if F(r)<=F(3,4) else 2)
                jobs.append((ax,z,64,s,s,t,t,r,r))
res={}
with cf.ThreadPoolExecutor(4) as ex:
    for a,d in ex.map(run,jobs): res[a]=d
def decided(d):
    if d is None: return "ERR"
    H=d["H"]
    if H[0]>0 or H[1]<0: return "H"
    if "e2" in d and d["e2"][1]<0: return "e2"
    if "Hu" in d and d["Hu"][1]<0: return "Hu"
    return "-"
tot={}
for ax in (1,2):
    for r in R:
        row=[decided(res[(ax,0 if F(r)<=F(1,4) else (1 if F(r)<=F(3,4) else 2),64,s,s,t,t,r,r)]) for s in S for t in T]
        c=sum(x!="-" for x in row); tot[(ax,r)]=c
        print("axis",ax,"r",r.ljust(4),"decided %2d/25 "%c," ".join(x.rjust(2) for x in row))
json.dump({str(k):{kk:[str(x) for x in vv] for kk,vv in v.items() if kk in("H","e2","Hu","A","B","T","N","g")} if v else None for k,v in res.items()},open("/tmp/grid_point_n64.json","w"))
