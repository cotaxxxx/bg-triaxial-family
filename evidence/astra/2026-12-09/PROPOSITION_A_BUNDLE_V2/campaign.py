"""Run workers and structural verification within one aggregate budget (Linux)."""
import argparse
import os
from pathlib import Path
import resource
import signal
import subprocess
import sys
import time
from geometry import HOME_DIR
from run import MODES,clocks,remain,write_json

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("mode",choices=("pilot","production"));ap.add_argument("out",type=Path)
    ap.add_argument("--execution-approval",required=True);ap.add_argument("--bench-receipt",type=Path,required=True)
    a=ap.parse_args()
    top=a.out.absolute();top.mkdir(parents=True,exist_ok=False)
    t=clocks();limits=MODES[a.mode][2:]
    result=top/"result";receipt=top/"campaign.json"
    commands=[[sys.executable,"-B",str(HOME_DIR/"run.py"),a.mode,str(result),"--execution-approval",a.execution_approval,
               "--bench-receipt",str(a.bench_receipt.absolute())],
              [sys.executable,"-B",str(HOME_DIR/"check.py"),a.mode,str(result),str(top/"verification.json")]]
    journal=[]
    for step,cmd in enumerate(commands):
        cpu,wall=remain(t,limits)
        if min(cpu,wall)<=0:break
        def cap():
            resource.setrlimit(resource.RLIMIT_AS,(4*1024**3,4*1024**3))
            if step:signal.setitimer(signal.ITIMER_PROF,cpu)
        proc=subprocess.Popen(cmd,preexec_fn=cap,start_new_session=True)
        try:
            status=proc.wait(timeout=wall)
        except (subprocess.TimeoutExpired,KeyboardInterrupt):
            os.killpg(proc.pid,signal.SIGTERM);proc.wait()
            journal.append({"step":step,"status":"BUDGET_OR_INTERRUPT"});break
        journal.append({"step":step,"code":status})
        if step==0 and not (result/"RESULT_SHA256SUMS").is_file():break
    remaining=remain(t,limits)
    complete=len(journal)==2 and all(x.get("code")==0 for x in journal) and min(remaining)>=0
    write_json(receipt,{"completed":complete,"steps":journal,"caps":limits,"remaining":remaining})
    return int(not complete)
if __name__=="__main__":sys.exit(main())
