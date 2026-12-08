#!/usr/bin/env python3
"""Freeze/copy approved PC output; never executes a numerical kernel."""
import datetime,hashlib,json,os,pathlib,shlex,shutil,subprocess
R=pathlib.Path('/home/daybreak/SHAPE_ST_E1_E3_20261208_c01e681a')
B=R/'EQUATOR_SHAPE_ST_IMPLEMENTATION'
C=R/'registration_checkout'
DEST=C/'evidence/dig/2026-12-08/SHAPE_ST_E1_E3_PC_RESULT'
APPROVAL='c01e681a93661fd713161e408bb6625cb15b6932'
ARCHIVE='2b5a880dc5769f4efafc9c801ba1c1b7adbd8569ba6ecdc74ac7d12a7c7ee016'
CHECKER='fcef6ee285fc0d3d3dd8b06940af7df2cb315145b698fae33266637c097c0c35'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def js(p,v): p.write_text(json.dumps(v,sort_keys=True,indent=2)+'\n')
if not (R/'OPERATOR_RESULT.json').is_file(): raise SystemExit('STOP: operator not finished')
op=json.loads((R/'OPERATOR_RESULT.json').read_text())
events=[json.loads(line) for line in (R/'OPERATOR_EVENTS.jsonl').read_text().splitlines()]
if not events or events[-1].get('stage')!='OPERATOR_FINISHED': raise SystemExit('STOP: operator event log not finalized')
operator_pid=json.loads((R/'RUN_STARTED.json').read_text())['pid']
if pathlib.Path('/proc',str(operator_pid)).exists(): raise SystemExit('STOP: operator process has not exited')
active=[]
for p in pathlib.Path('/proc').iterdir():
 if p.name.isdigit():
  try:
   if (p/'exe').resolve()==(B/'build/kernel').resolve(): active.append(int(p.name))
  except OSError: pass
if active: raise SystemExit('STOP: kernel processes still running')
DEST.mkdir(parents=True,exist_ok=False)
copied=[]
def copy(src,rel):
 dst=DEST/rel
 dst.parent.mkdir(parents=True,exist_ok=True)
 if src.is_symlink(): raise RuntimeError('Symlink found: '+str(src))
 shutil.copy2(src,dst)
 h=sha(src)
 if sha(dst)!=h: raise RuntimeError('Copy differs: '+str(src))
 copied.append({'registered_path':rel,'source_path':str(src),'bytes':src.stat().st_size,'sha256':h})
for name in ('PREPARATION.jsonl','PREPARED.json','INPUT_INVENTORY.json','REFERENCE_SHA256_CHECK.log',
             'MANIFEST_CHECK.log','INPUT_CHECK.log','BUILD.log','RUN_STARTED.json','OPERATOR_EVENTS.jsonl','OPERATOR_RESULT.json'):
 if (R/name).is_file(): copy(R/name,name)
for name in ('E1_E3_RUN.log','CURVATURE_CONSISTENCY.log'):
 if (B/name).is_file(): copy(B/name,name)
for dirname in ('build','results'):
 if (B/dirname).exists():
  for src in sorted((B/dirname).rglob('*')):
   if src.is_file(): copy(src,src.relative_to(B).as_posix())
for src,rel in [
 (R/'operator_once.py','provenance/operator_once.py'),
 (R/'package_result.py','provenance/package_result.py'),
 (R/'EQUATOR_SHAPE_ST_IMPLEMENTATION_20261208.tar.gz','provenance/EQUATOR_SHAPE_ST_IMPLEMENTATION_20261208.tar.gz'),
 (R/'approved/curvature_consistency.py','provenance/curvature_consistency.py'),
 (R/'approved/JUDGE_APPROVAL_SHAPE_ST_E1_E3_RUN_20261208.md','provenance/JUDGE_APPROVAL_SHAPE_ST_E1_E3_RUN_20261208.md'),
 (R/'E2_REFERENCE_PC_READ_ONLY/SHA256SUMS.txt','provenance/REFERENCE_SHA256SUMS.txt'),
 (B/'MANIFEST.sha256','provenance/BUNDLE_MANIFEST.sha256'),
 (B/'SOURCE_LOCK.json','provenance/SOURCE_LOCK.json')]:
 copy(src,rel)
js(DEST/'RAW_COPY_INVENTORY.json',{'frozen_utc':stamp(),'copied_original_files':len(copied),'files':copied})
checks=[]
def check_manifest(cwd,name):
 if not (cwd/name).is_file():
  checks.append({'cwd':str(cwd),'manifest':name,'status':'ABSENT'}); return
 with (DEST/'POSTRUN_HASH_CHECKS.log').open('ab') as log:
  log.write(('CHECK '+str(cwd/name)+'\n').encode())
  p=subprocess.run(['sha256sum','-c',name],cwd=cwd,stdout=log,stderr=subprocess.STDOUT)
 checks.append({'cwd':str(cwd),'manifest':name,'returncode':p.returncode})
