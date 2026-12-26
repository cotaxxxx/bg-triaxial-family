"""One development-only comparison. Not a P rerun nor an I point evaluator."""
import argparse
import ctypes
import hashlib
import json
import os
import platform
import resource
import shutil
import signal
import sqlite3
import statistics
import sys
import time
import zipfile
from fractions import Fraction
from pathlib import Path
import register

ROOT = Path(__file__).resolve().parent
ZIP_SHA = "80cb5f772b93aa560a56a3c125fd86ee32052fe341348dc3f54741324a1e62cd"
DB_SHA = "37fffc4d1445bfefdf0499935e751398ddc49661665f8bf44643f016bf435d0b"
SELECTION_SHA = "ac6f9d96409c0faa92fd92e1ea137e36d611b0b250cd1738bd077ab12a3ee957"
P_FILES = {
    "angular.py":"ecabda21a0458a4ce04598e060def576b0e00d8fc76c15a7eb9f9f42cdd2e8f2",
    "other.py":"0dd1108bd265e2f55cab94d265b42207fe17296feb3bce2f2a1bf6617b60de91",
    "kernel.py":"b9fc179ef26910bed0271860fa857ca7267c99d5659ea86e677127b91b639df6",
    "axis.py":"00ae3076133daf20f9ef4af7024dac96c64ec5b950f5ada5b6b06f847586c47d",
    "grid.py":"a361bbeb5e5d50c98f0a5f57167f5b4be7fc6c49501e88995a289b35ea735239",
    "bounds.py":"63ea43595c42943e91a1cf703611c91201d390fd77106589c92d89c7dc88b53f",
    "cover.py":"f797e6657ca906fda6557600bccc2310cb81a149d666a17e86fa8e280d0cf2c6",
    "cover.json":register.COVER_SHA,
    "poly.py":"10ef292a3365a9d94bb42b99a62a0f80ba5dbf966d0711cc5c40e123e388edc9",
}
D=1<<64
LIMIT=Fraction(1,65536)
CPU_LIMIT=6900  # 115 min, single process. Keep 300 CPU-s for development/build overhead.
LABELS=("A","B","G","F","F-prime")

def require(ok,why):
    if not ok:
        raise RuntimeError(str(why))

def dump(x):
    return register.dump(x)

def h(path):
    d=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):
            d.update(chunk)
    return d.hexdigest()

def write(path,x):
    with path.open("x",encoding="utf-8") as f:
        f.write(dump(x)+"\n")

def exact_dyadic(x):
    # python-flint exact arb -> mantissa and exponent. Never approximate
    # the inputs or weights by floating point / rounded decimal strings.
    require(x.is_exact(),"inexact midpoint/radius")
    a,b=x.man_exp()
    return int(a),int(b)

def ball(x):
    m,e=exact_dyadic(x.mid())
    r,f=exact_dyadic(x.rad())
    require(r>=0,"negative radius")
    return f"{m} {e} {r} {f}"

def dyadic(n,e):
    return Fraction(n<<e) if e>=0 else Fraction(n,1<<(-e))

def exact_interval(row):
    return Fraction(row["lo"],D),Fraction(row["hi"],D)

def half(I):
    return (I[1]-I[0])/2

def native_lib(path):
    lib=ctypes.CDLL(str(path))
    lib.p_eval.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_char_p,
                         ctypes.POINTER(ctypes.c_char),ctypes.c_size_t]
    lib.p_eval.restype=ctypes.c_int
    lib.p_controls.restype=ctypes.c_int
    lib.p_flint_version.restype=ctypes.c_char_p
    require(lib.p_controls()==31,"negative controls not passed")
    return lib

def native(lib,j,central,point,nodes):
    start=time.process_time_ns()
    inp=" ".join(ball(x) for x in (*point,*(x for pair in nodes for x in pair)))
    out=ctypes.create_string_buffer(2**20)
    status=lib.p_eval(j,int(central),inp.encode("ascii"),out,len(out))
    require(status==0,("native kernel stopped",status,out.value.decode(errors="replace")))
    lo,hi,e,n,m,cert,quad,trace=out.value.decode("ascii").split()
    lo,hi,e,n,m,cert,quad=map(int,(lo,hi,e,n,m,cert,quad))
    interval=(dyadic(lo,e),dyadic(hi,e))
    require(interval[0]<=interval[1] and n>0 and (m>0 if j in (2,4) else m==0),"native receipt")
    require(all(x in "WCX" for x in trace),"native trace")
    return interval,dict(lo=str(interval[0]),hi=str(interval[1]),half=str(half(interval)),
                         panels=[n,m] if j in (2,4) else n,
                         cert_ns=cert,quad_ns=quad,ns=time.process_time_ns()-start,
                         trace=trace)

