"""Compare registered positive boxes with an unmodified 31b551b entry binary."""

from verify_dev import *
import sys, subprocess

with open(sys.argv[2], "x") as fp:
    for row in load():
        if row["part"] != "Ecompare":
            continue
        idx = row["index"]
        p = subprocess.run(
            [sys.argv[1], str(boxes[idx]["root"][0]), "10", *row["box"]],
            capture_output=True,
            text=True,
            timeout=30,
        )
        fp.write(json.dumps([idx, p.returncode, p.stdout, p.stderr]) + "\n")
        fp.flush()
        for k in ["e2_s", "e2_t", "e2_r"]:
            print(
                idx,
                k,
                json.loads(row["stdout"])["fields"][k]
                == json.loads(p.stdout)["fields"][k],
            )