check_manifest(B,'MANIFEST.sha256')
check_manifest(B/'build','BUILD.sha256')
runs=sorted((B/'results/shape_st_20261208').glob('*')) if (B/'results/shape_st_20261208').exists() else []
kernelhash=sha(B/'build/kernel') if (B/'build/kernel').is_file() else None
identities=[]; summaries=[]
for run in runs:
 check_manifest(run,'RESULT_SHA256SUMS.txt')
 if (run/'identity.json').is_file():
  ident=json.loads((run/'identity.json').read_text()); identities.append(ident)
  checks.append({'kind':'identity','directory':run.name,
                 'kernel_sha_matches':ident.get('kernel_sha256')==kernelhash==run.name,
                 'approval_matches':ident.get('judge_execution_approval')==APPROVAL,
                 'audit_matches':ident.get('bundle_audit')=='1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81',
                 'reference_matches':ident.get('reference_registration')=='4eee810fa18cd38da054b7affa46c6be0d9c5ba7',
                 'workers_matches':ident.get('workers')==6,
                 'angular_stages_match':ident.get('angular_stages')==[128,512,2048]})
 if (run/'SUMMARY.json').is_file(): summaries.append(json.loads((run/'SUMMARY.json').read_text()))
if op['status']=='COMPLETED_PENDING_CHAT':
 checks.append({'kind':'required_completed_run_files','run_count_matches':len(runs)==1,
                'required_files_match':all((run/name).is_file() for run in runs for name in ('identity.json','SUMMARY.json','EXECUTION.json','RESULT_SHA256SUMS.txt','E1_stages.jsonl','H_stages.jsonl','Haa_stages.jsonl','E2c_stages.jsonl','E3_ASTRA_ENDPOINTS.jsonl')) and len(runs)==1})
checks.extend([
 {'kind':'archive_sha256','matches':sha(R/'EQUATOR_SHAPE_ST_IMPLEMENTATION_20261208.tar.gz')==ARCHIVE},
 {'kind':'checker_sha256','matches':sha(R/'approved/curvature_consistency.py')==CHECKER}])
mismatches=[x for x in checks if ('returncode' in x and x['returncode']!=0) or any(v is False for k,v in x.items() if k=='matches' or k.endswith('_matches') or k in ('angular_stages_match','required_files_match'))]
absent=[x for x in checks if x.get('status')=='ABSENT']
registration_checks_status='MISMATCH' if mismatches else ('INCOMPLETE' if absent else 'VERIFIED')
js(DEST/'POSTRUN_IDENTITY_CHECKS.json',{'registration_checks_status':registration_checks_status,'mismatches':mismatches,'absent':absent,'checks':checks,'active_bundle_kernel_processes':active,'scientific_comparisons_performed':False})
identity={'schema':'shape_st_pc_result_registration_v1','approval_commit':APPROVAL,
          'bundle_commit':'d0fe2b85ee229d3901efc57a694f52ccba3f5e3c',
          'bundle_archive_sha256':ARCHIVE,'bundle_audit_commit':'1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81',
          'reference_commit':'4eee810fa18cd38da054b7affa46c6be0d9c5ba7',
          'checker_commit':APPROVAL,'checker_git_blob':'77138008eea22537cd97f7bf0063e28fe2eb14ab',
          'checker_sha256':CHECKER,'kernel_sha256':kernelhash,'workers_e123':6,'workers_curvature':8,
          'operator_status':op['status'],'registration_checks_status':registration_checks_status,'scientific_judgment':'PENDING_CHAT',
          'started_utc':op['started_utc'],'finished_utc':op['finished_utc'],'frozen_utc':stamp(),
          'result_directories':[str(x.relative_to(B)) for x in runs],
          'reference_access':'176 originals and 4 companion files byte-hashed against pinned manifest; numerical reference values not inspected for decisions; no reference regeneration',
          'e4_run':False,'bench_run':False,'reexecution':False}