def legacy(kernel,angular,poly,key,point,central):
    # The original function is executed unchanged. The wrapper records
    # certification outcomes and CPU only, then is removed.
    trace=[]
    cert_ns=0
    original=angular.certify
    def timed(fn,*args):
        nonlocal cert_ns
        ncalls=0
        def wrap(*xs):
            nonlocal ncalls
            ncalls+=1
            return fn(*xs)
        start=time.process_time_ns()
        res=original(wrap,*args)
        cert_ns+=time.process_time_ns()-start
        trace.append("X" if res is None else "W" if ncalls==1 else "C")
        return res
    angular.certify=timed
    start=time.process_time_ns()
    try:
        row=kernel.calc(key[0],*point,0,False,central)
    finally:
        angular.certify=original
    wall=time.process_time_ns()-start
    rec=poly.receipt(key,row)
    poly.readrow(key,rec)
    interval=exact_interval(rec)
    return interval,dict(lo=str(interval[0]),hi=str(interval[1]),half=str(half(interval)),
                         panels=row["panels"],cert_ns=cert_ns,
                         quad_ns=round(row["quad"]*10**9),ns=wall,trace="".join(trace))

def first_trace(a,b):
    for index,(x,y) in enumerate(zip(a,b)):
        if (x=="X")!=(y=="X"):
            return {"certification_call":index,"native":x,"legacy":y,
                    "meaning":"first accept/reject divergence; numerical enclosure cause not established"}
    if len(a)!=len(b):
        return {"meaning":"certification trace lengths differ; requires review"}
    return None

def sample_rows(db,grid,poly,plan):
    for d in plan["groups"]:
        j=d["j"]
        for k in d["keys"]:
            ident=dump(k)
            row=db.execute("select stage,data,seal from ledger where id=?",(ident,)).fetchone()
            require(row is not None,("missing ledger id",k))
            stage,raw,seal=row
            data=json.loads(raw)
            require(data["key"]==k and grid.sha(data)==seal and raw==grid.dump(data),
                    ("ledger seal",k))
            require(stage==int(j in (3,4)),("ledger stage",k))
            poly.readrow(k,data)
            yield tuple(k),data

