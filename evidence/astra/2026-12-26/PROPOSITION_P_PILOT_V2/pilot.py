"""Linux single-use supervisor. Must be invoked from an approved Git checkout."""

import argparse, re, os, platform, shutil
from worker import *
from check import (
    points,
    parents,
    shape_gate,
    replay,
    check,
    authorization,
    deadline,
    hit,
)

PREFIX = "evidence/astra/2026-12-26/PROPOSITION_P_PILOT_V2"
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
        fp.flush()
        os.fsync(fp.fileno())


class Writer:
    def __init__(self, fp):
        self.fp = fp

    def event(self, tag, **fields):
        self.last = clock()
        print(dump(dict(type=tag, clock=self.last, **fields)), file=self.fp, flush=True)
        return self.last

    def stage(self, X, key, label, q, c1, dead):
        result = evaluate(X, key, label, q, c1, dead)
        return result, self.event("receipt", result=result)


def phase(i, out, identity):
    path = out / f"phase{i}.jsonl"
    with path.open("x") as fp:
        t = Writer(fp)
        if i == 1:
            start = BEGIN
            t.last = start
            print(
                dump(
                    dict(
                        type="begin",
                        clock=start,
                        phase=1,
                        identity=identity,
                        geometry=shape_gate(),
                    )
                ),
                file=fp,
                flush=True,
            )
            value = points(t, start)
        else:
            start = t.event("begin", phase=i, identity=identity, geometry=shape_gate())
            value = parents(t, start)
        os.fsync(fp.fileno())
    a, b, got = replay(path, identity, i)
    need(a == start and value == got, "phase replay")
    sha = digest(path)
    now = clock()
    if hit(now, deadline(start, *[(10000, 25000), (4400, 11000)][i - 1])):
        value = "GLOBAL_BUDGET"
    return dict(checked=now, decision=value, hash=sha)


def main():
    global BEGIN
    BEGIN = clock()
    ap = argparse.ArgumentParser()
    for k in ["bundle", "approval", "ruling", "frozen", "out"]:
        ap.add_argument("--" + k, required=True)
    a = ap.parse_args()
    need(
        platform.system() == "Linux" and __import__("sys").version_info >= (3, 11),
        "platform",
    )
    resource.setrlimit(resource.RLIMIT_AS, (4 * 1024**3, 4 * 1024**3))
    out = Path(a.out).resolve()
    need(not out.exists() and not out.is_relative_to(HOME), "fresh external output")
    ruling = authorize(a)
    # Common across worktrees. A crash consumes the approval.
    lock = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir")) / (
        "PILOT-P-" + a.bundle
    )
    write(lock, dump(vars(a)))
    out.mkdir(parents=True, exist_ok=False)
    try:
        write(out / "approval.md", ruling + "\n")
        subprocess.run(["sh", HOME / "build.sh"], check=True, timeout=300)
        shutil.copyfile(HOME / "build/p", out / "p")
        ident = dict(
            vars(a),
            scope=SCOPE,
            grade="DIAGNOSTIC_ONLY",
            binary=digest(out / "p"),
            ruling_sha=digest(out / "approval.md"),
            platform=platform.uname(),
            python=platform.python_version(),
        )
        ident["ruling_path"] = ident.pop("ruling")
        ident["ruling"] = ident.pop("ruling_sha")
        write(out / "identity.json", dump(ident))
        h = digest(out / "identity.json")
        first = phase(1, out, h)
        write(out / "gate.json", dump(first))
        result = {"identity": h, "1": first}
        if first["decision"] is True:
            result["2"] = phase(2, out, h)
        write(out / "result.json", dump(result))
        print(dump(check(out)))
    except BaseException as e:
        write(out / "STOP.json", dump(dict(clock=clock(), reason=repr(e))))
        raise


if __name__ == "__main__":
    main()
