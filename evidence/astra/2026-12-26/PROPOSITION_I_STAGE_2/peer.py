"""Separate approved AVX2 machine run. Read-only input from the stage 2 record."""
import sys
sys.dont_write_bytecode=True
import json
from pathlib import Path
from run import parser
from gate import authorize,Budget,write,env,output_hashes,verify_output,need
from build import build
from native import Native
def main():
    p=parser();p.add_argument("--primary",required=True);a=p.parse_args()
    src=Path(a.primary).resolve();verify_output(src)
    summary=json.loads((src/"SUMMARY.json").read_text());start=json.loads((src/"START.json").read_text())
    need(summary["status"]=="PENDING_EXTERNAL_REPRO" and summary["points"]==40,"primary incomplete")
    need(start["bundle"]==a.bundle and start["frozen"]==a.frozen,"source bundle")
    here=env();need(here["machine_id_sha"] and start["environment"]["machine_id_sha"] and
        here["machine_id_sha"]!=start["environment"]["machine_id_sha"],"different machine receipt")
    out=authorize(a,peer=True);budget=Budget(900)
    write(out/"START.json",dict(bundle=a.bundle,frozen=a.frozen,approval=a.approval,environment=here))
    try:
        nat=Native(build(out/"avx2","avx2"));budget.tighten()
        for i in range(40):
            budget.tick();p=src/f"p{i:02d}"
            j=lambda name:json.loads((p/name).read_text())
            t=j("table.json");tr=j("trig.json");rec=j("record.json")
            a0,rows=nat.point(t,tr)
            need(a0==rec["native"] and rows==j("native_rows.json"),"cross-machine bit mismatch")
            write(out/f"p{i:02d}.json",{"id":i,"status":"PASS","bits":a0})
        write(out/"SUMMARY.json",{"status":"PEER_PASS","cpu_used":budget.used(),"points":40})
    except BaseException as e:
        write(out/"STOP.json",{"status":"STOP","detail":repr(e),"cpu_used":budget.used()});output_hashes(out);raise
    output_hashes(out)
if __name__=="__main__":main()
