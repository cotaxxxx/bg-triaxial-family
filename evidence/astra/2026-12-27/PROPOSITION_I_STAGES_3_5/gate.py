"""Frozen inventory and Judge-controlled, non-restartable process CPU caps."""
from pathlib import Path
import hashlib,subprocess,re,resource,time,os,sys,json,platform,socket,signal
HOME=Path(__file__).resolve().parent
PREFIX="evidence/astra/2026-12-27/PROPOSITION_I_STAGES_3_5"
SCOPE="0140e0111f09a64fdce091c891d34f12beb89fb4"
CHAT="refs/remotes/origin/evidence/triaxial-chat"
def need(ok,msg):
    if not ok:raise ValueError(msg)
def sha(p):
    h=hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
    return h.hexdigest()
def write(p,x):
    p=Path(p)
    with p.open("x",encoding="utf-8") as f:
        json.dump(x,f,ensure_ascii=False,sort_keys=True,indent=2);f.write("\n");f.flush();os.fsync(f.fileno())
def git(*args):return subprocess.check_output(["git","--no-replace-objects","-C",str(HOME),*args],text=True).strip()
def freeze(pin,commit_check=False,bundle=None):
    need(re.fullmatch("[0-9a-f]{64}",pin) and sha(HOME/"FROZEN.sha256")==pin,"manifest pin")
    files=sorted(p for p in HOME.iterdir() if p.name!="FROZEN.sha256")
    need(all(p.is_file() and not p.is_symlink() for p in files),"frozen inventory")
    need((HOME/"FROZEN.sha256").read_text()=="".join(sha(p)+"  "+p.name+"\n" for p in files),"frozen files")
    if commit_check:
        need(git("rev-parse","HEAD")==bundle and git("rev-parse","--show-prefix")==PREFIX+"/","HEAD/path")
        ls=set(git("ls-tree","-r","--name-only","HEAD","--",".").splitlines())
        need(ls=={p.name for p in files}|{"FROZEN.sha256"},"git inventory")
        for p in files+[HOME/"FROZEN.sha256"]:
            need(git("hash-object","--no-filters",str(p))==git("rev-parse","HEAD:"+PREFIX+"/"+p.name),"checkout bytes")
CAPS={3:10800,4:36000,5:36000}
ADOPTED_STAGE3=("d7d0fd67c8c517e18533ff83202c2e3a005027a0",
                "671ebd1b2c1dfba6e02fe1cdc73b51a74f6ad9131a66fcfdfcd87877a2f1d6c2")
def authorize(a,stage):
    need(a.judge_execution and not sys.flags.optimize,"Judge switch / Python -O")
    need(all(re.fullmatch("[0-9a-f]{40}",x) for x in (a.bundle,a.approval)),"commit")
    need(a.approval not in (SCOPE,a.bundle),"separate approval")
    need(re.fullmatch(r"evidence/chat/[0-9-]+/JUDGE_[A-Za-z0-9_-]+\.md",a.ruling),"ruling path")
    git("merge-base","--is-ancestor",SCOPE,a.approval)
    git("merge-base","--is-ancestor",a.approval,CHAT)
    text=git("show",a.approval+":"+a.ruling).splitlines()
    lines=[f"APPROVE PROPOSITION_I_STAGE_{stage} ONCE","BUNDLE "+a.bundle,
           "FROZEN "+a.frozen,"CPU_SECONDS "+str(CAPS[stage])]
    if stage==3:lines+=["STAGE2 PASS"]
    else:
        need(a.eps in (128,32,16) and a.previous,"epsilon/prerequisite")
        prev=Path(a.previous).resolve()
        verify_output(prev);obj=json.loads((prev/"SUMMARY.json").read_text())
        start=json.loads((prev/"START.json").read_text())
        previous=(start["bundle"],start["frozen"])
        need(start["stage"]==stage-1 and
             (previous==(a.bundle,a.frozen) or (stage==4 and previous==ADOPTED_STAGE3)),
             "prerequisite identity")
        need(obj["status"]=="PASS" and obj["eps"]==a.eps,"previous PASS/epsilon")
        need(start["approval"]!=a.approval,"approval separation")
        git("merge-base","--is-ancestor",start["approval"],a.approval)
        lines+=["EPS_DENOM "+str(a.eps),"PREVIOUS_RESULT "+sha(prev/"RESULT.sha256")]
    for line in lines:need(line in text,"approval line "+line)
    freeze(a.frozen,True,a.bundle)
    out=Path(a.out).resolve();need(HOME not in out.parents and out!=HOME,"output outside bundle")
    if stage>3:need(prev not in out.parents and prev!=out,"output outside previous")
    out.mkdir(parents=False,exist_ok=False)
    common=Path(git("rev-parse","--git-common-dir"))
    if not common.is_absolute():common=(HOME/common).resolve()
    marker=common/("judge_proposition_i_stage"+str(stage)+"_"+a.approval+".once")
    with marker.open("x") as f:
        f.write(str(out)+"\n");f.flush();os.fsync(f.fileno())
    return out
def clock():
    x=resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time()+x.ru_utime+x.ru_stime
class Budget:
    def __init__(self,seconds):
        self.seconds=seconds;self.start=clock()
        # RLIMIT_CPU applies to this process, inherited by build child before tightening.
        cap=int(time.process_time())+seconds
        resource.setrlimit(resource.RLIMIT_CPU,(cap-2,cap))
        signal.signal(signal.SIGXCPU,lambda *_: (_ for _ in ()).throw(TimeoutError("CPU limit")))
    def tighten(self):
        rem=self.seconds-self.used()
        need(rem>2,"CPU exhausted at build")
        cap=int(time.process_time()+rem)
        old=resource.getrlimit(resource.RLIMIT_CPU)
        resource.setrlimit(resource.RLIMIT_CPU,(min(cap-2,old[0]),min(cap,old[1])))
    def used(self):return clock()-self.start
    def tick(self):
        if self.used()>self.seconds-5:raise TimeoutError("CPU reserve")
def env():
    model=""
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):model=line.split(":",1)[1].strip();break
    except OSError:pass
    return dict(host=socket.gethostname(),platform=platform.platform(),cpu=model,python=sys.version,
                machine_id_sha=sha("/etc/machine-id") if Path("/etc/machine-id").exists() else None)
def output_hashes(out):
    files=sorted(p for p in out.rglob("*") if p.is_file() and p.name!="RESULT.sha256")
    (out/"RESULT.sha256").write_text("".join(sha(p)+"  "+str(p.relative_to(out))+"\n" for p in files))
def verify_output(out):
    out=Path(out)
    lines=(out/"RESULT.sha256").read_text().splitlines()
    seen=set()
    for line in lines:
        digest,name=line.split("  ",1);p=(out/name).resolve()
        need(out.resolve() in p.parents and p.is_file() and not p.is_symlink() and name not in seen and sha(p)==digest,"result hash")
        seen.add(name)
    need(seen=={str(p.relative_to(out)) for p in out.rglob("*") if p.is_file() and p.name!="RESULT.sha256"},"result inventory")
