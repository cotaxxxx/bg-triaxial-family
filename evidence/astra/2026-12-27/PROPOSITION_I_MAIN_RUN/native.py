"""Binary64 kernel binding; one row mean; explicit linear row accumulation."""
import ctypes as C
import math,time,hashlib,json
from coefficients import check
from pathlib import Path
HOME=Path(__file__).resolve().parent
def arr(v):return (C.c_double*len(v))(*v)
class Native:
    def __init__(self,path):
        self.lib=C.CDLL(str(Path(path).resolve()))
        self.lib.environment_ok.restype=C.c_int
        self.lib.row.argtypes=[C.c_size_t]+[C.POINTER(C.c_double)]*6
        self.lib.row.restype=C.c_int
        c=check()
        self.f=arr([float.fromhex(x) for x in c["F"]]);self.p=arr([float.fromhex(x) for x in c["P0"]])
        self.trig_cache={}
        self.environment()
    def environment(self):
        if self.lib.environment_ok()!=1:raise RuntimeError("rounding or FTZ/DAZ")
    def row(self,n,trig,basis,angle):
        out=arr([0.0]*3)
        ret=self.lib.row(n,trig,basis,angle,self.f,self.p,out)
        if ret or not all(math.isfinite(x) for x in out):raise RuntimeError("native row "+str(ret))
        return list(out)
    def point(self,table,trigs):
        basis=arr([float.fromhex(x) for x in table["basis"]]);acc=[0.0]*3;raw=[]
        for R in table["rows"]:
            n=R["n"];angle=arr([float.fromhex(x) for x in R["angle"]])
            if n not in self.trig_cache:self.trig_cache[n]=arr([float.fromhex(x) for x in trigs[str(n)]])
            v=self.row(n,self.trig_cache[n],basis,angle)
            w=float.fromhex(R["weight"])
            for j in range(3):acc[j]+=w*v[j]
            raw.append([x.hex() for x in v])
        self.environment()
        return [x.hex() for x in acc],raw
    def timing(self,n,trig,basis,angle,reps=4096):
        ar=arr(trig);b=arr(basis);v=arr(angle)
        t=time.process_time_ns()
        for _ in range(reps):self.row(n,ar,b,v)
        ns=time.process_time_ns()-t
        return {"n":n,"repetitions":reps,"cpu_ns":ns,"ns_per_node":ns/(n*reps)}
