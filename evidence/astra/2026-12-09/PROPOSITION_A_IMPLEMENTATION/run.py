"""Serial, pre-registered DFS. A completed angular stage is the atomic numerical record."""
import argparse
import json
import math
import os
import platform
import resource
import shutil
import signal
import subprocess
import sys
import time
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from fractions import Fraction as F
from geometry import HOME_DIR, NGRID, V57, region, daughters, jobid, jobs, manifest, label_id

AXIS = HOME_DIR/"build/axis"
MODES = {"pilot": (120,300,4*3600,6*3600), "production": (300,900,96*3600,96*3600),
         "entry": (120,300,4*3600,6*3600)}
BAD = {"INVALID","INCONSISTENT","PARTIAL","COUNTEREXAMPLE_CANDIDATE"}
def digest(data): return sha256(data).hexdigest()
def dump(obj): return json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False)
def write_json(file,obj):file.write_text(dump(obj)+"\n")
def file_hash(file):return digest(file.read_bytes())
def clocks():
    usage=[resource.getrusage(k) for k in (resource.RUSAGE_SELF,resource.RUSAGE_CHILDREN)]
    return sum(u.ru_utime+u.ru_stime for u in usage),time.monotonic()
def usage():
    return max(resource.getrusage(k).ru_maxrss for k in (resource.RUSAGE_SELF,resource.RUSAGE_CHILDREN))
class Stop(Exception):
    def __init__(self,state,reason): self.state,self.reason=state,reason
def remain(clock,caps):
    c,w=clocks()
    return clock[0]+caps[0]-c,clock[1]+caps[1]-w
def capacity(parent,run,limits):
    one=remain(parent,limits[:2]); all_=remain(run,limits[2:])
    return min(one[0],all_[0]),min(one[1],all_[1])
def stage(axis,z,n,b,budget):
    c,w=budget
    if min(c,w)<=0:raise Stop("BUDGET","deadline before stage")
    def limit():
        resource.setrlimit(resource.RLIMIT_CPU,(max(1,math.ceil(c)),max(1,math.ceil(c))+1))
        signal.setitimer(signal.ITIMER_PROF,c)
        left=4*1024**3-resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024
        resource.setrlimit(resource.RLIMIT_AS,(left,left))
    before=clocks()
    try:
        cp=subprocess.run([str(AXIS),str(axis),str(z),str(n),*map(str,b)],capture_output=True,
                          text=True,timeout=w,preexec_fn=limit)
    except subprocess.TimeoutExpired as e:raise Stop("BUDGET","wall deadline in stage") from e
    if cp.returncode in (-signal.SIGXCPU,-signal.SIGPROF):raise Stop("BUDGET","CPU deadline in stage")
    if cp.returncode:raise Stop("INCONSISTENT" if cp.returncode==3 else "INVALID",cp.stderr[:1000] or str(cp.returncode))
    after=clocks()
    return json.loads(cp.stdout),[b-a for a,b in zip(before,after)]

@lru_cache(maxsize=1024)
def geometry_constants(axis,s,t):
    return json.loads(subprocess.check_output([str(AXIS),"--geometry",str(axis),str(s),str(t)],text=True))
def inherited(b,meta):
    if F(meta["log_st"][1])<=F(1,100000):return "sphere"
    if 1<b[0] and b[1]<=1+F(1,2**39) and 2<=b[2] and b[3]<=5:return "strip"
    return None
def intersection(a,b):
    lo=max(F(a[0]),F(b[0]));hi=min(F(a[1]),F(b[1]))
    if hi<lo:raise Stop("INCONSISTENT","empty stage intersection")
    return [str(lo),str(hi)]
def decision(values):
    for k in ("H","e2","Hu"):
        if k not in values:continue
        lo,hi=map(F,values[k])
        if (k=="H" and lo>0) or hi<0:return k
    return None
def fixed_inputs():
    return {p.name:file_hash(p) for p in sorted((HOME_DIR/"inputs").iterdir()) if p.is_file()}
