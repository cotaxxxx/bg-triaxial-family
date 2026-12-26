"""Separate approvals/stages, one pass only. No stage6 or production launcher."""
import sys
sys.dont_write_bytecode=True
import argparse,time,traceback,os
from gate import authorize,Budget,CAPS,write,env,output_hashes,sha
from pathlib import Path
def main():
    p=argparse.ArgumentParser()
    p.add_argument('stage',type=int,choices=(3,4,5))
    for k in ('bundle','approval','ruling','frozen','out'):p.add_argument('--'+k,required=True)
    p.add_argument('--judge-execution',action='store_true')
    p.add_argument('--eps',type=int,choices=(128,32,16));p.add_argument('--previous')
    a=p.parse_args()
    if a.stage==3 and (a.eps is not None or a.previous is not None):p.error('stage3 selects epsilon, no prior stage result path')
    # No numerical work before the approval and fresh output marker.
    out=authorize(a,a.stage);budget=Budget(CAPS[a.stage])
    write(out/'START.json',dict(stage=a.stage,bundle=a.bundle,approval=a.approval,frozen=a.frozen,eps=a.eps,
                                environment=env(),status='STARTED',previous_result=sha(Path(a.previous)/"RESULT.sha256") if a.previous else None))
    try:
        import flint,numpy
        from geometry import ctx
        from coefficients import check_arb
        write(out/'DEPENDENCIES.json',dict(python=sys.version,python_flint=flint.__version__,numpy=numpy.__version__,arb_precision=ctx.prec))
        check_arb()
        if a.stage in (3,4):
            from build import build
            from native import Native
            from stages34 import run3,run4
            lib=Native(build(out/'avx2','avx2'));budget.tighten()
            r=run3(out,lib,budget) if a.stage==3 else run4(out,a.eps,lib,budget)
            lib.environment()
        else:
            from pathlib import Path
            from stage5 import run5
            r=run5(out,Path(a.previous).resolve(),a.eps,budget)
        budget.tick()
        r.update(cpu_seconds=budget.used(),stage=a.stage)
        write(out/'SUMMARY.json',r)
    except BaseException as e:
        write(out/'STOP.json',dict(status='STOP',stage=a.stage,cpu_seconds=budget.used(),detail=repr(e),traceback=traceback.format_exc()))
        output_hashes(out);raise
    output_hashes(out)
    # Non-PASS cannot unlock next stage.
    if r['status']!='PASS':raise SystemExit(2)
if __name__=='__main__':main()
