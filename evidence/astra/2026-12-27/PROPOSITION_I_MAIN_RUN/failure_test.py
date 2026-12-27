"""Fail-closed paths, disposable fixture only."""
from tests import fixture,interrupt
from gate import need
from pathlib import Path
import subprocess,tempfile

def fail(home,argv,reason):
 r=subprocess.run(argv,cwd=home,capture_output=True)
 need(r.returncode==1 and reason in r.stderr.decode(),'unexpected failure path: '+r.stderr.decode()[-200:])
 print('rejected',reason,flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as temp:
  root=Path(temp);home,args=fixture(root,'toy');out=root/'12'
  cmd=args[12]
  bad=cmd.copy();bad[bad.index('--frozen')+1]='0'*64
  fail(home,bad,'approval FROZEN')
  need(not out.exists() and not list((root/'copy'/'.git').glob('judge_i_main*')),'spent before approval')
  tickets=interrupt(home,cmd,out,'point')
  p=next(iter(tickets))
  p.write_bytes(p.read_bytes()+b'!')
  fail(home,cmd+['--resume','termination'],'ticket digest')
  need((out/'STOP').exists(),'no STOP')
  fail(home,cmd+['--resume','power'],'terminal result')
