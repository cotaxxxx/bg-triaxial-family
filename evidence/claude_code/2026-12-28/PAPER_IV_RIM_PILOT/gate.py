"""Frozen inventory and separately authorized once-only Linux execution."""
import sys,os,re,subprocess,hashlib,platform,resource,socket,json,fcntl,shutil
from pathlib import Path
HOME=Path(__file__).resolve().parent
PREFIX="evidence/claude_code/2026-12-28/PAPER_IV_RIM_PILOT"
SCOPE="6e98fff56751a59f76c6dbb749f9f8a90ec0855d"
DESIGN="e6cf88ebc0f8a09aaacae9edaf0c2cd1da361a6e"
DESIGN_PATH="evidence/astra/2026-12-28/PAPER_IV_RIM_DESIGN/DESIGN_V2.md"
DESIGN_SHA="bc78feeed48b6dce5f91d3f3724ebf7ace51f5e4ece11e34efa4c146894f5510"
CHAT="refs/remotes/origin/evidence/triaxial-chat"
LIMIT=36000
def need(x,m):
    if not x: raise ValueError(m)
def sha(p):
    h=hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda:f.read(1<<20),b""): h.update(b)
    return h.hexdigest()
def git(*args,raw=False):
    s=subprocess.check_output(["git","--no-replace-objects","-C",str(HOME),*args])
    return s if raw else s.decode().strip()
def manifest(root):
    files=sorted(p for p in Path(root).iterdir() if p.name!="FROZEN.sha256")
    need(all(p.is_file() and not p.is_symlink() for p in files),"non-regular frozen member")
    return "".join(sha(p)+"  "+p.name+"\n" for p in files)
def freeze(pin,root=HOME):
    p=Path(root)/"FROZEN.sha256"
    need(p.is_file() and not p.is_symlink() and re.fullmatch("[0-9a-f]{64}",pin) and sha(p)==pin,"FROZEN pin")
    need(p.read_text()==manifest(root),"frozen inventory or content")
def approval_lines(text,a):
    for line in ("APPROVE PAPER_IV_RIM_PILOT ONCE","BUNDLE "+a.bundle,"FROZEN "+a.frozen,
                 "CPU_SECONDS 36000","FORECAST_CPU_HOURS 200"):
        need(text.splitlines().count(line)==1,"approval line: "+line)
def preflight(out):
    import flint
    versions=(platform.python_version(),flint.__version__,flint.ctx.threads)
    need(platform.python_implementation()=="CPython" and versions==("3.11.16","0.9.0",1),"versions "+repr(versions))
    need(sys.platform=="linux" and platform.machine()=="x86_64","Linux x86_64")
    need(resource.getrlimit(resource.RLIMIT_CPU)==(-1,-1),"CPU limit must initially be unlimited")
    need(shutil.disk_usage(out.parent).free>=5_000_000_000,"disk <5 GB")
    return dict(python=sys.version,flint=flint.__version__,threads=flint.ctx.threads,host=socket.gethostname(),platform=platform.platform())
def write(p,obj):
    Path(p).parent.mkdir(parents=True,exist_ok=True)
    p=Path(p); part=p.with_name(p.name+".part")
    need(not p.exists() and not p.is_symlink(),"ticket already exists")
    with part.open("x",encoding="utf-8") as f:
        f.write(json.dumps(obj,sort_keys=True,ensure_ascii=False,allow_nan=False)+"\n")
        f.flush(); os.fsync(f.fileno())
    os.link(part,p); part.unlink()
def result_hashes(out):
    files=sorted(p for p in out.rglob("*") if p.is_file() and p.name!="RESULT.sha256")
    with (out/"RESULT.sha256").open("x",encoding="utf-8") as f:
        for p in files: f.write(sha(p)+"  "+p.relative_to(out).as_posix()+"\n")
        f.flush();os.fsync(f.fileno())
def authorize(a):
    need(a.judge_execution and not sys.flags.optimize and sys.flags.dont_write_bytecode,"explicit Judge switch, -B, no -O")
    need(all(re.fullmatch("[0-9a-f]{40}",x) for x in (a.bundle,a.approval)),"commit format")
    need(a.approval not in (a.bundle,SCOPE),"separate approval required")
    need(re.fullmatch(r"evidence/chat/[0-9-]+/(?:PAPER_IV_PREP/)?JUDGE_[A-Za-z0-9_-]+\.md",a.ruling),"approval path")
    freeze(a.frozen)
    need(git("rev-parse","HEAD")==a.bundle and git("rev-parse","HEAD^")==SCOPE and git("rev-parse","--show-prefix")==PREFIX+"/","HEAD, parent, path")
    names=set(git("ls-tree","-r","--name-only","HEAD","--",".").splitlines())
    need(names=={p.name for p in HOME.iterdir()},"git inventory")
    for p in HOME.iterdir():
        need(git("hash-object","--no-filters",str(p))==git("rev-parse","HEAD:"+PREFIX+"/"+p.name),"checkout bytes "+p.name)
    need(hashlib.sha256(git("show",DESIGN+":"+DESIGN_PATH,raw=True)).hexdigest()==DESIGN_SHA,"design pin")
    git("merge-base","--is-ancestor",SCOPE,a.approval)
    git("merge-base","--is-ancestor",a.approval,CHAT)
    text=git("show",a.approval+":"+a.ruling)
    approval_lines(text,a)
    out=Path(a.out)
    need(out.is_absolute() and not out.exists() and not out.is_symlink() and out.parent.is_dir(),"new absolute output")
    out=out.resolve()
    repo=Path(git("rev-parse","--show-toplevel")).resolve()
    need(out!=repo and repo not in out.parents and out not in repo.parents,"output outside repo")
    env=preflight(out)
    common=Path(git("rev-parse","--path-format=absolute","--git-common-dir"))
    identity=dict(bundle=a.bundle,frozen=a.frozen,approval=a.approval,ruling=a.ruling,out=str(out),profile="rim-pilot",cpu_seconds=LIMIT,forecast_cpu_hours=200,host=env["host"])
    marker=common/("judge_paper_iv_rim_pilot_"+a.bundle+".once")
    fp=marker.open("x+")
    fcntl.flock(fp,fcntl.LOCK_EX|fcntl.LOCK_NB)
    json.dump(identity,fp);fp.flush();os.fsync(fp.fileno())
    out.mkdir()
    write(out/"START.json",identity)
    write(out/"environment.json",env)
    write(out/"approval.json",text)
    return out,fp
