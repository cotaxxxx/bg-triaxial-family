"""Frozen inventory and Judge-controlled, restart-limited process CPU caps."""

from pathlib import Path
import hashlib, subprocess, re, resource, time, os, sys, json, platform, socket, signal

HOME = Path(__file__).resolve().parent
PREFIX = "evidence/astra/2026-12-27/PROPOSITION_I_MAIN_RUN"
SCOPE = "6a18b3d753520285f4d9397b6b4c9dca7bd3e6be"
CHAT = "refs/remotes/origin/evidence/triaxial-chat"


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(p):
    h = hashlib.sha256()
    with Path(p).open("rb") as f:
        for b in iter(lambda: f.read(1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()


def write(p, x):
    p = Path(p)
    with p.open("x", encoding="utf-8") as f:
        json.dump(x, f, ensure_ascii=False, sort_keys=True, indent=2)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())


def git(*args):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", str(HOME), *args], text=True
    ).strip()


def freeze(pin, commit_check=False, bundle=None):
    need(
        re.fullmatch("[0-9a-f]{64}", pin) and sha(HOME / "FROZEN.sha256") == pin,
        "manifest pin",
    )
    files = sorted(p for p in HOME.iterdir() if p.name != "FROZEN.sha256")
    need(all(p.is_file() and not p.is_symlink() for p in files), "frozen inventory")
    need(
        (HOME / "FROZEN.sha256").read_text()
        == "".join(sha(p) + "  " + p.name + "\n" for p in files),
        "frozen files",
    )
    if commit_check:
        need(
            git("rev-parse", "HEAD") == bundle
            and git("rev-parse", "--show-prefix") == PREFIX + "/",
            "HEAD/path",
        )
        ls = set(git("ls-tree", "-r", "--name-only", "HEAD", "--", ".").splitlines())
        need(ls == {p.name for p in files} | {"FROZEN.sha256"}, "git inventory")
        for p in files + [HOME / "FROZEN.sha256"]:
            need(
                git("hash-object", "--no-filters", str(p))
                == git("rev-parse", "HEAD:" + PREFIX + "/" + p.name),
                "checkout bytes",
            )


def clock():
    x = resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time() + x.ru_utime + x.ru_stime


def env():
    model = ""
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                model = line.split(":", 1)[1].strip()
                break
    except OSError:
        pass
    return dict(
        host=socket.gethostname(),
        platform=platform.platform(),
        cpu=model,
        python=sys.version,
        machine_id_sha=(
            sha("/etc/machine-id") if Path("/etc/machine-id").exists() else None
        ),
    )


def output_hashes(out):
    files = sorted(
        p for p in out.rglob("*") if p.is_file() and p.name != "RESULT.sha256"
    )
    (out / "RESULT.sha256").write_text(
        "".join(sha(p) + "  " + str(p.relative_to(out)) + "\n" for p in files)
    )


def verify_output(out):
    out = Path(out)
    lines = (out / "RESULT.sha256").read_text().splitlines()
    seen = set()
    for line in lines:
        digest, name = line.split("  ", 1)
        p = (out / name).resolve()
        need(
            out.resolve() in p.parents
            and p.is_file()
            and not p.is_symlink()
            and name not in seen
            and sha(p) == digest,
            "result hash",
        )
        seen.add(name)
    need(
        seen
        == {
            str(p.relative_to(out))
            for p in out.rglob("*")
            if p.is_file() and p.name != "RESULT.sha256"
        },
        "result inventory",
    )


import fcntl, shutil

PARENT = "493052be81cde4deb06ea3e65aefe5d735277a09"
ADOPTED = (PARENT, "549e9230aeeee153ab38efc23f349d2ebfd04560ce28480179aab8e2fe3813d7")
PREVIOUS = "0895fd5ff955a09732660432530bc4496cd1b83073011f57c6d45685e4513c5b"
VERSIONS = ("3.11.16", "0.9.0", "2.3.5", "15.2.0", "2.46")
DISK, MEM = 20 * 10**9, 14 * 10**9
PROFILE = "production"
LIMIT = 720000


