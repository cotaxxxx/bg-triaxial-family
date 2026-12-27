"""Only in disposable repositories. Never create real approvals."""

from gate import *
from pathlib import Path
import sys, tempfile, shutil, subprocess, time


def cmd(home, *args):
    return subprocess.check_output(["git", "-C", str(home), *args], text=True).strip()


def fixture(root, profile):
    repo = root / "copy"
    repo.mkdir(parents=True)

    def git(*a):
        return cmd(repo, *a)

    git("init", "-q")
    git("config", "user.name", "fixture")
    git("config", "user.email", "fixture@example.invalid")

    def commit():
        git("add", ".")
        git("commit", "-qm", "synthetic only")
        return git("rev-parse", "HEAD")

    (repo / "fixture").write_text("base")
    base = commit()
    prev = root / "previous"
    prev.mkdir()
    write(
        prev / "START.json",
        dict(stage=5, bundle=ADOPTED[0], frozen=ADOPTED[1], approval=base),
    )
    write(prev / "SUMMARY.json", dict(status="PASS", eps=16))
    output_hashes(prev)
    digest = sha(prev / "RESULT.sha256")
    home = repo / PREFIX
    shutil.copytree(HOME, home)
    p = home / "gate.py"
    text = p.read_text().replace(SCOPE, base).replace(PREVIOUS, digest)
    # Keep the gate, change only fixture identities and machine resource profile.
    text += (
        "\nPARENT="
        + repr(base)
        + "\nPROFILE="
        + repr(profile)
        + "\nDISK=MEM=100000000\nVERSIONS="
        + repr(
            VERSIONS[:3]
            + (
                subprocess.check_output(["gcc", "-dumpfullversion"], text=True).strip(),
                subprocess.check_output(["objdump", "--version"], text=True)
                .splitlines()[0]
                .split()[-1],
            )
        )
        + "\n"
    )
    p.write_text(text)
    m = home / "FROZEN.sha256"
    m.write_text(
        "".join(sha(p) + "  " + p.name + "\n" for p in sorted(home.iterdir()) if p != m)
    )
    pin = sha(m)
    bundle = commit()
    git("checkout", "-qb", "test-approvals", base)
    flags = {}
    for w in (1, 12):
        ruling = "evidence/chat/2026-12-27/JUDGE_FIXTURE_" + str(w) + ".md"
        p = repo / ruling
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(
            "APPROVE PROPOSITION_I_MAIN_RUN ONCE\nBUNDLE "
            + bundle
            + "\nFROZEN "
            + pin
            + "\nCPU_SECONDS 720000\nEPS_DENOM 16\nPREVIOUS_RESULT "
            + digest
            + "\n"
        )
        approval = commit()
        flags[w] = [
            sys.executable,
            "-B",
            "run.py",
            "--judge-execution",
            "--bundle",
            bundle,
            "--approval",
            approval,
            "--frozen",
            pin,
            "--ruling",
            ruling,
            "--previous",
            str(prev),
            "--workers",
            str(w),
            "--out",
            str(root / str(w)),
        ]
    git("update-ref", CHAT, approval)
    git("checkout", "-q", bundle)
    return home, flags


def drive(home, args, code=0):
    p = subprocess.run(args, cwd=home)
    need(p.returncode == code, "exit " + str(p.returncode))


def audit(home, flag, path, code=0):
    drive(home, [sys.executable, "-B", "audit.py", flag, str(path)], code)


def interrupt(home, flags, out, stage):
    p = subprocess.Popen(flags, cwd=home)
    while p.poll() is None:
        keys = list((out / "tickets").glob(stage + "_*.sha"))
        if keys:
            p.terminate()
            break
        time.sleep(0.003)
    need(p.wait() == 130, "interruption " + stage)
    saved = {x: x.stat().st_mtime_ns for x in (out / "tickets").glob("*.bin")}
    need(keys, "saved tickets")
    print("interrupted", stage, len(keys), flush=True)
    return saved


