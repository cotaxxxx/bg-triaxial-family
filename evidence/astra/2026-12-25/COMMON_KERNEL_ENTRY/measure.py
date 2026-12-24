#!/usr/bin/env python3
"""One-shot entry driver, only the eight registered boxes; verify never recomputes."""
from pathlib import Path
import argparse, datetime, hashlib, json, os, re, resource, subprocess, time
from fractions import Fraction as Q
from geometry import HERE, load_boxes

DEGREES=(10,14,16)
LIMIT_CPU=24.0
LIMIT_WALL=60.0
GATE=4.0
BASE='972b5266adc542ab1b510c3b06d601e371cb41e7'
FIELDS=('H','e2','Hu')
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def cpu():
    r=resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time()+r.ru_utime+r.ru_stime
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def dump(path,a):
    p=Path(path);p.write_text(json.dumps(a,indent=2,ensure_ascii=False,sort_keys=True)+'\n')
def check_frozen():
    rows=(HERE/'FROZEN.sha256').read_text().splitlines()
    assert rows
    for row in rows:
        h,rel=row.split('  ',1);p=HERE/rel
        if sha(p)!=h:raise RuntimeError('FROZEN mismatch: '+rel)
    return sha(HERE/'FROZEN.sha256')
def interval(a):
    l,h=map(Q,a)
    if l>h:raise ValueError('reversed interval')
    return l,h
def intersect(a,b):
    l,h=interval(a);u,v=interval(b)
    x,y=max(l,u),min(h,v)
    if x>y:raise ValueError('empty stage intersection')
    return [str(x),str(y)]
def decision(a,root):
    l,h=interval(a['H'])
    if l>0 or h<0:return 'INCONSISTENT' if root else 'NO_ROOT'
    if not root:return 'UNRESOLVED'
    if interval(a['e2'])[1]<0:return 'E2_NEGATIVE'
    if interval(a['Hu'])[1]<0:return 'HU_NEGATIVE'
    return 'UNRESOLVED'
def gate_row(a):
    return (a['job']['depth']==6 and bool(a['job']['witness']) and
            a['decision'] in ('E2_NEGATIVE','HU_NEGATIVE') and a['cpu_s']<=GATE)
def calculate_summary(rows,stopped):
    deep=[a for a in rows if a['job']['depth']==6 and a['job']['witness']]
    pass_n=sum(gate_row(a) for a in deep)
    status='INCONSISTENT' if stopped=='INCONSISTENT' else (
        'PARTIAL' if stopped or len(rows)!=8 else ('PASS' if pass_n>=2 else 'FAIL'))
    return {'status':status,'successful_depth6':pass_n,'required':2,'total_sites':3,'stopped':stopped,
            'records':[{'id':a['job']['id'],'decision':a['decision'],'cpu_s':a['cpu_s'],
                        'wall_s':a['wall_s'],'intervals':a['intervals'],
                        'depth6_gate':gate_row(a),'reference_0p5s':a['cpu_s']<=0.5,
                        'completed_degrees':[s['q'] for s in a['stages'] if s['adopted']]} for a in rows],
            'not_run':[b['id'] for b in load_boxes() if b['id'] not in {a['job']['id'] for a in rows}]}

