"""Off-sample unit probes. Never run campaign or generate descendants."""

from run import *
from geometry import old_jobs


def main(folder):
    seen = {r for r, k, b in jobs("pilot") + old_jobs("pilot")}
    boxes = json.loads((HOME_DIR / "DEV_BOXES.json").read_text())["boxes"]
    with (folder / "raw.jsonl").open("x", buffering=1) as fp:
        for idx, row in enumerate(boxes):
            r = tuple(row["root"])
            b = tuple(map(F, row["box"]))
            if r in seen:
                raise ValueError("sample overlap")
            probes = [(6, "direct", b)]
            if row["expanded"]:
                probes.append((10, "E", tuple(map(F, row["expanded"]))))
                if b[4]:
                    probes.extend([(10, "Ecompare", b), (10, "C1", b)])
            elif b[5] == 1:
                probes.append((10, "direct", b))
            else:
                probes.extend((q, "C1", b) for q in (10, 14, 16))
            for q, part, domain in probes:
                rec = dict(index=idx, q=q, part=part, box=list(map(str, domain)))
                limit = policy.cap(q, b)
                t = clocks()
                try:
                    if part == "Ecompare":
                        cp = subprocess.run(
                            [str(ENTRY), str(r[0]), "10", *map(str, b), "E_ONLY"],
                            text=True,
                            capture_output=True,
                            timeout=30,
                            env=dict(os.environ, ENTRY_CPU_LIMIT="2"),
                        )
                        rec.update(stdout=cp.stdout, stderr=cp.stderr, rc=cp.returncode)
                    else:
                        raw, times = stage(r[0], region(r[3]), q, b, (limit, 30), part)
                        rec.update(raw=raw, times=times)
                except Stop as e:
                    rec.update(
                        status=e.state,
                        reason=e.reason,
                        stdout=getattr(e, "stdout", ""),
                        stderr=getattr(e, "stderr", ""),
                    )
                rec["cpu"] = clocks()[0] - t[0]
                rec["within"] = rec["cpu"] < limit
                fp.write(dump(rec) + "\n")
                print(
                    idx,
                    q,
                    part,
                    rec.get("status", rec.get("rc", "ok")),
                    round(rec["cpu"], 3),
                    flush=True,
                )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