def scenario(root, profile):
    home, flags = fixture(root, profile)
    out = root / "12"
    if profile == "toy":
        copy = root / "serial"
        shutil.copytree(root / "copy", copy)
        drive(copy / PREFIX, flags[1])
        saved = {}
        for n, stage in enumerate(["point", "sample", "coef", "restrict", "box"]):
            prev = saved
            saved = interrupt(
                home, flags[12] + (["--resume", "termination"] if n else []), out, stage
            )
            need(prev.items() <= saved.items(), "ticket recalculated")
        drive(home, flags[12] + ["--resume", "power"])
        need(all(p.stat().st_mtime_ns == v for p, v in saved.items()), "resume")
        for name in ["inventory.json", "summary.json", "plan.json"]:
            need(
                (out / name).read_bytes() == (root / "1" / name).read_bytes(),
                "byte comparison",
            )
        for p in (out / "tickets").iterdir():
            need(
                p.read_bytes() == (root / "1" / "tickets" / p.name).read_bytes(),
                "ticket bytes",
            )
        print("byte identity PASS", flush=True)
        audit(home, "--full", out)
    else:
        drive(home, flags[12], 2)
        r = json.loads((out / "summary.json").read_text())["parents"]
        need(
            r["COVERED"] == 52800
            and r["UNRESOLVED" if profile == "cap" else "RETURN_JUDGE"] == 3840,
            "finish after bad parent",
        )
    archive = root / "archive"
    drive(home, [sys.executable, "-B", "register.py", str(out), str(archive)])
    hidden = root / "offline"
    out.rename(hidden)
    audit(home, "--zip", archive, 0 if profile == "toy" else 2)
    hidden.rename(out)
    if profile == "toy":
        tamper(home, out)


def tamper(home, out):
    import zlib, io, numpy as np
    from tickets import enc, digest

    def negative(label):
        r = subprocess.run(
            [sys.executable, "-B", "audit.py", "--full", str(out)],
            cwd=home,
            capture_output=True,
        )
        need(r.returncode == 1 and b"Traceback" in r.stderr, "accepted " + label)
        print("rejected", label, r.stderr.decode().splitlines()[-1][:85], flush=True)

    folder = out / "tickets"
    a, b = sorted(folder.glob("point_*.bin"))[:2]
    x, y = a.read_bytes(), b.read_bytes()
    a.unlink()
    negative("missing")
    a.write_bytes(y)
    b.write_bytes(x)
    negative("swap")
    a.write_bytes(x)
    b.write_bytes(y)
    for label, p in [
        ("narrow", a),
        ("unit", sorted(folder.glob("coef_*.bin"))[0]),
        ("truncated", sorted(folder.glob("box_*.bin"))[0]),
        ("foreign", a),
    ]:
        files = [p, p.with_suffix(".sha"), out / "inventory.json", out / "FINISHED"]
        old = [f.read_bytes() for f in files]
        header, body = old[0].split(b"\n", 1)
        meta = json.loads(header)
        data = zlib.decompress(body)
        if label == "foreign":
            meta[0] = "f" * 40
        elif label == "unit":
            ar = np.load(io.BytesIO(data), allow_pickle=False)
            ar.flat[0] += 1
            f = io.BytesIO()
            np.save(f, ar, allow_pickle=False)
            data = f.getvalue()
        elif label == "narrow":
            lines = data.splitlines()
            r = json.loads(lines[1])
            r["point"]["W"][0] += 1
            lines[1] = enc(r)
            data = b"\n".join(lines) + b"\n"
        else:
            r = json.loads(data)
            r["tree"].pop()
            data = enc(r)
        meta[2] = digest(data)
        p.write_bytes(enc(meta) + b"\n" + zlib.compress(data, 3))
        files[1].write_text(sha(p))
        inv = json.loads(old[2])
        inv[p.name] = sha(p)
        files[2].write_bytes(enc(inv))
        seal = json.loads(old[3])
        seal["inventory.json"] = sha(files[2])
        files[3].write_bytes(enc(seal))
        negative(label)
        for f, v in zip(files, old):
            f.write_bytes(v)


if __name__ == "__main__":
    for profile in sys.argv[1:] or ["toy", "cap", "negative"]:
        with tempfile.TemporaryDirectory() as d:
            scenario(Path(d), profile)
