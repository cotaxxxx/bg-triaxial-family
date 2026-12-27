"""Split a deterministic byte stream into independently valid ZIPs."""

import sys, zipfile, tempfile, json
from pathlib import Path
from gate import need, sha
from tickets import enc, digest, atomic

CAP = 89000000


def pack(out, dest):
    need(not any((out / k).exists() for k in ["STOP", "EXHAUSTED"]), "failed run")
    seal = json.loads((out / "FINISHED").read_bytes())
    files = []
    for k, v in sorted(seal.items()):
        need(Path(k).name == k and sha(out / k) == v, "run seal")
        files.append(out / k)
    files.append(out / "FINISHED")
    for k, v in sorted(json.loads((out / "inventory.json").read_bytes()).items()):
        need(Path(k).name == k, "path")
        if not k.startswith("point_"):
            p = out / "tickets" / k
            need(sha(p) == v, "archive ticket")
            files.append(p)
    dest.mkdir()
    index = [[str(p.relative_to(out)), p.stat().st_size, sha(p)] for p in files]
    block = bytearray()
    parts = []

    def flush():
        p = dest / ("part%05d.zip" % len(parts))
        with zipfile.ZipFile(p, "x") as z:
            z.writestr(zipfile.ZipInfo("stream"), block)
        need(p.stat().st_size <= 90000000, "part size")
        parts.append(sha(p))
        block.clear()

    for p in files:
        with p.open("rb") as f:
            while data := f.read(CAP - len(block)):
                block.extend(data)
                if len(block) == CAP:
                    flush()
    if block:
        flush()
    with zipfile.ZipFile(dest / "index.zip", "x") as z:
        z.writestr(zipfile.ZipInfo("index"), enc([index, parts]))
    need((dest / "index.zip").stat().st_size <= 90000000, "index size")
    print("index.zip SHA-256", sha(dest / "index.zip"))


def unpack(src, out):
    with zipfile.ZipFile(src / "index.zip") as z:
        files, parts = json.loads(z.read("index"))
    need(
        set(p.name for p in src.iterdir())
        == {"index.zip"} | {"part%05d.zip" % i for i in range(len(parts))},
        "part inventory",
    )

    def blocks():
        for i, h in enumerate(parts):
            p = src / ("part%05d.zip" % i)
            need(sha(p) == h, "zip digest")
            with zipfile.ZipFile(p) as z:
                yield z.read("stream")

    stream = blocks()
    data = b""
    at = 0
    (out / "tickets").mkdir()
    for k, n, h in files:
        p = out / k
        need(
            p.parent in (out, out / "tickets") and not p.exists() and n >= 0,
            "unsafe name",
        )
        with p.open("xb") as f:
            while n:
                if at == len(data):
                    data = next(stream)
                    at = 0
                m = min(n, len(data) - at)
                f.write(data[at : at + m])
                at += m
                n -= m
        need(sha(p) == h, "file hash")
        if p.parent == out / "tickets":
            p.with_suffix(".sha").write_text(h)
    need(at == len(data) and next(stream, None) is None, "trailing archive")


if __name__ == "__main__":
    pack(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