def compare(args):
    require(sys.flags.optimize==0 and sys.dont_write_bytecode,"use python -B, not -O")
    require(args.development_only=="YES","only a non-research-PC development host")
    require(0<args.cpu_limit<=CPU_LIMIT,"CPU cap")
    # All actual numerical work is in this process, including native code.
    # No children / workers. CPU quota includes both implementations.
    old=resource.getrlimit(resource.RLIMIT_CPU)
    hard=min(args.cpu_limit+2,old[1]) if old[1]>=0 else args.cpu_limit+2
    soft=min(args.cpu_limit,hard)
    resource.setrlimit(resource.RLIMIT_CPU,(soft,hard))
    def expired(*_):
        raise TimeoutError("development CPU budget")
    signal.signal(signal.SIGXCPU,expired)
    base=args.baseline.resolve()
    for name,expected in P_FILES.items():
        require(h(base/name)==expected,("frozen source",name))
    plan_path=ROOT/"selection.json"
    require(h(plan_path)==SELECTION_SHA,"selection hash")
    plan=json.loads(plan_path.read_text())
    require(plan==json.loads(dump(register.make(base/"cover.json"))),"selection rule")
    require(h(args.result)==ZIP_SHA,"result ZIP SHA-256")
    # Check dependencies/control inputs before creating the result directory.
    for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"):
        os.environ[k]="1"
    import flint, numpy
    require(flint.__version__=="0.9.0" and numpy.__version__=="2.3.5","pinned baseline versions")
    flint.ctx.prec=128
    flint.ctx.threads=1
    sys.path.insert(0,str(base))
    import angular, kernel, grid, poly
    for mod in (angular,kernel,grid,poly):
        require(Path(mod.__file__).resolve().parent==base,("unexpected import",mod))
    lib=native_lib(args.library.resolve())
    A=flint.arb
    # G/F' use the frozen global q16 nodes. A/B/F generate the same
    # degree roots each point, exactly as other.calc does.
    common16=angular.nodes
    tables=register.design(base/"cover.json")
    out=args.output.resolve()
    require(not out.is_relative_to(base) and not out.is_relative_to(ROOT),"output outside sources")
    out.mkdir(parents=True,exist_ok=False)
    metadata={"evidence":"DIAGNOSTIC_ONLY","python":platform.python_version(),
              "numpy":numpy.__version__,"python_flint":flint.__version__,
              "native_flint":lib.p_flint_version().decode(),
              "platform":platform.platform(),"cpu":{"machine":platform.machine(),"processor":platform.processor()},
              "precision":128,"threads":1,"zip_sha256":ZIP_SHA,
              "selection_sha256":SELECTION_SHA,"native_so_sha256":h(args.library),
              "cpu_limit":soft,"cpu_clock":"CLOCK_PROCESS_CPUTIME_ID / process_time_ns",
              "negative_controls":31,"start_ns":time.time_ns()}
    try:
        write(out/"metadata.json",metadata)
        with zipfile.ZipFile(args.result) as z:
            names=[x for x in z.infolist() if Path(x.filename).name=="run.db" and not x.is_dir()]
            require(len(names)==1,"one run.db")
            require(not any(Path(x.filename).name in ("run.db-wal","run.db-shm","run.db-journal")
                            for x in z.infolist()),"unexpected SQLite companion file")
            with z.open(names[0]) as f,(out/"run.db").open("xb") as g:
                shutil.copyfileobj(f,g)
        require(h(out/"run.db")==DB_SHA,"run.db SHA-256")
        db=sqlite3.connect((out/"run.db").as_uri()+"?mode=ro&immutable=1",uri=True)
        rows=[]
        with db,(out/"comparisons.jsonl").open("x",encoding="utf-8",buffering=1) as log:
            for seq,(key,saved) in enumerate(sample_rows(db,grid,poly,plan)):
                j=key[0];table=tables[j]
                point=grid.node(table,key)
                central=2*key[4]+1==table["rows"][key[1]][3]
                q=[24,20,16,16,16][j]
                # Alternate order; include fresh per-point node generation
                # in native's time for A/B/F. Do not change the baseline.
                def run_native():
                    start=time.process_time_ns()
                    nodes=common16 if j in (2,4) else [A.legendre_p_root(q,i,weight=True) for i in range(q)]
                    I,r=native(lib,j,central,point,nodes)
                    r["ns"]=time.process_time_ns()-start
                    return I,r
                def run_legacy():
                    return legacy(kernel,angular,poly,key,point,central)
                if seq%2:
                    L,l=run_legacy();N,n=run_native()
                else:
                    N,n=run_native();L,l=run_legacy()
                S=exact_interval(saved)
                overlap=max(N[0],L[0],S[0])<=min(N[1],L[1],S[1])
                ok=overlap and 0<=half(N)<=LIMIT and 0<=half(L)<=LIMIT and 0<=half(S)<=LIMIT
                row={"id":key,"native":n,"python":l,"saved":{"lo":saved["lo"],"hi":saved["hi"],
                          "panels":saved["panels"],"seal":grid.sha(saved)},
                     "pass":ok,"triple_overlap":overlap,
                     "panel_difference":n["panels"]!=l["panels"] or n["panels"]!=saved["panels"],
                     "first_divergence":first_trace(n["trace"],l["trace"])}
                log.write(dump(row)+"\n");log.flush()
                rows.append(row)
                require(ok,("point comparison",key))
                if time.process_time()>=soft-5:
                    raise TimeoutError("development CPU reserve")
        db.close()
        require(len(rows)==1000 and all(sum(r["id"][0]==j for r in rows)==200 for j in range(5)),
                "sample incomplete")
        reports=[]
        for j in range(5):
            selected=[r for r in rows if r["id"][0]==j]
            times={}
            for impl in ("native","python"):
                times[impl]={field:{
                    "mean_seconds":statistics.mean(r[impl][field] for r in selected)/1e9,
                    "median_seconds":statistics.median(r[impl][field] for r in selected)/1e9}
                    for field in ("ns","quad_ns","cert_ns")}
            reports.append({"table":LABELS[j],"count":len(selected),
                "pass":sum(r["pass"] for r in selected),
                "panel_differences":sum(r["panel_difference"] for r in selected),
                "against_python":sum(r["native"]["panels"]!=r["python"]["panels"] for r in selected),
                "against_saved":sum(r["native"]["panels"]!=r["saved"]["panels"] for r in selected),
                "max_half_native":str(max(Fraction(r["native"]["half"]) for r in selected)),
                "times":times,
                "speedup":times["python"]["ns"]["mean_seconds"]/times["native"]["ns"]["mean_seconds"]})
        report={"status":"PASS" if not any(r["panel_difference"] for r in rows) else "INTERVAL_PASS_PANEL_REVIEW",
                "tables":reports,"cpu_seconds":time.process_time(),"finish_ns":time.time_ns()}
        write(out/"report.json",report)
        print(json.dumps(report,ensure_ascii=False,indent=2))
    except BaseException as error:
        write(out/"failed.json",{"error":repr(error),"cpu_seconds":time.process_time()})
        raise

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--baseline",type=Path,required=True)
    parser.add_argument("--result",type=Path,required=True)
    parser.add_argument("--library",type=Path,default=ROOT/"libpfast.so")
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--development-only",required=True)
    parser.add_argument("--cpu-limit",type=int,default=CPU_LIMIT)
    compare(parser.parse_args())
