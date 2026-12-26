import sys,time,json;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s35b')
from pathlib import Path
import stages34,stage5;from native import Native
from build import build
from gate import write,output_hashes
class B:
    @staticmethod
    def tick():pass
T=time.process_time;o4,o5=Path('/tmp/q4'),Path('/tmp/q5');o4.mkdir();o5.mkdir()
lib=Native(build(o4/'avx2','avx2'));t=T();r=stages34.run4(o4,16,lib,B);print('stage4',r['status'],r['points'],r['comparisons'],'cpu %.0f'%(T()-t),flush=True)
write(o4/'START.json',dict(stage=4));write(o4/'SUMMARY.json',dict(r));output_hashes(o4)
t=T();r=stage5.run5(o5,o4,16,B);print('stage5 cpu %.0f'%(T()-t));write(o5/'START.json',dict(stage=5));write(o5/'SUMMARY.json',dict(r));output_hashes(o5)
print(json.dumps(r['estimate'],indent=0))