def run_job(root,kind,parent_box,mode,out,global_start,identity):
    limits=MODES[mode];start=clocks();stack=[("",parent_box)];states=set();count=0;stages=0
    target=out/(jobid(root,kind)+".jsonl")
    with target.open("x",buffering=1) as fp:
        def emit(obj):fp.write(dump(obj)+"\n")
        def node(path,b,state,**rest):
            meta=geometry_constants(root[0],b[1],b[3])
            emit(dict(type="node",path=path,box=list(map(str,b)),depth=len(path),status=state,
                      constants=meta,shape_label=label_id(root,b),**rest))
            if state!="SPLIT":states.add(state)
        emit(dict(type="begin",root=root,kind=kind,box=list(map(str,parent_box)),identity=identity))
        try:
            while stack:
                path,b=stack.pop()
                budget=capacity(start,global_start,limits)
                if min(budget)<=0 or count>=4095:
                    status="BUDGET" if min(budget)<=0 else "BOX_LIMIT"
                    node(path,b,status,reason="unopened frontier")
                    for p,q in reversed(stack):node(p,q,status,reason="unopened frontier")
                    stack.clear();break
                count+=1
                meta=geometry_constants(root[0],b[1],b[3])
                take=inherited(b,meta)
                if take:
                    node(path,b,"INHERITED",source=V57,scope=take);continue
                cumulative={};rule=None;failure=None
                for n in NGRID:
                    raw=None
                    try:
                        raw,times=stage(root[0],region(root[3]),n,b,capacity(start,global_start,limits))
                        if min(capacity(start,global_start,limits))<=0:
                            emit(dict(type="discard",path=path,n=n,reason="deadline after complete stage",seconds=times))
                            raise Stop("BUDGET","deadline before accepting stage")
                        after=dict(cumulative)
                        for field in ("H","e2","Hu"):
                            if field in raw:
                                after[field]=intersection(after[field],raw[field]) if field in after else raw[field]
                        emit(dict(type="stage",path=path,n=n,raw=raw,before=cumulative,after=after,
                                  seconds=times,peak_rss_KiB=usage()))
                        stages+=1;cumulative=after;rule=decision(cumulative)
                    except Stop as e:
                        emit(dict(type="failure",path=path,n=n,status=e.state,reason=e.reason,prior=cumulative,raw=raw))
                        failure=e;break
                    if rule:break
                if failure:
                    node(path,b,failure.state,reason=failure.reason,accepted=cumulative)
                    for p,q in reversed(stack):
                        node(p,q,"BUDGET" if failure.state=="BUDGET" else "PARTIAL",reason="unopened frontier")
                    stack.clear();break
                if rule:
                    node(path,b,"COVERED",rule=rule,accepted=cumulative);continue
                children=daughters(b,parent_box)
                if mode=="entry" or not children:
                    node(path,b,"UNRESOLVED",reason="entry stops after one box" if mode=="entry" else "point at maximum grid",
                         accepted=cumulative);continue
                if len(path)==24:
                    node(path,b,"DEPTH_LIMIT",accepted=cumulative);continue
                col,mid,left,right=children
                node(path,b,"SPLIT",direction=col//2,mid=str(mid),accepted=cumulative)
                stack.extend([(path+"1",right),(path+"0",left)])
        except (OSError,ValueError,KeyboardInterrupt) as e:
            emit(dict(type="interrupted",reason=repr(e)));states.add("PARTIAL")
        end=clocks()
        report=dict(type="end",opened=count,stages=stages,statuses=sorted(states),
                    seconds=[b-a for a,b in zip(start,end)],peak_rss_KiB=usage())
        emit(report)
    return report

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("mode",choices=MODES);ap.add_argument("out",type=Path)
    ap.add_argument("--execution-approval");ap.add_argument("--bench-receipt",type=Path)
    args=ap.parse_args()
    if args.mode!="entry":
        import re
        if not re.fullmatch("[0-9a-f]{40}",args.execution_approval or "") or args.execution_approval=="85b0412fcdd1383561dcf1cbcc597ecf83cfca13":
            ap.error("supply the separate execution approval commit for the requested mode")
        if not args.bench_receipt:ap.error("supply the historical-command bench receipt")
        from bench import validate
        validate(json.loads(args.bench_receipt.read_text()))
    if (HOME_DIR/"MANIFEST.sha256").exists():
        subprocess.run(["sha256sum","--quiet","-c","MANIFEST.sha256"],cwd=HOME_DIR,check=True)
    start=clocks()
    if sys.platform!="linux":ap.error("Linux CPU/resource accounting required")
    resource.setrlimit(resource.RLIMIT_AS,(4*1024**3,4*1024**3))
    inputs=fixed_inputs()
    expected=(HOME_DIR/"inputs"/(args.mode+".json")).read_text()
    if json.loads(expected)!=json.loads(dump(manifest(args.mode))):raise ValueError("frozen selection mismatch")
    args.out.mkdir(parents=True,exist_ok=False)
    if args.bench_receipt:shutil.copyfile(args.bench_receipt,args.out/"bench.json")
    identity=dict(mode=args.mode,inputs=inputs,kernel=file_hash(AXIS),system=platform.uname()._asdict(),
                  python=sys.version,arithmetic=subprocess.check_output([str(AXIS),"--version"],text=True).strip(),
                  build={f:file_hash(HOME_DIR/"build"/f) for f in ("axis.sha256","compiler.txt","libraries.txt","flags.txt")},
                  approval=args.execution_approval,implementation_approval="85b0412fcdd1383561dcf1cbcc597ecf83cfca13",
                  grade="DIAGNOSTIC_ONLY",worker_count=1,limits=MODES[args.mode],
                  source={p.name:file_hash(p) for p in [*sorted(HOME_DIR.glob("*.py")),*sorted((HOME_DIR/"src").glob("*"))]})
    write_json(args.out/"environment.json",identity)
    summary={};run_state="finished";identity_hash=file_hash(args.out/"environment.json")
    for root,kind,b in jobs(args.mode):
        if min(remain(start,MODES[args.mode][2:]))<=0:
            run_state="BUDGET";break
        res=run_job(root,kind,b,args.mode,args.out,start,identity_hash)
        summary[jobid(root,kind)]=res
        if set(res["statuses"])&BAD:
            run_state="stopped";break
    write_json(args.out/"run.json",{"state":run_state,"jobs":summary,
                                    "seconds":[b-a for a,b in zip(start,clocks())]})
    with (args.out/"RESULT_SHA256SUMS").open("x") as f:
        for p in sorted(args.out.iterdir()):
            if p.name!="RESULT_SHA256SUMS":f.write(file_hash(p)+"  "+p.name+"\n")
    return int(run_state!="finished")

if __name__=="__main__":sys.exit(main())
