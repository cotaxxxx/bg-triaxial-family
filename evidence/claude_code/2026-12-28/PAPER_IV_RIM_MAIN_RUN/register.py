"""Pack a finished run into ZIPs below 90 MB, and unpack them.  python3 -B register.py OUT NEW_DIR"""

import json, sys, zipfile
from pathlib import Path
from gate import need, sha

CAP = 80_000_000


def pack(out, dest):
    need(not any((out / n).exists() for n in ("STOP", "EXHAUSTED")), "failed run: hand the whole folder to the Judge")
    seal = json.loads((out / "FINISHED").read_text())
    need(all(Path(n).name == n and sha(out / n) == h for n, h in seal.items()), "seal")
    files = [out / n for n in sorted(seal)] + [out / "FINISHED"]
    for n, h in sorted(json.loads((out / "inventory.json").read_text()).items()):
        need(Path(n).name == n and sha(out / "tickets" / n) == h, "ticket " + n)
        files.append(out / "tickets" / n)
    dest.mkdir()
    index, parts, block, size = [], [], [], 0

    def flush():
        nonlocal block, size
        name = "part%03d.zip" % len(parts)
        with zipfile.ZipFile(dest / name, "x", zipfile.ZIP_STORED) as z:
            for p in block:
                z.write(p, p.relative_to(out).as_posix())
        parts.append([name, sha(dest / name)])
        block, size = [], 0

    for p in files:
        n = p.stat().st_size
        need(n < CAP, "single file above the limit")
        if size + n > CAP:
            flush()
        block.append(p)
        size += n + 300
        index.append([p.relative_to(out).as_posix(), n, sha(p)])
    flush()
    (dest / "INDEX.json").write_text(json.dumps(dict(files=index, parts=parts), sort_keys=True) + "\n")
    for p in sorted(dest.iterdir()):
        need(p.stat().st_size < 90_000_000, "size")
        print(sha(p), p.name)


def unpack(src, out):
    """Every file of the index exactly once, nothing else."""
    idx = json.loads((src / "INDEX.json").read_text())
    need({p.name for p in src.iterdir()} == {"INDEX.json"} | {n for n, _ in idx["parts"]}, "part inventory")
    want = {n: (size, h) for n, size, h in idx["files"]}
    need(len(want) == len(idx["files"]), "duplicate name")
    (out / "tickets").mkdir()
    for name, h in idx["parts"]:
        need(sha(src / name) == h, "part hash")
        with zipfile.ZipFile(src / name) as z:
            for info in z.infolist():
                p = out / info.filename
                need(info.filename in want and p.parent in (out, out / "tickets") and not p.exists(), "member name")
                p.write_bytes(z.read(info))
                need((p.stat().st_size, sha(p)) == want.pop(info.filename), "member " + info.filename)
    need(not want, "missing member")


if __name__ == "__main__":
    pack(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
