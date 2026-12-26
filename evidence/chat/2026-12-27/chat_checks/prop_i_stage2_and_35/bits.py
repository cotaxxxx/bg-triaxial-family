import sys,json,time;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s2')
from pathlib import Path
from gate import verify_output
from native import Native
from build import build
import tempfile
src=Path('/home/claude/r_s2/z/out');verify_output(src);print('RESULT.sha256 verified')
d=Path(tempfile.mkdtemp());lib=Native(build(d/'a','avx2'));lib2=Native(build(d/'n','native'))
ok=ok2=0;nd=0;t=0
for i in range(40):
    p=src/f'p{i:02d}';j=lambda n:json.loads((p/n).read_text());tb,tr,rec=j('table.json'),j('trig.json'),j('record.json')
    t0=time.process_time();a,rows=lib.point(tb,tr);t+=time.process_time()-t0;nd+=rec['nodes'];ok+=a==rec['native'] and rows==j('native_rows.json');b,r2=lib2.point(tb,tr);ok2+=b==a and r2==rows
print('this machine: avx2 bit-identical',ok,'native identical',ok2,'of 40; nodes',nd,'ns/node incl. overhead here',t/nd*1e9)
print('research PC native s total',sum(json.loads((src/f'p{i:02d}/record.json').read_text())['native_cpu'] for i in range(40)),'prep s mean',sum(json.loads((src/f'p{i:02d}/record.json').read_text())['prep_cpu'] for i in range(40))/40)
