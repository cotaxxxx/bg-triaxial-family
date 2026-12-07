"""Artificial stage records exercise the adapter without starting a process."""
import io
import sys
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import e4_kernel as adapter
from interval_math import ivjson, ri
from shape_st import assemble_interior, interior_jobs


class Clock:
    def poll(self):
        return 0.1


def constant_case():
    # Loose interval bounds on the artificial constant polynomial 7.
    box = ((F(1), F(3, 2)), (F(1), F(5, 4)), (F(0), F(1, 32)),
           (F(0), F(1, 64)), (F(0), F(1, 64)))
    jobs = interior_jobs(box)
    values = {name: ((F(7), F(7)) if name in ("D", "I0", "base") or name.startswith("C_")
                     else (F(0), F(0))) for name in jobs}
    return box, jobs, values


def check_adapter():
    box, jobs, values = constant_case()
    by_spec = {spec: values[name] for name, spec in jobs.items()}
    created = []

    class FakeIntegral:
        def __init__(self, kernel, stage_io, args):
            self.args = tuple(args)
            self.process = SimpleNamespace(pid=123)
            self.closed = False
            self.errors = io.BytesIO(b"synthetic stderr")
            self.last_raw_line = None
            self.buffer = b""
            created.append(self)

        def advance(self, panels, clock):
            return {"interval": ivjson(by_spec[self.args]), "panels": panels,
                    "new_panel_calls": 1, "new_gauss_nodes": 4, "new_integrand_calls": 7,
                    "new_wall_ns": 10, "new_cpu_ns": 9, "new_integrand_wall_ns": 8,
                    "new_integrand_cpu_ns": 7}

        def close(self):
            self.closed = True

    with patch.object(adapter, "StagedIntegral", FakeIntegral):
        work = adapter.BoxEvaluation(Path("NO_EXECUTION"), Path("NO_EXECUTION"), box, lambda _: None)
        prior = None
        for panels in (128, 512, 2048):
            prior, data = work.advance(panels, prior, Clock())
            assert prior == (F(7), F(7)) and data["shape_st"]["status"] == "MEASURED"
            assert data["nonpositive_witness"] is None
        assert len(created) == len(set(jobs.values()))
        work.close()
        assert all(item.closed for item in created)

        point = ((F(1), F(1)), (F(1), F(1)), (F(0), F(0)), (F(0), F(0)), (F(0), F(0)))
        point_jobs = interior_jobs(point)
        by_spec.update({spec: (F(7), F(7)) for spec in point_jobs.values()})
        work = adapter.BoxEvaluation(Path("NO_EXECUTION"), Path("NO_EXECUTION"), point, lambda _: None)
        result, data = work.advance(128, None, Clock())
        assert all("same_as" in data["integrals"]["C_" + name] for name in ("00", "01", "10", "11"))
        assert data["shape_st"]["K_s"]["status"] == "NOT_APPLICABLE_ZERO_WIDTH"
        work.close()
    print("PASS artificial adapter stages, integral reuse and degenerate corner aliases")


def check_records():
    obj = adapter.StagedIntegral.__new__(adapter.StagedIntegral)
    obj.args = ["0", "2", "-1"]
    obj.previous_calls = obj.previous_cpu_ns = obj.previous_integrand_wall_ns = obj.previous_integrand_cpu_ns = 0
    for panels in (128, 512, 2048):
        calls = (32 + 4 * ((panels - 32) // 3)) * 5
        raw = {"panels": panels, "interval": ivjson(ri(1, 2)), "outer": ivjson(ri(1, 2)),
               "legacy_outer": ivjson(ri(0, 3)), "grids": {"contact": 0, "1x4": 0, "2x2": panels, "4x1": 0},
               "panel_calls": calls, "coarse_2R_sum": ["1", 0], "composite_2R_sum": ["1", 0],
               "integrand_calls": 7 * calls, "process_cpu_ns": 100 * calls,
               "integrand_wall_ns": 70 * calls, "integrand_cpu_ns": 60 * calls}
        record = obj.validate(raw, panels)
        assert record["new_integrand_calls"] == 7 * record["new_panel_calls"]
        assert record["mean_integrand_wall_ns_exact"] == "10"
    malformed = dict(raw, integrand_calls=0)
    try:
        obj.validate(malformed, 2048)
    except ValueError:
        pass
    else:
        raise AssertionError("malformed artificial counters accepted")
    print("PASS artificial kernel counter/time validation")


def check_old_nonpositive():
    box, jobs, values = constant_case()
    # All bounds enclose the artificial constant -1, while the old midpoint
    # value alone is sharp enough to certify nonpositivity.
    for name in values:
        if name in ("D", "base") or name.startswith("C_"):
            values[name] = (F(-2), F(2))
    values["I0"] = (F(-2), F(-1))
    result, data = assemble_interior(box, values.__getitem__)
    assert result[1] > 0
    assert data["nonpositive_witness"]["source"] == "old_center"
    assert data["nonpositive_witness"]["interval"] == ivjson((F(-2), F(-1)))
    print("PASS existing nonpositive stop witness retained without tightening the new interval")


if __name__ == "__main__":
    check_adapter()
    check_records()
    check_old_nonpositive()
    print("SYNTHETIC_ONLY: no subprocess and no angular quadrature")
