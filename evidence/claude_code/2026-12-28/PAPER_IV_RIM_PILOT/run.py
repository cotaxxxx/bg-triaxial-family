"""One serial 36-point run, separately approved. No resume or subset switch."""
import sys,os
sys.dont_write_bytecode=True
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","BLIS_NUM_THREADS"):
    os.environ[k]="1"
import argparse,time,signal,json,traceback,resource
from gate import authorize,need,write,sha,result_hashes
def clock_ns():
    r=resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time_ns()+int((r.ru_utime+r.ru_stime)*1e9)
def run(args):
    from config import PILOT,routes,LIMIT,NODES,FORECAST
    from numeric import undy,bounds,dy
    from flint import arb,ctx
    import entry,quadrature
    out,lock=authorize(args)
    start=time.monotonic()
    records=[]; symmetric={}; max_table=0; current=None
    def timeout(*_): raise TimeoutError("CPU budget or external signal")
    def guard():
        if clock_ns()>=35990*10**9: raise TimeoutError("10 CPU hour cap (10-second stop reserve)")
    signal.signal(signal.SIGXCPU,timeout);signal.signal(signal.SIGTERM,timeout);signal.signal(signal.SIGINT,timeout)
    resource.setrlimit(resource.RLIMIT_CPU,(35995,36000))
    def ticket(name,obj):
        p=out/"tickets"/(name+".json")
        write(p,obj); write(p.with_suffix(".sha"),dict(sha256=sha(p)))
        return p
    try:
        write(out/"ENTRY.json",entry.run());guard()
        for ix,p in enumerate(PILOT):
            current=dict(index=ix,point=list(p),routes=[])
            t=clock_ns()
            ctx.prec=128
            intervals=[]
            for route in routes(p):
                guard()
                prefix=f"{ix:02d}_{route}"
                jp=out/"tickets"/(prefix+".jsonl")
                jp.parent.mkdir(exist_ok=True)
                route_start=clock_ns(); route_wall=time.monotonic()
                with jp.open("x",encoding="utf-8") as f:
                    def journal(item):
                        f.write(json.dumps(item,sort_keys=True,allow_nan=False)+"\n")
                        f.flush()
                    try:
                        I,R=quadrature.integrate(p,route,journal,guard)
                    except BaseException as e:
                        journal(dict(kind="route_failure",reason=type(e).__name__+": "+str(e),cpu_ns=clock_ns()-route_start,wall_seconds=time.monotonic()-route_wall,rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
                        os.fsync(f.fileno());raise
                    os.fsync(f.fileno())
                R.update(journal_sha256=sha(jp),journal_bytes=jp.stat().st_size)
                ticket(prefix,R)
                current["routes"].append(R)
                intervals.append(I)
            # Intersection of exact outward endpoints: shared point across every route.
            ctx.prec=256
            lows=[I.lower() for I in intervals]; highs=[I.upper() for I in intervals]
            lo=max(lows);hi=min(highs)
            need(lo<=hi,"route intervals disjoint")
            if p[0]!="table" and p[1]=="1":
                key=p[2]
                if key in symmetric: lo,hi=max(lo,symmetric[key][0]),min(hi,symmetric[key][1])
                need(lo<=hi,"y=1 angular intervals disjoint")
                symmetric[key]=(lo,hi)
            need(intervals[0].upper()<-arb(1)/128,"primary upper not below -1/128")
            current.update(state="PASS",intersection=[dy(lo),dy(hi)],
                           comparison_differences=[bounds(intervals[0]-v) for v in intervals[1:]],
                           cpu_ns=clock_ns()-t)
            # point time includes all route records; point packet commit overhead measured separately
            pt=ticket(f"{ix:02d}_point",current)
            elapsed=clock_ns()-t
            records.append(dict(index=ix,cpu_ns=elapsed,sha256=sha(pt)))
            if p[0]=="table":
                max_table=max(max_table,elapsed)
                if 5*NODES*max_table>4*FORECAST*3600*10**9:
                    raise ValueError("200 CPU hour forecast exceeded")
            guard()
        need(len(records)==36,"incomplete pilot")
        result=dict(status="PENDING_JUDGE",classification="DIAGNOSTIC_ONLY",points_done=36,
                    T_ns=max_table,forecast_cpu_hours=5*NODES*max_table/(4*3600*10**9),
                    cpu_ns=clock_ns(),wall_seconds=time.monotonic()-start,records=records)
        write(out/"SUMMARY.json",result)
        write(out/"inventory.json",{p.relative_to(out).as_posix():sha(p) for p in sorted((out/"tickets").iterdir())})
        write(out/"FINISHED",dict(summary_sha256=sha(out/"SUMMARY.json"),inventory_sha256=sha(out/"inventory.json")))
        result_hashes(out); print(json.dumps(result,sort_keys=True)); return 0
    except BaseException as e:
        status="EXHAUSTED" if isinstance(e,TimeoutError) and clock_ns()>=35990*10**9 else "STOP"
        write(out/status,dict(reason=str(e),traceback=traceback.format_exc(),current=current,points_done=len(records),cpu_ns=clock_ns(),wall_seconds=time.monotonic()-start,records=records))
        result_hashes(out)
        print(status+": "+str(e),file=sys.stderr);return 2
    finally: lock.close()
if __name__=="__main__":
    p=argparse.ArgumentParser(allow_abbrev=False)
    for k in ("bundle","approval","ruling","frozen","out"): p.add_argument("--"+k,required=True)
    p.add_argument("--judge-execution",action="store_true")
    sys.exit(run(p.parse_args()))