js(DEST/'RUN_IDENTITY.json',identity)
summary_lines=[x for x in (DEST/'CURVATURE_CONSISTENCY.log').read_text().splitlines() if x.startswith('SUMMARY:')]
tz=datetime.timezone(datetime.timedelta(hours=9))
def jst(value): return datetime.datetime.fromisoformat(value.replace('Z','+00:00')).astimezone(tz).isoformat()
lines=[
 '# SHAPE s,t E1–E3 研究 PC 結果（2026-12-08）','',
 '**実行状態：'+op['status']+'。数学的な合否は chat の監査待ち。**','',
 '登録時のファイル・識別情報照合：'+registration_checks_status+'。','',
 'Judge 承認 §2 に基づき、一回だけ実行した原本を登録する。E4、bench、参照再生成、再実行、追加の数学検算、--aggregate は実施していない。',
 '',
 '## 固定した対象','',
 '- 実行承認：`'+APPROVAL+'`',
 '- 指定束：`d0fe2b85ee229d3901efc57a694f52ccba3f5e3c`',
 '- 束 SHA-256：`'+ARCHIVE+'`',
 '- chat 差分監査：`1de6b2f0cdc346cf7dc4394ce200fc783a2e2b81`',
 '- E2 参照原本：`4eee810fa18cd38da054b7affa46c6be0d9c5ba7` の `evidence/dig/2026-11-25/E2_REFERENCE_PC/`。',
 '- 曲率 checker は承認 commit の `evidence/chat/2026-12-08/chat_checks/curvature_consistency.py` を無変更で使用。',
 '- checker SHA-256：`'+CHECKER+'`',
 '- 実行 kernel SHA-256：`'+str(kernelhash)+'`','',
 '## 実行記録','',
 '- 開始（日本時間）：'+jst(op['started_utc']),
 '- 終了（日本時間）：'+jst(op['finished_utc']),
 '- 操作の開始から終了までの壁時計秒：'+str(op['wall_seconds']),
 '- E1–E3 は 6 並列、6000 秒で TERM、その30秒後に KILL。角度段階は128／512／2048。',
 '- E1–E3 が正常終了した場合だけ、指定 checker を8並列で実行した。',
 '- build の記録中の固定文字列 `workers=8` は束に含まれる既存表示。E1–E3 の実行は argv と identity のとおり6並列である。',
 '- E2 は登録済み176原本（88組×2精度）と関連4ファイルのハッシュを照合し、読み取り専用で保管した。値を見て入力・判定・予算を変更していない。原本との数値比較は chat が行う。',
 '',
 '| 段階 | 終了コード | 壁時計秒 | 子CPU秒 |',
 '|---|---:|---:|---:|']
for s in op['steps']:
 lines.append('| '+s['stage']+' | '+str(s.get('returncode'))+' | '+str(s.get('wall_seconds'))+' | '+str(s.get('child_cpu_seconds'))+' |')
if op.get('reason'): lines+=['','停止理由：'+op['reason']]
lines+=['','### E1–E3 ランナーの記録','']
for summary in summaries: lines+=['```json',json.dumps(summary,ensure_ascii=False,sort_keys=True,indent=2),'```','']
if not summaries: lines+=['集約 SUMMARY は生成されていない。得られた原本だけを保存した。','']
lines+=['### 曲率の突き合わせ','']
lines+=summary_lines or ['CURVATURE_CONSISTENCY.log の終了状態を参照。']
lines+=['','この checker の出力は DIAGNOSTIC_ONLY / NOT_EVIDENCE であり、ここでは数学的な採否を行わない。',
 '',
 '## 原本と照合','',
 '- `build/` と `results/` は全ファイルをコピーし、元ファイルとの SHA-256 一致を確認した。空の stderr、途中状態、内側の結果マニフェストも保存した。',
 '- `E1_E3_RUN.log`、`CURVATURE_CONSISTENCY.log`、`BUILD.log` と準備・操作記録を含む。',
 '- `OPERATOR_RESULT.json` に各コマンド・cwd・PID・開始終了時刻・終了コード・CPU秒と壁時計秒を記録している。',
 '- `provenance/` に元の束、承認文書、無変更の checker、運用ラッパー、束と参照のマニフェストを含む。',
 '- `RAW_COPY_INVENTORY.json` は各原本の取得元・バイト数・SHA-256、`POSTRUN_IDENTITY_CHECKS.json` は識別情報の照合記録。',
 '- 登録ルートの `RESULT_SHA256SUMS.txt` はそれ自身を除く登録ファイルをすべて列挙する。内側のマニフェストは変更していない。',
 '',
 '登録ルートでのバイト照合：','',
 '```bash','sha256sum -c RESULT_SHA256SUMS.txt','```','',
 'この照合はファイルの同一性だけを確認する。計算や曲率検算の再起動は不要である。','']
(DEST/'README.md').write_text('\n'.join(lines))
files=sorted(p for p in DEST.rglob('*') if p.is_file())
(DEST/'RESULT_SHA256SUMS.txt').write_text(''.join(sha(p)+'  '+p.relative_to(DEST).as_posix()+'\n' for p in files))
with (R/'REGISTERED_COPY_SHA256_CHECK.log').open('xb') as log:
 p=subprocess.run(['sha256sum','-c','RESULT_SHA256SUMS.txt'],cwd=DEST,stdout=log,stderr=subprocess.STDOUT)
if p.returncode: raise SystemExit('STOP: registration copy hash verification failed')
print(json.dumps({'destination':str(DEST),'registered_files':len(files)+1,'registered_bytes':sum(p.stat().st_size for p in DEST.rglob('*') if p.is_file()),
                  'copied_original_files':len(copied),'manifest_sha256':sha(DEST/'RESULT_SHA256SUMS.txt'),'operator_status':op['status'],'kernel_sha256':kernelhash,
                  'checker_summary':summary_lines,'registration_checks_status':registration_checks_status,'identity_checks':checks},sort_keys=True))
raise SystemExit(0 if registration_checks_status=='VERIFIED' else 2)
