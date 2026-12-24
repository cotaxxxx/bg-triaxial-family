"""Only pre-registered nonpilot development boxes; never calls jobs or run_job."""
import json, subprocess, sys
from fractions import Fraction as F
from pathlib import Path
from geometry import HOME_DIR, region, geometry, daughters
from run import stage, method, Stop, dump
from check import stage_check,c1_check
def main():
    out=HOME_DIR/"dev"
    reg=json.loads((HOME_DIR/"DEV_BOXES.json").read_text())["boxes"]
    pilot=json.loads((HOME_DIR/"inputs/pilot.json").read_text())
    assert all(tuple(x["root"]) not in {tuple(y["root"]) for y in pilot} for x in reg)
    result=out/"tests.jsonl"
    with result.open("x",buffering=1) as fp:
        p=subprocess.run([str(HOME_DIR/"build/entry"),"--synthetic"],capture_output=True,text=True)
        fp.write(dump(dict(artificial=True,code=p.returncode,stdout=p.stdout,stderr=p.stderr))+"\n")
        for x in reg:
            b=tuple(map(F,x["box"]));r=x["root"];z=region(r[3]);parent=geometry(r)
            for c in x["path"]:parent=daughters(parent,geometry(r))[2+int(c)]
            assert b==parent
            for n in (6,10):
                row=dict(box=x,n=n,method=method(z,n,b))
                try:
                    raw,times=stage(r[0],z,n,b,(12,25))
                    row.update(raw=raw,seconds=times)
                    (c1_check if row["method"]=="C1" else stage_check)(raw,r,b,n)
                    from run import decision
                    row.update(status="CHECKED",decision=decision(raw))
                except Stop as e:row.update(status=e.state,reason=e.reason,stdout=getattr(e,"stdout",""),stderr=getattr(e,"stderr",""))
                except Exception as e:row.update(status="CHECK_FAILED",reason=repr(e))
                fp.write(dump(row)+"\n");print(x["id"],n,row["status"],row.get("decision"),row.get("reason"),flush=True)
if __name__=="__main__":main()
