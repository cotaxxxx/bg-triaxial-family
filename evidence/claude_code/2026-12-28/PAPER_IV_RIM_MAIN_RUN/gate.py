"""Frozen inventory, separate Judge approval, once-only marker.  Same shape as the Proposition I bundle (ce85263)."""

from pathlib import Path
import fcntl, hashlib, json, os, platform, re, resource, shutil, socket, subprocess, sys, time

HOME = Path(__file__).resolve().parent
PREFIX = "evidence/claude_code/2026-12-28/PAPER_IV_RIM_MAIN_RUN"
SCOPE = "2d00fc3de8278a1759c92e05c95653f50ed41042"  # ruling and request; also the parent of the bundle commit
DESIGN = "e6cf88ebc0f8a09aaacae9edaf0c2cd1da361a6e"
DESIGN_PATH = "evidence/astra/2026-12-28/PAPER_IV_RIM_DESIGN/DESIGN_V2.md"
DESIGN_SHA = "bc78feeed48b6dce5f91d3f3724ebf7ace51f5e4ece11e34efa4c146894f5510"
CHAT = "refs/remotes/origin/evidence/triaxial-chat"
VERSIONS = ("3.11.16", "0.9.0")
LIMIT = 36000  # CPU seconds of the whole run, resumptions and safety charges included
DISK, MEM = 3 * 10**9, 4 * 10**9
WORKERS = 12
PROFILE = "production"
TITLE = "APPROVE PAPER_IV_RIM_MAIN ONCE"


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(p):
    h = hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def git(*args, raw=False):
    out = subprocess.check_output(["git", "--no-replace-objects", "-C", str(HOME), *args])
    return out if raw else out.decode().strip()


def lines(bundle, frozen):
    return [
        TITLE,
        "BUNDLE " + bundle,
        "FROZEN " + frozen,
        "DESIGN_SHA256 " + DESIGN_SHA,
        "CPU_SECONDS " + str(LIMIT),
    ]


def approved(text, bundle, frozen):
    rows = text.splitlines()
    for line in lines(bundle, frozen):
        need(rows.count(line) == 1, "approval line " + line.split()[0])


def manifest(root):
    files = sorted(p for p in Path(root).iterdir() if p.name != "FROZEN.sha256")
    need(all(p.is_file() and not p.is_symlink() for p in files), "frozen inventory")
    return "".join(sha(p) + "  " + p.name + "\n" for p in files)


def freeze(pin, root=HOME):
    p = Path(root) / "FROZEN.sha256"
    need(re.fullmatch("[0-9a-f]{64}", pin) and p.is_file() and sha(p) == pin, "manifest pin")
    need(p.read_text() == manifest(root), "frozen files")


def checkout(bundle):
    """HEAD is the bundle, its parent is the ruling, and the files on disk are the committed bytes."""
    need(git("rev-parse", "HEAD") == bundle and git("rev-parse", "HEAD^") == SCOPE, "HEAD or parent")
    need(git("rev-parse", "--show-prefix") == PREFIX + "/", "path")
    names = {p.name for p in HOME.iterdir()}
    need(set(git("ls-tree", "-r", "--name-only", "HEAD", "--", ".").splitlines()) == names, "git inventory")
    for n in names:
        need(git("hash-object", "--no-filters", str(HOME / n)) == git("rev-parse", "HEAD:" + PREFIX + "/" + n), "bytes " + n)


def machine():
    model = ""
    try:
        text = Path("/proc/cpuinfo").read_text()
        model = next((r.split(":", 1)[1].strip() for r in text.splitlines() if r.startswith("model name")), "")
    except OSError:
        pass
    return dict(host=socket.gethostname(), platform=platform.platform(), cpu=model, python=sys.version)


def preflight(out):
    import flint

    v = platform.python_version(), flint.__version__
    need(v == VERSIONS and platform.python_implementation() == "CPython" and flint.ctx.threads == 1, "versions " + str(v))
    need(platform.system() == "Linux" and platform.machine() == "x86_64", "Linux x86_64")
    mem = int(re.search(r"MemAvailable:\s+(\d+)", Path("/proc/meminfo").read_text())[1]) * 1024
    free = shutil.disk_usage(out.parent).free
    need(mem >= MEM and free >= DISK, "memory or disk")
    need(resource.getrlimit(resource.RLIMIT_CPU) == (-1, -1), "CPU limit already set")
    need(time.clock_gettime_ns((~os.getpid() << 3) | 2) >= 0, "process clocks")
    return dict(machine(), versions=v, available=mem, free=free)


def store(p, x):
    with Path(p).open("x", encoding="utf-8") as f:
        json.dump(x, f, ensure_ascii=False, sort_keys=True, indent=1)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())


def authorize(a):
    need(a.judge_execution and not sys.flags.optimize and 1 <= a.workers <= WORKERS, "Judge switch or options")
    need(all(re.fullmatch("[0-9a-f]{40}", x) for x in (a.bundle, a.approval)), "commit format")
    need(a.approval not in (a.bundle, SCOPE), "separate approval")
    need(re.fullmatch(r"evidence/chat/[0-9-]+/(PAPER_IV_PREP/)?JUDGE_[A-Za-z0-9_-]+\.md", a.ruling), "ruling path")
    freeze(a.frozen)
    checkout(a.bundle)
    need(hashlib.sha256(git("show", DESIGN + ":" + DESIGN_PATH, raw=True)).hexdigest() == DESIGN_SHA, "design")
    git("merge-base", "--is-ancestor", SCOPE, a.approval)
    git("merge-base", "--is-ancestor", a.approval, CHAT)
    text = git("show", a.approval + ":" + a.ruling)
    approved(text, a.bundle, a.frozen)
    out = Path(a.out)
    need(out.is_absolute() and not out.is_symlink() and out.parent.is_dir(), "output path")
    out = out.resolve()
    top = Path(git("rev-parse", "--show-toplevel")).resolve()
    need(out != top and top not in out.parents and out not in top.parents, "output inside the repository")
    need(out.exists() == bool(a.resume), "fresh output, or resume of an existing one")
    env = preflight(out)
    keys = ("bundle", "frozen", "approval", "ruling", "workers")
    identity = dict({k: getattr(a, k) for k in keys}, out=str(out), profile=PROFILE, limit=LIMIT, host=env["host"])
    common = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir"))
    fp = (common / ("judge_paper_iv_rim_main_" + a.bundle + ".once")).open("r" if a.resume else "x+")
    fcntl.flock(fp, fcntl.LOCK_EX | fcntl.LOCK_NB)
    if a.resume:
        need(json.load(fp) == identity and json.loads((out / "identity.json").read_text()) == identity, "resume identity")
        need(not any((out / n).exists() for n in ("STOP", "FINISHED", "EXHAUSTED")), "terminal state")
    else:
        json.dump(identity, fp)
        fp.flush()
        os.fsync(fp.fileno())
        out.mkdir()
        store(out / "identity.json", identity)
        store(out / "environment.json", env)
        store(out / "approval.json", text)
    return out, fp
