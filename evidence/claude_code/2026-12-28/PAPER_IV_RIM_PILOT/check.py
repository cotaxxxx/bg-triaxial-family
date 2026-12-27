"""Read-only structural/arithmetical ticket check. No kernel re-execution."""
import json,re,sys
from pathlib import Path
from fractions import Fraction as F
from flint import arb,ctx
from gate import sha,need
from config import PILOT,routes,ORDER,NODES,FORECAST
from quadrature import partition_check,area
from numeric import a
def dy(x):
    m,e=x
    return F(int(m))*F(2)**int(e)
def read(p): return json.loads(p.read_text())
def verify_hashes(out):
    rows=(out/"RESULT.sha256").read_text().splitlines()
    seen=set()
    for row in rows:
        h,n=row.split("  ",1)
        p=out/n
        need(re.fullmatch("[0-9a-f]{64}",h) and n not in seen and p.resolve().is_relative_to(out.resolve()) and p.is_file() and not p.is_symlink() and sha(p)==h,"result file "+n)
        seen.add(n)
    need(seen=={p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file() and p.name!="RESULT.sha256"},"result inventory")
def route_check(out,i,r,p):
    base=out/"tickets"/f"{i:02d}_{r}"
    packet=read(base.with_suffix(".json")); journal=base.with_suffix(".jsonl")
    need(read(base.with_suffix(".sha"))["sha256"]==sha(base.with_suffix(".json")),"ticket sha")
    need(packet["route"]==r and packet["point"]==list(p) and packet["prec"] in (128,256),"route identity")
    need(packet["journal_sha256"]==sha(journal) and packet["journal_bytes"]==journal.stat().st_size,"journal sha")
    ev=[json.loads(x) for x in journal.read_text().splitlines()]
    phase=[x for x in ev if x["kind"] in ("leaf","split")]
    need(partition_check(8 if r.startswith("primary") else 9,phase)==packet["leaves"],"leaf coverage")
    leaves=[x for x in phase if x["kind"]=="leaf"]
    if packet["prec"]==256:
        k=len(phase)
        need(ev[k]["kind"]=="precision" and ev[k]["prec"]==256,"precision marker")
        high=ev[k+1:]
        need(len(high)==len(leaves) and all(v["kind"]=="leaf256" and all(u[z]==v[z] for z in ("id","rect","m","depth")) for u,v in zip(leaves,high)),"changed partition")
        leaves=high
    else: need(len(ev)==len(phase),"unexpected event")
    low=F(0);high=F(0);err=F(0)
    for x in leaves:
        need(x["m"] in ORDER and len(x["cert"])==2,"degree or cert")
        for C in x["cert"]:
            need(dy(C["A"])>0 and dy(C["B"])>0 and dy(C["g"])>-F(1,2) and dy(C["M"])>=0,"cert lower")
        ar=area(tuple(F(v) for v in x["rect"]))
        e=dy(x["err"])
        need(0<=e<=ar/65536,"leaf error")
        ctx.prec=256
        formula=8*a(ar)*arb.pi()**2/2*sum(a(dy(C["M"])) for C in x["cert"])/arb(4)**x["m"]
        need(formula<=a(e),"leaf formula")
        l,u=map(dy,x["bounds"]);need(l<=u,"leaf interval")
        low+=l;high+=u;err+=e
    L,U=map(dy,packet["interval"]);mid=dy(packet["center"]); rad=dy(packet["halfwidth"])
    need(err<=dy(packet["remainder"])<=F(1,65536),"total remainder")
    need(L<=low-err<=high+err<=U,"recorded sum enclosure")
    need(max(mid-L,U-mid)<=rad<=F(1,16384) and U==dy(packet["upper"]),"node width")
    return L,U
def main(out):
    verify_hashes(out)
    if not (out/"FINISHED").is_file():
        need((out/"STOP").is_file() or (out/"EXHAUSTED").is_file(),"missing terminal state")
        print("PARTIAL: hashes verified; no complete pilot adoption");return 2
    need(not any((out/n).exists() for n in ("STOP","EXHAUSTED")),"conflicting state")
    Fini=read(out/"FINISHED");need(Fini["summary_sha256"]==sha(out/"SUMMARY.json") and Fini["inventory_sha256"]==sha(out/"inventory.json"),"terminal hashes")
    inv=read(out/"inventory.json")
    need(inv=={p.relative_to(out).as_posix():sha(p) for p in sorted((out/"tickets").iterdir())},"ticket inventory")
    s=read(out/"SUMMARY.json")
    need(s["status"]=="PENDING_JUDGE" and s["points_done"]==36 and len(s["records"])==36,"summary")
    syms={}; T=0
    for i,p in enumerate(PILOT):
        ctx.prec=128
        rs=routes(p); vals=[route_check(out,i,r,p) for r in rs]
        L,U=max(a for a,b in vals),min(b for a,b in vals)
        need(L<=U and vals[0][1]<-F(1,128),"point decision")
        if p[0]!="table" and p[1]=="1":
            if p[2] in syms: L,U=max(L,syms[p[2]][0]),min(U,syms[p[2]][1])
            need(L<=U,"y=1");syms[p[2]]=(L,U)
        pp=out/"tickets"/f"{i:02d}_point.json"; rec=read(pp)
        need(read(pp.with_suffix(".sha"))["sha256"]==sha(pp) and rec["point"]==list(p) and rec["index"]==i and rec["state"]=="PASS","point ticket")
        rr=s["records"][i];need(rr["index"]==i and rr["sha256"]==sha(pp) and rr["cpu_ns"]>=rec["cpu_ns"]>=0,"timing link")
        if i<24:T=max(T,rr["cpu_ns"])
    need(T==s["T_ns"] and 5*NODES*T<=4*FORECAST*3600*10**9,"forecast")
    print("PASS ticket structure, hashes, coverage and arithmetic; not an independent kernel replay")
    return 0
if __name__=="__main__": sys.exit(main(Path(sys.argv[1]).resolve()))
