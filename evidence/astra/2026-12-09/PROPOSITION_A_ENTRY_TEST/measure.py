"""Single-use serial controller. Expectations are read only after each integral exits."""
import hashlib
import json
import os
from pathlib import Path
import sys
import time
from fractions import Fraction as F

def save(path,obj):
    with path.open("x") as fp:
        json.dump(obj,fp,ensure_ascii=False,sort_keys=True,indent=2)
        fp.write("\n")

def main():
    freeze,out=sys.argv[1],Path(sys.argv[2])
    if len(freeze)!=40 or not all(x in "0123456789abcdef" for x in freeze):
        raise ValueError("expected registration SHA")
    out.mkdir() # refuses reuse
    inventory={}
    for line in Path("FROZEN.sha256").read_text().splitlines():
        h,p=line.split("  ")
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
        inventory[p]=h
    save(out/"identity.json",{"freeze":freeze,"grade":"DIAGNOSTIC_ONLY","sources":inventory,
        "binary_sha256":hashlib.sha256(Path("entry").read_bytes()).hexdigest(),"os":list(os.uname())})
    records=[]
    inconsistent=False
    for axis in (1,2):
        for shape in (0,1):
            for zone in (0,1,2):
                name=f"axis{axis}_shape{shape}_radius{zone}"
                start=time.monotonic()
                with (out/(name+".json")).open("x") as fp,(out/(name+".err")).open("x") as err:
                    pid=os.posix_spawn("./entry",["./entry",str(axis),str(shape),str(zone)],os.environ,
                        file_actions=[(os.POSIX_SPAWN_DUP2,fp.fileno(),1),(os.POSIX_SPAWN_DUP2,err.fileno(),2)])
                    _,code,usage=os.wait4(pid,0)
                wall=time.monotonic()-start
                if code:
                    save(out/"stop.json",{"point":name,"wait_status":code})
                    raise RuntimeError("execution stopped "+name)
                data=json.loads((out/(name+".json")).read_text())
                if not (out/(name+".err")).stat().st_size:(out/(name+".err")).unlink()
                lo,hi=map(F,data["H"])
                assert lo<=hi
                sign=(1 if lo>0 else -1 if hi<0 else 0) if data["status"]=="DECIDED" else 0
                assert bool(sign)==(data["status"]=="DECIDED")
                reference=1 if (axis,shape)==(2,0) else -1
                inconsistent=bool(sign and sign!=reference)
                cpu=usage.ru_utime+usage.ru_stime
                records.append(dict(name=name,axis=axis,shape=shape,zone=zone,sign=sign,
                    reference=reference,reference_source="design endpoint; independent review pending" if zone==2
                    else "design and chat referee",cpu=cpu,wall=wall,maxrss_kib=usage.ru_maxrss,
                    fast=cpu<=10,status=data["status"],reason=data["reason"]))
                print(name,data["status"],round(cpu,3),"CPU s",flush=True)
                if inconsistent:break
            if inconsistent:break
        if inconsistent:break
    decided=sum(bool(r["sign"]) for r in records)
    fast=sum(r["fast"] for r in records)
    only_exception=all(r["sign"] or (r["axis"],r["shape"],r["zone"])==(2,1,0) for r in records)
    passed=len(records)==12 and decided>=11 and only_exception and fast>=10 and not inconsistent
    save(out/"summary.json",dict(records=records,decided=decided,fast=fast,only_allowed_exception=only_exception,
        inconsistent=inconsistent,decision="INCONSISTENT" if inconsistent else "ASK_JUDGE" if passed else "BACK_TO_DESIGN"))

if __name__=="__main__":main()
