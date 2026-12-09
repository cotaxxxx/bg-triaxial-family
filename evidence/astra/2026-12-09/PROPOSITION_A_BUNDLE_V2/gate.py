"""Single sequential, precommitted two-stage diagnostic. Verification never integrates."""
import argparse
import hashlib
import json
import os
import platform
import re
import resource
import subprocess
import sys
import time
from datetime import datetime, timezone
from fractions import Fraction as F
from pathlib import Path
from geometry import HOME_DIR, NGRID, region

CPU, WALL = 24, 60
BIN = HOME_DIR / "build/axis"
SELECTION = HOME_DIR / "inputs/entry_v2.json"
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    return json.loads(p.read_text())
def save(p, x):
    with p.open("x") as f:
        json.dump(x, f, indent=2, sort_keys=True, allow_nan=False)
        f.write("\n")
def stamp():
    return datetime.now(timezone.utc).isoformat()
def jobs():
    items = []
    def add(name, axis, z, box, target):
        items.append(dict(name=name,axis=axis,zone=z,box=list(map(str,box)),target=target))
    for axis in (1,2):
        for shape,(s,t) in enumerate([("2","2"),("16/5","6")]):
            for j,r in enumerate(["0","3/8","1"]):
                name=f"point_{axis}_{shape}_{j}"
                for typ in (["e2","B"] if j==0 else ["e2"]):
                    add(name+"_"+typ,axis,j,[s,s,t,t,r,r],typ)
    data=read(SELECTION)
    for i,site in enumerate(data["crossings"]):
        root=site["root"]
        for depth in (9,12):
            add(f"site_{i}_d{depth}",root[0],region(root[3]),site[f"d{depth}"]["box"],"slope")
    site=data["control"];root=site["root"]
    add("control",root[0],region(root[3]),site["d9"]["box"],"H")
    for i,site in enumerate(data["crossings"]):
        root=site["root"];s=site["s"];t=site["t"]
        radii=sorted({F(r) for d in (9,12) for r in site[f"d{d}"]["box"][4:]})
        for r in radii:
            add(face(i,r),root[0],region(root[3]),[s,s,t,t,r,r],"H")
    return items
def face(i,r):
    r=F(r)
    return f"face_{i}_{r.numerator}_{r.denominator}"
def initial(target):
    # DERIVATION (5)-(6) plus e'(0)=0; at r=0 use the fourth-jet bound in PROTOCOL.
    limits={"e2":80,"H":80,"B":2**100}
    return {k:[str(-limits[k]),str(limits[k])] for k in
            (["e2","H"] if target=="slope" else [target])}
def width(v):
    return F(v[1])-F(v[0])
def sign(v):
    if F(v[0])>0:return 1
    if F(v[1])<0:return -1
    return 0
def intersect(a,b):
    if F(b[1])<F(b[0]):raise ValueError("reversed enclosure")
    low,high=max(F(a[0]),F(b[0])),min(F(a[1]),F(b[1]))
    if low>high:raise ValueError("empty intersection")
    return [str(low),str(high)]
def answer(target,values):
    if target in ("B","e2"):return "width" if width(values[target])<=F(1,16) else None
    if target=="H":return "H" if sign(values["H"]) else None
    if sign(values["H"]):return "H"
    return next((k for k in ("e2","Hu") if k in values and sign(values[k])<0),None)
def fold(target,stages):
    values=initial(target)
    for j,stage in enumerate(stages):
        if stage["q"]!=NGRID[j] or stage["cpu_s"]<0:raise ValueError("invalid stage")
        if stage["status"]!="OK":
            if j+1!=len(stages):raise ValueError("continued failed integral")
            raw=stage["raw"]
            if stage["status"]=="BUDGET" and target in ("B","e2","H") and "partial_value" in raw:
                v=list(map(F,raw["partial_value"]))
                if target=="B":v=[x/6 for x in v]
                if target=="H":
                    radii=list(map(F,stage["radius"]))
                    v=[min(x/r for x in v for r in radii),max(x/r for x in v for r in radii)]
                values[target]=intersect(values[target],v)
            break
        raw=stage["raw"]
        keys=("H","e2","Hu") if target=="slope" else (target,)
        for k in keys:
            if k in raw:values[k]=intersect(values.get(k,raw[k]),raw[k])
        if not any(k in raw for k in keys):raise ValueError("missing integral")
        if answer(target,values) and j+1!=len(stages):raise ValueError("continued after decision")
    return values
def cpu():
    usage=resource.getrusage(resource.RUSAGE_CHILDREN)
    return usage.ru_utime+usage.ru_stime+time.process_time()
def measure(job):
    start=cpu();wall=time.monotonic();stages=[]
    for q in NGRID:
        c=CPU-(cpu()-start);w=WALL-(time.monotonic()-wall)
        if min(c,w)<=0:break
        target=job["target"]
        cmd=[str(BIN),str(job["axis"]),str(job["zone"]),str(q),*job["box"]]
        if target!="slope":cmd.append(target)
        t=cpu()
        try:
            p=subprocess.run(cmd,text=True,capture_output=True,timeout=w+2,
                env={**os.environ,"PROP_A_CPU_LIMIT":str(c),"PROP_A_WALL_LIMIT":str(w)})
            status={0:"OK",4:"BUDGET"}.get(p.returncode,"ERROR")
            raw=json.loads(p.stdout) if p.stdout.strip() else {}
            if p.stderr:raw["stderr"]=p.stderr[:2000]
        except subprocess.TimeoutExpired:
            status,raw="BUDGET",{"reason":"wall watchdog"}
        stages.append(dict(q=q,status=status,raw=raw,cpu_s=cpu()-t,radius=job["box"][4:]))
        if status!="OK" or answer(target,fold(target,stages)):break
    values=fold(job["target"],stages)
    return dict(job=job,stages=stages,intervals=values,decision=answer(job["target"],values),
                cpu_s=cpu()-start,wall_s=time.monotonic()-wall)
