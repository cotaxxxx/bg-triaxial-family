"""Off-sample receipt integration. Only tests a non-passing development gate."""

from unittest.mock import patch
from pathlib import Path
import tempfile
import pilot, check
from ledger import *

box = list(map(point, ("101/100", "101/100", "3/10", "1/3")))
outside(box)


def off(which):
    need(which == 1, "unexpected phase 2")
    yield [0, 0, 1, 2, 2], box


def main():
    with tempfile.TemporaryDirectory() as tmp, patch.object(
        check, "jobs", off
    ), patch.object(pilot, "shape_gate", lambda: {"dev": "only"}), patch.object(
        check, "shape_gate", lambda: {"dev": "only"}
    ):
        d = Path(tmp)
        pilot.BEGIN = pilot.clock()
        gate = pilot.phase(1, d, "DEVELOPMENT")
        need(gate["decision"] is False, "expected stop after one development point")
        f = d / "phase1.jsonl"
        data = list(map(json.loads, f.read_text().splitlines()))
        print(
            "Off-sample point:",
            encode(box),
            "sector 1, replay OK, single point cannot pass gate",
        )
        print("Widths:", next(r["widths"] for r in data if r["type"] == "point_end"))
        print(
            "CPU/wall seconds:",
            [(x - y) / 10**9 for x, y in zip(gate["checked"], pilot.BEGIN)],
        )
        next(r for r in data if r["type"] == "receipt")["result"]["assembly"][
            "width"
        ] = "tampered"
        f.write_text("".join(dump(r) + "\n" for r in data))
        try:
            check.replay(f, "DEVELOPMENT", 1)
        except ValueError as exc:
            print("Actual receipt rejected after corruption:", exc)
        else:
            raise AssertionError("tampered width accepted")


if __name__ == "__main__":
    main()
