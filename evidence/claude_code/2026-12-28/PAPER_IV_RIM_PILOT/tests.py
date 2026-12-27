"""Development checks ONLY. Never call run.run or integrate any of the 36 fixed points."""
import tempfile,hashlib,shutil,subprocess,sys,time
from pathlib import Path
from types import SimpleNamespace
from flint import arb,ctx
import config,entry,gate,quadrature,check,json
from numeric import bounds,undy,need
from fractions import Fraction
def reject(fn,label):
    try: fn()
    except (ValueError,FileNotFoundError,subprocess.CalledProcessError):
        print("REJECT",label,flush=True);return
    raise AssertionError("accepted damaged input: "+label)
def small_tests():
    ctx.prec=128
    ep=entry.run();need(ep["state"]=="PASS","entry");print("ENTRY",ep,flush=True)
    need(len(config.PILOT)==36 and len(set(config.PILOT))==36,"point schedule")
    need(config.PILOT[0]==("table",0,0,0) and config.PILOT[23]==("table",31,13,18),"table IDs")
    need(config.PILOT[24:32]==tuple(("axis",y,z,c) for y in ("5/16","1") for z in (1,6) for c in (-1,1)),"axis IDs")
    need(config.PILOT[32:]==(("mid","5/16",6,0),("mid","1/2",3,0),("mid","1",1,0),("mid","1",6,0)),"offtable IDs")
    for n in (8,9):
        trace=[dict(id=i,rect=[str(x) for x in r],depth=d,kind="leaf",m=12) for i,r,d in quadrature.roots(n)]
        need(quadrature.partition_check(n,trace)==n*n,"cover")
        reject(lambda:quadrature.partition_check(n,trace[:-1]),"missing leaf")
        reject(lambda:quadrature.partition_check(n,trace+[trace[0]]),"duplicate leaf")
        damaged=[dict(x) for x in trace];damaged[0]["rect"]=["0","1","0","1"]
        reject(lambda:quadrature.partition_check(n,damaged),"wrong geometry")
    R=quadrature.roots(8)[0][1]
    need(quadrature.split(R)[0]=="psi","tie psi")
    need(quadrature.split(quadrature.split(R)[1])[0]=="phi","long side")
    with tempfile.TemporaryDirectory() as td:
        root=Path(td); (root/"a").write_text("fixed\n")
        (root/"FROZEN.sha256").write_text(gate.manifest(root)); pin=gate.sha(root/"FROZEN.sha256")
        gate.freeze(pin,root)
        reject(lambda:gate.freeze("0"*64,root),"wrong manifest pin")
        (root/"a").write_text("broken\n")
        reject(lambda:gate.freeze(pin,root),"changed input")
        (root/"a").write_text("fixed\n");(root/"extra").touch()
        reject(lambda:gate.freeze(pin,root),"extra file")
        (root/"extra").unlink();(root/"a").unlink()
        reject(lambda:gate.freeze(pin,root),"missing input")
    a=SimpleNamespace(bundle="a"*40,frozen="b"*64)
    good="\n".join(("APPROVE PAPER_IV_RIM_PILOT ONCE","BUNDLE "+a.bundle,"FROZEN "+a.frozen,"CPU_SECONDS 36000","FORECAST_CPU_HOURS 200"))
    gate.approval_lines(good,a)
    for line in good.splitlines(): reject(lambda:gate.approval_lines(good.replace(line,"bad"),a),"approval "+line.split()[0])
    reject(lambda:gate.approval_lines(good+"\nAPPROVE PAPER_IV_RIM_PILOT ONCE",a),"duplicate approval")
    with tempfile.TemporaryDirectory() as td:
        out=Path(td)/"must-not-exist"
        cp=subprocess.run([sys.executable,"-B",str(Path(__file__).with_name("run.py")),"--bundle","a"*40,"--approval","b"*40,"--ruling","evidence/chat/2026-12-28/JUDGE_FAKE.md","--frozen","0"*64,"--out",str(out)],capture_output=True)
        need(cp.returncode!=0 and not out.exists(),"no switch should reject")
        print("REJECT missing Judge switch (no output)",flush=True)
def development():
    # Explicit off-pilot points (y,z,c) not any table nodes, not off-table 12.
    points=[("dev","3/4",2,"1/3"),("dev","3/4",2,1),("dev","1",2,"1/2")]
    for p in points:
        need(p[1:] not in [x[1:] for x in config.PILOT if x[0]!="table"],"pilot point forbidden")
        ctx.prec=128
        # The y,z of every dev point differ from the off-table and exact Chebyshev roots
        # (for y=3/4 or 1, compare rigorously with all 14 table y coordinates).
        y=config.q(p[1])
        for j in range(14):
            yt=config.coordinates(("table",0,j,0))[2]
            need(not y.overlaps(yt),"cannot exclude pilot point")
        results=[]
        t=time.process_time_ns()
        with tempfile.TemporaryDirectory() as td:
            out=Path(td); (out/"tickets").mkdir()
            for r in config.routes(p):
                base=out/"tickets"/("00_"+r); jp=base.with_suffix(".jsonl")
                route_start=time.process_time_ns()
                with jp.open("x") as f:
                    def journal(item):
                        f.write(json.dumps(item,sort_keys=True)+"\n");f.flush()
                    I,R=quadrature.integrate(p,r,journal)
                R.update(journal_sha256=gate.sha(jp),journal_bytes=jp.stat().st_size)
                gate.write(base.with_suffix(".json"),R)
                gate.write(base.with_suffix(".sha"),dict(sha256=gate.sha(base.with_suffix(".json"))))
                route_time=time.process_time_ns()-route_start
                check.route_check(out,0,r,p)
                results.append(I)
                print("DEV",p,r,"interval",I,"leaves",R["leaves"],"CPU seconds (with journal/packet)",route_time/1e9,flush=True)
                if r==config.routes(p)[0]:
                    with jp.open("a") as f: f.write("damaged\n")
                    reject(lambda:check.route_check(out,0,r,p),"damaged journal")

        ctx.prec=256
        need(max(I.lower() for I in results)<=min(I.upper() for I in results),"development route mismatch")
        print("DEV COMMON",p,"CPU seconds incl routes + structural checks",(time.process_time_ns()-t)/1e9,flush=True)
if __name__=="__main__":
    small_tests();development();print("TESTS PASS (no pilot execution)",flush=True)