def preflight(out):
    import numpy, flint

    versions = (
        platform.python_version(),
        flint.__version__,
        numpy.__version__,
        subprocess.check_output(["gcc", "-dumpfullversion"], text=True).strip(),
        subprocess.check_output(["objdump", "--version"], text=True)
        .splitlines()[0]
        .split()[-1],
    )
    need(
        versions == VERSIONS
        and platform.python_implementation() == "CPython"
        and flint.ctx.threads == 1,
        "versions " + str(versions),
    )
    need(
        platform.system() == "Linux"
        and platform.machine() == "x86_64"
        and " avx2 " in Path("/proc/cpuinfo").read_text(),
        "Linux AVX2",
    )
    avail = (
        int(re.search(r"MemAvailable:\s+(\d+)", Path("/proc/meminfo").read_text())[1])
        * 1024
    )
    cg = Path("/sys/fs/cgroup")
    if (cg / "memory.max").exists():
        cap = (cg / "memory.max").read_text().strip()
        if cap != "max":
            avail = min(avail, int(cap) - int((cg / "memory.current").read_text()))
    free = shutil.disk_usage(out.parent).free
    if out.is_dir():
        free += sum(x.stat().st_size for x in out.rglob("*") if x.is_file())
    need(avail >= MEM and free >= DISK, "memory / disk capacity")
    need(resource.getrlimit(resource.RLIMIT_CPU) == (-1, -1), "CPU environment")
    need(time.clock_gettime_ns((~os.getpid() << 3) | 2) >= 0, "Linux process clocks")
    return dict(env(), versions=versions, available=avail, capacity=free)


def authorize(a):
    need(
        a.judge_execution and not sys.flags.optimize and 1 <= a.workers <= 12,
        "Judge switch / options",
    )
    need(all(re.fullmatch("[0-9a-f]{40}", x) for x in (a.bundle, a.approval)), "commit")
    need(
        a.approval not in (a.bundle, SCOPE) and git("rev-parse", "HEAD^") == PARENT,
        "parent or approval",
    )
    need(
        re.fullmatch(r"evidence/chat/[0-9-]+/JUDGE_[A-Za-z0-9_-]+\.md", a.ruling),
        "ruling",
    )
    git("merge-base", "--is-ancestor", SCOPE, a.approval)
    git("merge-base", "--is-ancestor", a.approval, CHAT)
    text = git("show", a.approval + ":" + a.ruling)
    for line in [
        "APPROVE PROPOSITION_I_MAIN_RUN ONCE",
        "BUNDLE " + a.bundle,
        "FROZEN " + a.frozen,
        "CPU_SECONDS 720000",
        "EPS_DENOM 16",
        "PREVIOUS_RESULT " + PREVIOUS,
    ]:
        need(line in text.splitlines(), "approval " + line)
    freeze(a.frozen, True, a.bundle)
    prev = Path(a.previous).resolve()
    need(sha(prev / "RESULT.sha256") == PREVIOUS, "stage5 digest")
    verify_output(prev)
    start = json.loads((prev / "START.json").read_text())
    obj = json.loads((prev / "SUMMARY.json").read_text())
    need(
        start["stage"] == 5
        and (start["bundle"], start["frozen"]) == ADOPTED
        and obj["status"] == "PASS"
        and obj["eps"] == 16,
        "stage5 prerequisite",
    )
    need(
        start["approval"] != a.approval
        and re.fullmatch("[0-9a-f]{40}", start["approval"]),
        "stage5 approval",
    )
    git("merge-base", "--is-ancestor", start["approval"], a.approval)
    out = Path(a.out).resolve()
    need(
        all(p != out and p not in out.parents for p in (prev, HOME))
        and out.exists() == bool(a.resume),
        "external fresh / resume location",
    )
    environment = preflight(out)
    identity = dict(
        bundle=a.bundle,
        frozen=a.frozen,
        approval=a.approval,
        ruling=a.ruling,
        previous=str(prev),
        out=str(out),
        workers=a.workers,
        profile=PROFILE,
        stage5=PREVIOUS,
        host=environment["host"],
    )
    marker = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir")) / (
        "judge_i_main_" + a.bundle + ".once"
    )
    fp = marker.open("r" if a.resume else "x+")
    fcntl.flock(fp, fcntl.LOCK_EX | fcntl.LOCK_NB)
    if a.resume:
        need(
            json.load(fp) == identity
            and json.loads((out / "identity.json").read_text()) == identity,
            "resume identity",
        )
        need(
            not any((out / n).exists() for n in ("STOP", "FINISHED", "EXHAUSTED")),
            "terminal result",
        )
    else:
        json.dump(identity, fp)
        fp.flush()
        os.fsync(fp.fileno())
        out.mkdir()
        write(out / "identity.json", identity)
        write(out / "environment.json", environment)
        write(out / "approval.json", text)
    return out, fp
