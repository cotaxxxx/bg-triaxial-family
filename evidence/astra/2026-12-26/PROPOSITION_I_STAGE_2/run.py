"""Stage 2 only. No epsilon selection, stage 1, interpolation or research-PC action."""
import sys,os
sys.dont_write_bytecode=True
import argparse,traceback,json,time,platform
from pathlib import Path
from gate import authorize,Budget,write,env,output_hashes,need
from build import build
def parser():
    p=argparse.ArgumentParser()
    for n in ("bundle","approval","frozen","ruling","out"):p.add_argument("--"+n,required=True)
    p.add_argument("--judge-execution",action="store_true")
    return p
def main():
    a=parser().parse_args();out=authorize(a);budget=Budget(17100)
    write(out/"START.json",dict(bundle=a.bundle,approval=a.approval,frozen=a.frozen,environment=env(),status="STARTED"))
    try:
        from primary import (point,make_panels,degree,prepare,round_error,same_nodes,qual,pack,unpack,from_native,enc_panels)
        from geometry import A,PI,HALF,EPS,radius,F,trig,af,ctx
        from cert import direct_edges
        import flint,reference,rejection,audit
        from native import Native
        write(out/"DEPENDENCIES.json",dict(python=sys.version,python_flint=flint.__version__,arb_precision=ctx.prec))
        # Build before computation; two AVX2 packet implementations, native ISA and v3.
        lib=Native(build(out/"native","native"));peer=Native(build(out/"avx2","avx2"));budget.tighten()
        rejects=rejection.run();write(out/"REJECTIONS.json",rejects)
        for i in range(40):
            budget.tick();t0=budget.used();P=point(i)
            base=out/f"p{i:02d}";base.mkdir()
            panels=make_panels(P);q=degree(P,panels)
            table,trigs,rows,wt,ph,mom,me,we=prepare(P,panels,q)
            write(base/"table.json",table);write(base/"trig.json",trigs)
            prep=budget.used()-t0
            rnd,m=round_error(P,table);chi=qual(P,panels,q)
            t0=budget.used();bits,rowbits=lib.point(table,trigs);ct=budget.used()-t0
            second,rowbits2=lib.point(table,trigs);other,rowbits3=peer.point(table,trigs)
            need(bits==second==other and rowbits==rowbits2==rowbits3,"repeat/AVX2 bits")
            write(base/"native_rows.json",rowbits)
            same=same_nodes(P,rows,budget.tick);E=from_native(P,bits)
            need(all(abs(x-y).upper()<=rnd for x,y in zip(E,same)),"same-node Arb difference")
            # Persist each individual point even if later testing fails.
            write(base/"SAME.json",dict(raw=bits,arb=[pack(x) for x in same],round=pack(rnd),native_cpu=ct,prep_cpu=prep))
            reference_E,refpaths,re=reference.make(P,budget.tick)
            err=rnd+chi+ph
            # Outward integer endpoints before downstream W3, avoid a narrower serialized bound.
            epack=[pack(z+radius(err)) for z in E]
            vals=[unpack(x) for x in epack]
            wpack=pack(vals[2]/P["q3"]+radius(A(1)/2**70))
            W=unpack(wpack)
            need(all(x.overlaps(y) for x,y in zip(vals,reference_E)),"independent quadrature")
            need(W.rad()<=HALF and all(x.rad()/P["q3"]<=HALF for x in vals),"halfwidth")
            if P["surface"] and P["shape"]==(F(1),F(1)):need(W.contains(PI*PI/32),"sphere known value")
            write(base/"NUMERIC.json",dict(E=epack,W3=wpack,reference=[pack(x) for x in reference_E]))
            edges=direct_edges(P,panels)
            rec=dict(id=i,q=q,panels=enc_panels(panels),edge_paths=edges,reference_paths=refpaths,
                native=bits,repeat=second,avx2=other,same=[pack(x) for x in same],
                reference=[pack(x) for x in reference_E],reference_err=pack(re),E=epack,W3=wpack,
                round=pack(rnd),chi=pack(chi),phi=pack(ph),weight_err=pack(we),moment_err=pack(me),weight_sum=pack(wt),
                addition_depth=m,nodes=sum(x["n"] for x in table["rows"]),prep_cpu=prep,native_cpu=ct)
            write(base/"record.json",rec)
            audit.verify_point(out,i,budget.tick)
            write(base/"AUDIT.json",{"status":"PASS","cpu_used":budget.used()})
            print("point",i,"checks PASS",flush=True)
        first=point(0);tbl=json.loads((out/"p00/table.json").read_text())
        angle=[float.fromhex(x) for x in tbl["rows"][0]["angle"]]
        timings=[lib.timing(n,trig(n)[1],first["native"],angle) for n in (24,64,208,600)]
        write(out/"TIMING.json",timings)
        lib.environment();peer.environment()
        write(out/"SUMMARY.json",dict(status="PENDING_EXTERNAL_REPRO",points=40,cpu_used=budget.used(),
              a_to_e="PASS",f_local="PASS",g="PASS",h="RECORDED",external_peer="NOT RUN",
              conclusion="No choice of epsilon; no production readiness decision."))
    except BaseException as e:
        write(out/"STOP.json",dict(status="STOP",cpu_used=budget.used(),detail=repr(e),traceback=traceback.format_exc()))
        output_hashes(out);raise
    output_hashes(out)
if __name__=="__main__":main()
