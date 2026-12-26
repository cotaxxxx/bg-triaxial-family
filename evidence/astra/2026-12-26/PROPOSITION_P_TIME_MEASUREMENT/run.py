import argparse, re, platform, resource, signal, time, subprocess, os, sys
from pathlib import Path

HOME = Path(__file__).resolve().parent
SCOPE = "362441a2f7ae3786fa4b39bbd9b28bba86876d49"
PARENT = "6918de297a7d4e33e8b00abe0a299ede3b414025"


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def clock():
    u = resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time_ns() + round(1e9 * (u.ru_utime + u.ru_stime))


def freeze(pin):
    def digest(p):
        return hashlib.sha256(p.read_bytes()).hexdigest()

    m = Path("FROZEN.sha256")
    need(digest(m) == pin, "manifest")
    files = sorted(p for p in HOME.iterdir() if p.name != m.name)
    need(
        m.read_text() == "".join(digest(p) + "  " + p.name + "\n" for p in files),
        "files",
    )


PREFIX = "evidence/astra/2026-12-26/PROPOSITION_P_TIME_MEASUREMENT"
CHAT = "refs/remotes/origin/evidence/triaxial-chat"


def git(*args):
    return (
        subprocess.check_output(["git", "--no-replace-objects", "-C", HOME, *args])
        .decode()
        .strip()
    )


def authorize(a):
    for field in [a.bundle, a.approval]:
        need(re.fullmatch("[0-9a-f]{40}", field), "full commit required")
    need(
        a.bundle == git("rev-parse", "HEAD")
        and git("rev-parse", "--show-prefix") == PREFIX + "/",
        "bundle revision",
    )
    need(a.approval not in (a.bundle, SCOPE, PARENT), "separate execution approval")
    need(
        re.fullmatch(r"evidence/chat/[0-9-]+/[A-Za-z0-9_-]+\.md", a.ruling),
        "ruling path",
    )
    git("merge-base", "--is-ancestor", a.approval, CHAT)
    git("merge-base", "--is-ancestor", SCOPE, a.approval)
    need(git("rev-parse", a.approval + "^{commit}") == a.approval, "ruling commit")
    ruling = git("show", a.approval + ":" + a.ruling)
    authorization(ruling, a.bundle, a.frozen)
    freeze(a.frozen)
    need(not (HOME / "build").exists(), "clean unbuilt checkout")
    expected = {str(p.relative_to(HOME)) for p in HOME.rglob("*") if p.is_file()}
    need(
        set(git("ls-tree", "-r", "--name-only", "HEAD", "--", ".").splitlines())
        == expected,
        "git inventory",
    )
    for p in expected:
        need(
            not (HOME / p).is_symlink()
            and git("hash-object", "--no-filters", p)
            == git("rev-parse", "HEAD:" + PREFIX + "/" + p),
            "checkout " + p,
        )
    return ruling


def write(path, s):
    with path.open("x") as fp:
        fp.write(s)


def main():
    ap = argparse.ArgumentParser()
    for k in ["bundle", "approval", "ruling", "frozen", "out"]:
        ap.add_argument("--" + k, required=True)
    args = ap.parse_args()
    need(
        Path.cwd() == HOME and sys.platform == "linux" and sys.dont_write_bytecode,
        "cd to bundle, python3 -B",
    )
    need(git("rev-parse", "HEAD^") == PARENT, "parent")
    out = Path(args.out).resolve()
    need(not out.exists() and not out.is_relative_to(HOME), "new external output")
    ruling = authorize(args)
    lock = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir")) / (
        "P-TIME-" + args.bundle
    )
    write(lock, json.dumps(vars(args)))
    out.mkdir(parents=True)
    try:
        import flint

        write(out / "approval.md", ruling + "\n")
        write(
            out / "meta.json",
            json.dumps(
                dict(
                    vars(args),
                    python=sys.version,
                    system=platform.platform(),
                    numpy=np.__version__,
                    flint=flint.__version__,
                )
            ),
        )
        need(
            flint.__version__ == "0.9.0"
            and np.__version__ == "2.3.5"
            and flint.ctx.threads == 1,
            "environment",
        )
        cells = verify()
        rows = []
        with (out / "rows.jsonl").open("x") as fp:
            for rep, i, j, t, r, b in schedule(cells):
                need(clock() < 14400 * 10**9, "budget")
                d = sample(cells[i], j, t, r, b)
                d.update(rep=rep, i=i, clock=clock())
                print(json.dumps(d), file=fp, flush=True)
                rows.append(d)
                validate(d, cells[i], j, t, r, b)
        result = replay(cells, rows)
        need(clock() < 14400 * 10**9, "budget")
        write(
            out / "result.json", json.dumps(dict(cost=result, clock=clock()), indent=2)
        )
    except BaseException as e:
        write(out / "STOP.json", json.dumps(dict(clock=clock(), reason=repr(e))))
        raise


if __name__ == "__main__":
    resource.setrlimit(resource.RLIMIT_AS, (4 * 1024**3,) * 2)
    signal.setitimer(signal.ITIMER_PROF, 14399 - time.process_time())
    from check import *

    main()
