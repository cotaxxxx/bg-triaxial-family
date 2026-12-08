#!/usr/bin/env python3
"""Operator orchestration only; runs the pinned approved commands once."""
import datetime, hashlib, json, os, pathlib, resource, signal, subprocess, sys, time
ROOT=pathlib.Path('/home/daybreak/SHAPE_ST_E1_E3_20261208_c01e681a')
BUNDLE=ROOT/'EQUATOR_SHAPE_ST_IMPLEMENTATION'
CHECKER=ROOT/'approved/curvature_consistency.py'
APPROVAL='c01e681a93661fd713161e408bb6625cb15b6932'
AUDIT='1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81'
REFERENCE='4eee810fa18cd38da054b7affa46c6be0d9c5ba7'
def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write_json(path,value):
 with path.open('x') as f: json.dump(value,f,sort_keys=True,indent=2); f.write('\n')
def emit(**row):
 row={'utc':stamp(),**row}
 with (ROOT/'OPERATOR_EVENTS.jsonl').open('a') as f: f.write(json.dumps(row,sort_keys=True)+'\n')
 print(json.dumps(row,sort_keys=True),flush=True)
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
if not (ROOT/'PREPARED.json').is_file(): raise SystemExit('STOP: preparation incomplete')
if (BUNDLE/'build').exists() or (BUNDLE/'results').exists(): raise SystemExit('STOP: nonempty build/results')
write_json(ROOT/'RUN_STARTED.json',{'started_utc':stamp(),'pid':os.getpid(),'approval':APPROVAL,'single_execution_latch':True})
started=time.monotonic()
records=[]
current=None
interrupted=None
env=os.environ.copy()
env.update(SHAPE_BUNDLE_AUDIT=AUDIT,SHAPE_E123_APPROVAL=APPROVAL,SHAPE_REFERENCE_REGISTRATION=REFERENCE)
class Stop(Exception): pass
def children_in_group(pgid):
 found=[]
 for p in pathlib.Path('/proc').iterdir():
  if p.name.isdigit():
   try:
    fields=(p/'stat').read_text().rsplit(')',1)[1].split()
    if int(fields[2])==pgid and fields[0]!='Z': found.append(int(p.name))
   except (OSError,ValueError,IndexError): pass
 return found
def stop_group(pgid):
 try: os.killpg(pgid,signal.SIGTERM)
 except ProcessLookupError: return []
 for _ in range(50):
  left=children_in_group(pgid)
  if not left: return []
  time.sleep(0.1)
 try: os.killpg(pgid,signal.SIGKILL)
 except ProcessLookupError: pass
 return children_in_group(pgid)
def handle(signum,_frame):
 global interrupted
 interrupted=signum
 raise Stop('operator received signal '+str(signum))
for signum in (signal.SIGTERM,signal.SIGINT): signal.signal(signum,handle)
def step(name,argv,logpath):
 global current
 begin=stamp(); mono=time.monotonic(); cpu=resource.getrusage(resource.RUSAGE_CHILDREN)
 emit(stage=name,event='START',argv=argv,log=str(logpath.relative_to(ROOT)))
 row={'stage':name,'argv':argv,'cwd':str(BUNDLE),'started_utc':begin,'log':str(logpath.relative_to(ROOT))}
 records.append(row)
 try:
  with logpath.open('xb') as log:
   current=subprocess.Popen(argv,cwd=BUNDLE,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
   row['pid']=current.pid
   emit(stage=name,event='PID',pid=current.pid)
   rc=current.wait()
   row['returncode']=rc
   left=children_in_group(current.pid)
   if rc==0:
    for _ in range(20):
     if not left: break
     time.sleep(0.1)
     left=children_in_group(current.pid)
   if left:
    row['surviving_processes_detected']=left
    row['surviving_processes_after_stop']=stop_group(current.pid)
    raise Stop('surviving child process after '+name)
 finally:
  if current is not None and current.poll() is None:
   row['interrupted_cleanup_remaining']=stop_group(current.pid)
   row['returncode']=current.wait()
  current=None
  after=resource.getrusage(resource.RUSAGE_CHILDREN)
  row.update(finished_utc=stamp(),wall_seconds=time.monotonic()-mono,
             child_cpu_seconds=after.ru_utime+after.ru_stime-cpu.ru_utime-cpu.ru_stime)
  emit(stage=name,event='FINISH',**{k:row[k] for k in ('returncode','finished_utc','wall_seconds','child_cpu_seconds') if k in row})
 if row.get('returncode')!=0: raise Stop(name+' exited '+str(row.get('returncode')))
status='PARTIAL'; reason=None
try:
 prepared=json.loads((ROOT/'PREPARED.json').read_text())
 if prepared['curvature_sha256']!=sha(CHECKER): raise Stop('curvature checker identity differs')
 emit(stage='IDENTITY',bundle_archive_sha256=sha(ROOT/'EQUATOR_SHAPE_ST_IMPLEMENTATION_20261208.tar.gz'),
      curvature_checker_sha256=sha(CHECKER),approval=APPROVAL,audit=AUDIT,reference=REFERENCE)
 step('MANIFEST',['sha256sum','-c','MANIFEST.sha256'],ROOT/'MANIFEST_CHECK.log')
 step('CHECK_INPUTS',['python3','-B','src/run_e4.py','--check-inputs'],ROOT/'INPUT_CHECK.log')
 step('BUILD',['bash','build.sh'],ROOT/'BUILD.log')
 step('E1_E3',['timeout','--verbose','--signal=TERM','--kill-after=30s','6000s',
      'python3','-B','src/run_intervals.py','--workers','6',
      '--bundle-audit',AUDIT,'--judge-execution-approval',APPROVAL,
      '--reference-registration',REFERENCE],BUNDLE/'E1_E3_RUN.log')
 step('CURVATURE_CONSISTENCY',['python3','-I',str(CHECKER),'build/kernel','8'],BUNDLE/'CURVATURE_CONSISTENCY.log')
 status='COMPLETED_PENDING_CHAT'
except BaseException as e:
 reason=type(e).__name__+': '+str(e)
 emit(stage='STOP',status='PARTIAL',reason=reason)
finally:
 if current is not None:
  stop_group(current.pid)
  current=None
 if not (BUNDLE/'E1_E3_RUN.log').exists():
  (BUNDLE/'E1_E3_RUN.log').write_text('NOT_RUN: stopped before E1--E3; see OPERATOR_RESULT.json.\n')
 if not (BUNDLE/'CURVATURE_CONSISTENCY.log').exists():
  (BUNDLE/'CURVATURE_CONSISTENCY.log').write_text('NOT_RUN: prior stage did not complete; see OPERATOR_RESULT.json.\n')
 result={'schema':'shape_st_approved_pc_execution_v1','status':status,'reason':reason,
         'started_utc':json.loads((ROOT/'RUN_STARTED.json').read_text())['started_utc'],
         'finished_utc':stamp(),'wall_seconds':time.monotonic()-started,'steps':records,
         'approval':APPROVAL,'bundle_audit':AUDIT,'reference_registration':REFERENCE,
         'curvature_checker_sha256':sha(CHECKER),'interrupted_signal':interrupted,
         'e4_run':False,'bench_run':False,'reference_regenerated':False,'reexecution':False,
         'scientific_judgment':'PENDING_CHAT'}
 write_json(ROOT/'OPERATOR_RESULT.json',result)
 emit(stage='OPERATOR_FINISHED',status=status,reason=reason,wall_seconds=result['wall_seconds'])
sys.exit(0 if status=='COMPLETED_PENDING_CHAT' else 2)
