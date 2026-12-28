# run.py / check.py end to end with NO kernel call: gate.authorize and quadrature.integrate are replaced by stand-ins; the tickets carry synthetic leaves with K := constant.
import sys,os,json,tempfile,time; from pathlib import Path; from types import SimpleNamespace
sys.path.insert(0,'pilot_run'); sys.dont_write_bytecode=True
import gate,quadrature as Q,run,check,config; from flint import arb,ctx; from numeric import dy,bounds
def fake(val,badroute=None,slow=0,boom=None):
    def integ(p,route,journal,guard):
        ctx.prec=128; guard(); n=8 if route.startswith("primary") else 9; tot=arb(0); et=arb(0); k=0
        if boom==(p,route): raise ValueError("leaf budget")
        for i,r,d in Q.roots(n):
            e=(8*Q.a(Q.area(r))*arb.pi()**2/2*arb(2)/arb(4)**12).upper(); v=arb(val if route!=badroute else val+0.01)*Q.a(Q.area(r)); journal(dict(id=i,rect=[str(x) for x in r],depth=0,prec=128,kind="leaf",m=12,err=dy(e),bounds=bounds(v),cert=[dict(M=dy(arb(1)),A=dy(arb(1)),B=dy(arb(1)),g=dy(arb(0)))]*2)); tot+=Q.from_bounds(bounds(v)); et+=e; k+=1
        if slow:
            t=time.process_time()
            while time.process_time()-t<slow: pass
        R=tot+arb(0,et.upper()); return R,dict(route=route,point=list(p),prec=128,leaves=k,depth=0,degree_counts={12:k},failures={},remainder=dy(et.upper()),interval=bounds(R),center=dy(R.mid()),halfwidth=dy(max((R.mid()-R.lower()).upper(),(R.upper()-R.mid()).upper())),upper=dy(R.upper()),timings_ns={},cpu_ns=0,wall_seconds=0.,rss_kib=0)
    return integ
real=Q.integrate; import resource; resource.setrlimit=lambda *a:None
def trial(name,f,**patch):
    with tempfile.TemporaryDirectory() as td:
        out=Path(td)/"o"; out.mkdir(); lock=open(Path(td)/"lock","w"); run.authorize=lambda a:(out,lock); Q.integrate=f; old={k:getattr(config,k) for k in patch}; [setattr(config,k,v) for k,v in patch.items()]
        so,se=sys.stdout,sys.stderr; sys.stdout=sys.stderr=open(os.devnull,"w")
        try: rc=run.run(None); 
        finally: sys.stdout,sys.stderr=so,se
        st=[x for x in ("FINISHED","STOP","EXHAUSTED") if (out/x).exists()]; why=json.loads((out/st[0]).read_text()).get("reason","")
        try: ck=check.main(out)
        except Exception as e: ck=repr(e)
        extra=""
        if rc==0:
            for t in ("00_primary8.jsonl","05_point.json","SUMMARY.json"):
                q=out/t if t=="SUMMARY.json" else out/"tickets"/t; b=q.read_bytes(); q.write_bytes(b.replace(b"1",b"2",1))
                try: check.main(out); extra+=" ACCEPTED damaged "+t
                except Exception as e: extra+=" rejects "+t
                q.write_bytes(b)
        print("%-34s"%name,"rc",rc,st,why,"| check:",ck,extra); [setattr(config,k,v) for k,v in old.items()]
trial("all fine",fake(-.3)); trial("comparator off by 0.01",fake(-.3,"referenceA")); trial("axis comparator off by 0.01",fake(-.3,"reference7")); trial("upper end above -1/128",fake(-.007)); trial("kernel failure at point 7",fake(-.3,boom=(config.PILOT[7],"referenceA"))); trial("forecast exceeded",fake(-.3,slow=.05),FORECAST=.05)
