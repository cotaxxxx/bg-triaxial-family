"""Frozen inventory, separate Judge approval, once-only marker.  Shape of the earlier bundles (7bfc506), reduced."""
from pathlib import Path
import hashlib, os, platform, re, subprocess, time

HOME = Path(__file__).resolve().parent
PREFIX = "evidence/claude_code/2026-12-28/MASS_THIN_OBLATE_T2"
SCOPE = "a65facda7fa7bd52a42252287e5a696a4e25b7fb"     # request; also the parent of the bundle commit
DESIGN = "04a993e89e0038b088d4c1dcf2e6bf4f3f01babd"
DESIGN_PATH = "evidence/astra/2026-12-28/MASS_THIN_OBLATE_DESIGN/DESIGN.md"
DESIGN_SHA = "23923e3921530f31afc937dc7045014f25016e152dad1072153d49ec5b1fc3df"
CHAT = "refs/remotes/origin/evidence/triaxial-chat"
VERSIONS = ("3.11.16", "0.9.0")
LIMIT = 600                                            # CPU seconds, hard limit of the process
TITLE = "APPROVE MASS_THIN_OBLATE_T2 ONCE"
MARK = "mass_thin_oblate_t2.once"


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(*args, raw=False):
    out = subprocess.check_output(["git", "--no-replace-objects", "-C", str(HOME), *args], stderr=subprocess.STDOUT)
    return out if raw else out.decode().strip()


def lines(bundle, frozen):
    return [TITLE, "BUNDLE " + bundle, "FROZEN " + frozen, "DESIGN_SHA256 " + DESIGN_SHA, "CPU_SECONDS %d" % LIMIT]


def approved(text, bundle, frozen):
    rows = [r.strip() for r in text.splitlines()]
    for line in lines(bundle, frozen):
        need(rows.count(line) == 1, "approval line " + line.split()[0])
        key = line.split()[0]
        need(sum(r.split()[:1] == [key] for r in rows) == 1, "approval line repeated: " + key)


def manifest(root=HOME):
    files = sorted(p for p in Path(root).iterdir() if p.name != "FROZEN.sha256")
    need(all(p.is_file() and not p.is_symlink() for p in files), "extra folder or link in the bundle")
    return "".join(sha(p.read_bytes()) + "  " + p.name + "\n" for p in files)


def freeze(pin, root=HOME):
    b = (Path(root) / "FROZEN.sha256").read_bytes()
    need(sha(b) == pin, "FROZEN pin")
    need(b.decode() == manifest(root), "frozen files")


def versions():
    import flint
    got = (platform.python_version(), flint.__version__)
    need(got == VERSIONS, "versions %s, expected %s" % (got, VERSIONS))


def preflight(a):
    """everything that must hold before the one production run; changes nothing"""
    for name in ("bundle", "approval"):
        need(re.fullmatch("[0-9a-f]{40}", getattr(a, name) or ""), "--%s: 40 hex digits" % name)
    need(a.ruling and a.frozen, "--ruling and --frozen are required")
    versions()
    need(git("rev-parse", "HEAD") == a.bundle and git("rev-parse", "HEAD^") == SCOPE, "HEAD or parent")
    need(git("rev-parse", "--show-prefix").rstrip("/") == PREFIX, "path")
    names = set(git("ls-tree", "--name-only", "HEAD", "--", ".").splitlines())
    need(names == {p.name for p in HOME.iterdir()}, "inventory differs from the commit")
    for n in names:
        need(git("hash-object", "--no-filters", str(HOME / n)) == git("rev-parse", "HEAD:%s/%s" % (PREFIX, n)), "bytes " + n)
    freeze(a.frozen)
    need(sha(git("show", "%s:%s" % (DESIGN, DESIGN_PATH), raw=True)) == DESIGN_SHA, "design")
    need(a.approval not in (a.bundle, SCOPE), "approval must be a separate commit")
    need(subprocess.run(["git", "-C", str(HOME), "merge-base", "--is-ancestor", a.approval, CHAT]).returncode == 0,
         "approval is not on evidence/triaxial-chat")
    need(a.ruling in git("diff-tree", "--no-commit-id", "--name-only", "-r", a.approval).splitlines(),
         "the ruling is not a file of the approval commit")
    approved(git("show", "%s:%s" % (a.approval, a.ruling)), a.bundle, a.frozen)
    need(not marker().exists(), "already run once in this clone")


def marker():
    p = Path(git("rev-parse", "--git-common-dir"))
    return (p if p.is_absolute() else HOME / p).resolve() / MARK


def once(path, text):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o444)
    with os.fdopen(fd, "w") as f:
        f.write(text + "\n" + time.strftime("%Y-%m-%dT%H:%M:%SZ\n", time.gmtime()))
        f.flush()
        os.fsync(f.fileno())