def summarize(out):
    entries={}
    for job in jobs():
        result=read(out/(job["name"]+".json"))
        if result["job"]!=job or result["cpu_s"]<sum(s["cpu_s"] for s in result["stages"])-1e-7:
            raise ValueError("job or clock mismatch")
        values=fold(job["target"],result["stages"])
        if result["intervals"]!=values or result["decision"]!=answer(job["target"],values):
            raise ValueError("decision mismatch")
        from check import interval, replay_integrals, stage_check
        for st in result["stages"]:
            if st["radius"]!=job["box"][4:]:raise ValueError("radius mismatch")
            if st["status"]!="OK":continue
            raw=st["raw"]
            if job["target"]=="slope":
                root=[job["axis"],0,0,int(F(job["box"][4])*16)]
                stage_check(raw,root,tuple(map(F,job["box"])),st["q"])
            else:
                fields={k:interval(v) for k,v in raw.items() if k!="_integrals"}
                replay_integrals(fields,raw["_integrals"],st["q"])
        entries[job["name"]]=result
    points=[v for k,v in entries.items() if k.startswith("point_") and k.endswith("_e2")]
    n1=sum(p["decision"]=="width" and p["cpu_s"]<=1 for p in points)
    sites=[]
    for i,site in enumerate(read(SELECTION)["crossings"]):
        depths=[]
        for d,limit in [(9,.5),(12,.07)]:
            box=site[f"d{d}"]["box"];rec=entries[f"site_{i}_d{d}"]
            signs=[sign(entries[face(i,r)]["intervals"]["H"]) for r in box[4:]]
            bracket=signs[0]*signs[1]==-1
            if bracket and rec["decision"]=="H":raise ValueError("box and root witness conflict")
            ok=bracket and rec["decision"] in ("e2","Hu") and rec["cpu_s"]<=limit
            depths.append(dict(depth=d,face_signs=signs,bracket=bracket,decision=rec["decision"],
                               cpu_s=rec["cpu_s"],passed=ok))
        sites.append(dict(root=site["root"],depths=depths,passed=any(x["passed"] for x in depths)))
    n2=sum(s["passed"] for s in sites)
    return dict(grade="DIAGNOSTIC_ONLY",stage1=n1,stage1_total=len(points),stage2=n2,sites=sites,
                control=dict(decision=entries["control"]["decision"],cpu_s=entries["control"]["cpu_s"]),
                verdict="REFER_FOR_AUDIT" if n1>=10 and n2>=2 else "STOP_BEFORE_PILOT")
def frozen():
    subprocess.run(["sha256sum","--quiet","-c","FROZEN.sha256"],cwd=HOME_DIR,check=True)
def verify(out):
    frozen()
    ident=read(out/"identity.json")
    if ident["freeze_manifest"]!=digest(HOME_DIR/"FROZEN.sha256"):raise ValueError("source mismatch")
    if ident["selection"]!=digest(SELECTION):raise ValueError("box mismatch")
    summary=summarize(out)
    if summary!=read(out/"summary.json"):raise ValueError("result mismatch")
    return summary
def require_pass(out):
    if verify(out)["verdict"]!="REFER_FOR_AUDIT":raise SystemExit("entry criteria failed; pilot is closed")
def main():
    ap=argparse.ArgumentParser();ap.add_argument("action",choices=("measure","verify"))
    ap.add_argument("out",type=Path);ap.add_argument("--freeze")
    args=ap.parse_args();out=args.out
    if args.action=="verify":
        print(json.dumps(verify(out)));return
    if not re.fullmatch("[0-9a-f]{40}",args.freeze or ""):ap.error("supply immutable freeze SHA")
    frozen();out.mkdir(exist_ok=False)
    save(out/"identity.json",dict(freeze=args.freeze,freeze_manifest=digest(HOME_DIR/"FROZEN.sha256"),
        binary=digest(BIN),selection=digest(SELECTION),started=stamp(),machine=platform.machine(),
        cpu_model=next((line.split(":",1)[1].strip() for line in Path("/proc/cpuinfo").read_text().splitlines()
                        if line.startswith("model name")),"unknown"),python=sys.version,platform=platform.platform(),
        arithmetic=subprocess.check_output([str(BIN),"--version"],text=True).strip()))
    for job in jobs():
        record=measure(job);save(out/(job["name"]+".json"),record)
        print(job["name"],record["decision"],round(record["cpu_s"],3),flush=True)
        if any(s["status"]=="ERROR" for s in record["stages"]):raise SystemExit("native failure; stop, preserve records")
    save(out/"summary.json",summarize(out));save(out/"end.json",{"ended":stamp()})
if __name__=="__main__":main()
