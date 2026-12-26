import sys;sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/s2')
import run
from pathlib import Path
def fake(a):
    out=Path(a.out);out.mkdir();return out
run.authorize=fake;run.range=lambda n:[5,8]
run.main()