def measure(freeze):
    if not re.fullmatch(r'[0-9a-f]{40}',freeze):raise ValueError('exact remote frozen commit SHA required')
    mh=check_frozen();boxes=load_boxes()
    if json.loads((HERE/'build/preflight.json').read_text())['status']!='PASS':raise RuntimeError('preflight')
    out=HERE/'results'
    # This must fail if any prior attempt exists; never reuse or overwrite.
    out.mkdir(exist_ok=False)
    dump(out/'START.json',{'started_utc':utc(),'freeze_commit':freeze,'base':BASE,'frozen_sha256':mh,
                           'binary_sha256':sha(HERE/'build/entry'),'degrees':DEGREES,
                           'cpu_limit':LIMIT_CPU,'wall_limit':LIMIT_WALL,'gate_cpu':GATE,
                           'evidence':'DIAGNOSTIC_ONLY','attempt':1})
    rows=[];stopped=None;campaign_start=time.monotonic()
    for b in boxes:
        tc=cpu();tw=time.monotonic();started=utc();stages=[];combined={};d='UNRESOLVED'
        for q in DEGREES:
            remc=LIMIT_CPU-(cpu()-tc);remw=LIMIT_WALL-(time.monotonic()-tw)
            if min(remc,remw)<=0:d='BUDGET';break
            priorc=cpu();priorw=time.monotonic()
            args=[str(HERE/'build/entry'),str(b['root'][0]),str(q),*b['box']]
            pstdout='';pstderr='';rc=None;timed=False
            try:
                p=subprocess.run(args,capture_output=True,text=True,
                    env=dict(os.environ,ENTRY_CPU_LIMIT=str(remc),ENTRY_WALL_LIMIT=str(remw)),timeout=remw)
                pstdout,pstderr,rc=p.stdout,p.stderr,p.returncode
            except subprocess.TimeoutExpired as err:
                timed=True;pstdout=err.stdout or '';pstderr=err.stderr or ''
                if isinstance(pstdout,bytes):pstdout=pstdout.decode('utf8','replace')
                if isinstance(pstderr,bytes):pstderr=pstderr.decode('utf8','replace')
            rawpath=out/f"{b['id']}_q{q}.stdout.jsonl"
            rawpath.write_text(pstdout)
            errpath=out/f"{b['id']}_q{q}.stderr.txt";errpath.write_text(pstderr)
            raw=None
            try:
                lines=[json.loads(line) for line in pstdout.splitlines() if line.strip()]
                raw=lines[-1] if lines else None
            except (ValueError,TypeError):pass
            detail={'q':q,'rc':rc,'timed_out':timed,'raw_file':rawpath.name,'raw_sha256':sha(rawpath),
                    'stderr_file':errpath.name,'stderr_sha256':sha(errpath),'adopted':False,
                    'stage_cpu_s':cpu()-priorc,'stage_wall_s':time.monotonic()-priorw}
            stages.append(detail)
            if timed or rc==4 or (raw and raw.get('status')=='BUDGET') or cpu()-tc>LIMIT_CPU or time.monotonic()-tw>LIMIT_WALL:
                d='BUDGET';break
            if rc==3 or (raw and raw.get('status')=='INCONSISTENT'):
                d='INCONSISTENT';break
            if rc!=0 or not raw or raw.get('status')!='COMPLETE':
                d='PARTIAL';break
            try:
                next_combined={k:intersect(combined[k],raw['fields'][k]) if k in combined else raw['fields'][k] for k in FIELDS}
                next_decision=decision(next_combined,bool(b['witness']))
            except (ValueError,KeyError,TypeError):
                d='INCONSISTENT';break
            combined=next_combined
            detail['adopted']=True;detail['adopted_intervals']=combined
            d=next_decision
            if d!='UNRESOLVED':break
        a={'job':b,'started_utc':started,'ended_utc':utc(),'stages':stages,'intervals':combined,
           'decision':d,'C2':'NOT_IMPLEMENTED_OPTIONAL',
           'cpu_s':cpu()-tc,'wall_s':time.monotonic()-tw}
        a['peak_child_rss_KiB_campaign_to_date']=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
        a['depth6_gate']=gate_row(a)
        dump(out/(b['id']+'.json'),a);rows.append(a)
        print(b['id'],d,'CPU',round(a['cpu_s'],5),'e2', [float(Q(x)) for x in combined.get('e2',[])],flush=True)
        if d in ('INCONSISTENT','PARTIAL'):stopped=d;break
    summary=calculate_summary(rows,stopped)
    summary['ended_utc']=utc();summary['campaign_wall_s']=time.monotonic()-campaign_start
    dump(out/'summary.json',summary)
    check_frozen()
    dump(out/'END.json',{'ended_utc':utc(),'frozen_sha256':mh,'binary_sha256':sha(HERE/'build/entry'),
                         'summary_sha256':sha(out/'summary.json')})
    (out/'RESULT_SHA256SUMS').write_text(''.join(sha(p)+'  '+p.name+'\n' for p in sorted(out.iterdir()) if p.is_file() and p.name!='RESULT_SHA256SUMS'))
    print('FINAL',summary['status'],summary['successful_depth6'],'/ 3',flush=True)

def verify():
    mh=check_frozen();out=HERE/'results'
    for row in (out/'RESULT_SHA256SUMS').read_text().splitlines():
        h,p=row.split('  ',1);assert sha(out/p)==h
    start=json.loads((out/'START.json').read_text());end=json.loads((out/'END.json').read_text())
    assert mh==start['frozen_sha256']==end['frozen_sha256']
    assert sha(HERE/'build/entry')==start['binary_sha256']==end['binary_sha256']
    summary=json.loads((out/'summary.json').read_text());rows=[]
    for b in load_boxes():
        p=out/(b['id']+'.json')
        if not p.exists():break
        a=json.loads(p.read_text());assert a['job']==b
        combo={}
        for s in a['stages']:
            if not s['adopted']:break
            raw=json.loads((out/s['raw_file']).read_text().splitlines()[-1])
            for k in FIELDS:combo[k]=intersect(combo[k],raw['fields'][k]) if k in combo else raw['fields'][k]
            assert combo==s['adopted_intervals']
        assert combo==a['intervals']
        if a['decision'] in ('E2_NEGATIVE','HU_NEGATIVE','NO_ROOT'):
            assert decision(combo,bool(b['witness']))==a['decision']
        assert gate_row(a)==a['depth6_gate'];rows.append(a)
    new=calculate_summary(rows,summary['stopped'])
    for k,v in new.items():assert summary[k]==v
    print('SAVED LEDGER VERIFY PASS',summary['status'],summary['successful_depth6'],'/ 3')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['measure','verify']);p.add_argument('--freeze')
    args=p.parse_args()
    if args.mode=='measure':
        if not args.freeze:p.error('--freeze required')
        measure(args.freeze)
    else:verify()
