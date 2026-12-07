"""Advance the fixed angular kernel one stage at a time and log its enclosures."""

import json
import os
import select
import subprocess
import tempfile
import time
from fractions import Fraction as F

from e4_support import AXES, STAGES, box_json, norm_bounds_squared
from interval_math import arr, encode, intersect, ivjson, rounded, unpack
from shape_st import assemble_interior, interior_jobs, partial_diagnostics


class EvaluationStopped(Exception):
    def __init__(self, state, detail):
        super().__init__(detail)
        self.state = state
        self.detail = detail


class Clock:
    def __init__(self, start_ns, budget_ns, stop_requested, sample_memory):
        self.start_ns = start_ns
        self.end_ns = start_ns + budget_ns
        self.stop_requested = stop_requested
        self.sample_memory = sample_memory

    def poll(self):
        if self.stop_requested():
            raise EvaluationStopped("PARTIAL", "operator stop")
        remaining_ns = self.end_ns - time.monotonic_ns()
        if remaining_ns <= 0:
            raise EvaluationStopped("BUDGET", "monotonic wall-clock limit reached")
        self.sample_memory()
        return min(0.25, remaining_ns / 1_000_000_000)


class StagedIntegral:
    """Keep the kernel's angle tree between stages while one integral per case runs."""

    def __init__(self, kernel, stage_io, args):
        self.args = args
        self.stage = 0
        self.waiting = False
        self.previous_calls = 0
        self.previous_cpu_ns = 0
        self.previous_integrand_wall_ns = 0
        self.previous_integrand_cpu_ns = 0
        self.buffer = b""
        self.last_raw_line = None
        self.errors = tempfile.TemporaryFile()
        read_fd, self.permit = os.pipe()
        try:
            env = dict(os.environ, E4_STAGE_FD=str(read_fd), LD_PRELOAD=str(stage_io),
                       LC_ALL="C")
            self.process = subprocess.Popen(
                [str(kernel), *args], stdout=subprocess.PIPE, stderr=self.errors,
                pass_fds=(read_fd,), env=env,
            )
        except BaseException:
            os.close(self.permit)
            self.errors.close()
            raise
        finally:
            os.close(read_fd)

    def failure(self):
        self.errors.seek(0)
        message = self.errors.read().decode("utf-8", errors="replace").strip()
        state = "INCONSISTENT" if "INCONSISTENT" in message else "PARTIAL"
        return EvaluationStopped(state, f"kernel rc={self.process.poll()}: {message}")

    def advance(self, panels, clock):
        started_ns = time.monotonic_ns()
        clock.poll()
        if panels != STAGES[self.stage]:
            raise ValueError("integral advanced out of order")
        if self.waiting:
            os.write(self.permit, b"+")
            self.waiting = False
        fd = self.process.stdout.fileno()
        while b"\n" not in self.buffer:
            ready, _, _ = select.select([fd], [], [], clock.poll())
            if ready:
                data = os.read(fd, 16384)
                if not data:
                    raise self.failure()
                self.buffer += data
        line, self.buffer = self.buffer.split(b"\n", 1)
        self.last_raw_line = line.decode("utf-8", errors="replace")
        if self.buffer:
            raise EvaluationStopped("PARTIAL", "kernel emitted an unrequested stage")
        clock.poll()
        self.waiting = True
        raw = json.loads(line)
        record = self.validate(raw, panels)
        self.stage += 1
        if panels == STAGES[-1]:
            os.write(self.permit, b"+")
            self.waiting = False
            while self.process.poll() is None:
                try:
                    self.process.wait(timeout=clock.poll())
                except subprocess.TimeoutExpired:
                    continue
            if self.process.returncode or os.read(fd, 1):
                raise self.failure()
        record["new_wall_ns"] = time.monotonic_ns() - started_ns
        return record

    def validate(self, raw, panels):
        if raw["panels"] != panels:
            raise ValueError("kernel returned an unexpected angular stage")
        interval = read_interval(raw["interval"])
        outer = read_interval(raw["outer"])
        legacy = read_interval(raw["legacy_outer"])
        if not legacy[0] <= outer[0] <= outer[1] <= legacy[1]:
            raise EvaluationStopped("INCONSISTENT", f"outer inclusion failed: {raw}")
        grids = raw["grids"]
        contact = "cap" in raw
        expected_calls = (32 + 4 * ((panels - 32) // 3)) * (1 if contact else 5)
        if (set(grids) != {"contact", "1x4", "2x2", "4x1"}
                or any(type(n) is not int or n < 0 for n in grids.values())
                or sum(grids.values()) != panels
                or grids["contact"] != (panels if contact else 0)
                or raw["panel_calls"] != expected_calls
                or (self.args[0] == "0" and contact)
                or (self.args[0] == "2" and not contact)
                or (not contact and interval != outer)):
            raise ValueError("invalid stage counters, contact mode or interval")
        if any(read_number(raw[k]) < 0 for k in ("coarse_2R_sum", "composite_2R_sum")):
            raise ValueError("negative remainder width")
        if contact:
            for key in ("cap", "rho", "eta", "delta"):
                read_interval(raw[key])
        for key in ("integrand_calls", "integrand_wall_ns", "integrand_cpu_ns", "process_cpu_ns"):
            if type(raw.get(key)) is not int or raw[key] < 0:
                raise ValueError("missing or invalid kernel timing/counter field: " + key)
        if raw["integrand_calls"] != 7 * raw["panel_calls"]:
            raise ValueError("integrand call count differs from registered panel formula")
        cpu_ns = raw["process_cpu_ns"] - self.previous_cpu_ns
        integrand_wall_ns = raw["integrand_wall_ns"] - self.previous_integrand_wall_ns
        integrand_cpu_ns = raw["integrand_cpu_ns"] - self.previous_integrand_cpu_ns
        if min(cpu_ns, integrand_wall_ns, integrand_cpu_ns) < 0:
            raise ValueError("nonmonotone kernel timer")
        self.previous_cpu_ns = raw["process_cpu_ns"]
        self.previous_integrand_wall_ns = raw["integrand_wall_ns"]
        self.previous_integrand_cpu_ns = raw["integrand_cpu_ns"]
        calls = raw["panel_calls"] - self.previous_calls
        self.previous_calls = raw["panel_calls"]
        return dict(raw, args=self.args, width=width(interval), natural_only_cells=False,
                    new_panel_calls=calls, new_gauss_nodes=4 * calls,
                    new_integrand_calls=7 * calls, new_cpu_ns=cpu_ns,
                    new_integrand_wall_ns=integrand_wall_ns,
                    new_integrand_cpu_ns=integrand_cpu_ns,
                    mean_integrand_wall_ns_exact=str(F(integrand_wall_ns, 7 * calls)))

    def close(self):
        os.close(self.permit)
        try:
            if not self.waiting and self.process.poll() is None:
                self.process.terminate()
            try:
                self.process.wait(timeout=0.5)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()
        finally:
            self.process.stdout.close()
            self.errors.close()


def read_number(raw):
    if (not isinstance(raw, list) or len(raw) != 2
            or type(raw[0]) is not str or type(raw[1]) is not int):
        raise ValueError("expected exact two-part binary endpoint")
    return F(int(raw[0])) * F(2) ** raw[1]


def read_interval(raw):
    lo, hi = map(read_number, raw)
    if lo > hi:
        raise EvaluationStopped("INCONSISTENT", f"reversed interval: {raw}")
    return lo, hi


def width(interval):
    return encode(rounded(interval[1] - interval[0], True))


class BoxEvaluation:
    def __init__(self, kernel, stage_io, box, watch_pid):
        self.kernel = kernel
        self.stage_io = stage_io
        self.box = box
        self.watch_pid = watch_pid
        self.contact = norm_bounds_squared(box)[1] >= 1
        self.jobs = {}
        self.processes = {}
        self.records = {}
        self.active = None
        self.old_previous = None
        if self.contact:
            self.jobs["D"] = tuple(["2", "2", "-1", *arr(box)])
        else:
            self.jobs = interior_jobs(box)

    def telemetry_partial(self):
        def available(name):
            try:
                return self.value(name)
            except (KeyError, TypeError):
                return None
        diagnostic = partial_diagnostics(self.box, available)
        if self.contact:
            diagnostic["status"] = "NOT_APPLICABLE_CONTACT"
            diagnostic["reason"] = "legacy contact route; equation (9) not used"
        diagnostic["interrupted_raw"] = None
        if self.active is not None and self.jobs[self.active] in self.processes:
            integral = self.processes[self.jobs[self.active]]
            integral.errors.seek(0)
            diagnostic["interrupted_raw"] = {
                "name": self.active, "args": list(self.jobs[self.active]),
                "last_stdout_line": integral.last_raw_line,
                "completed_stage_count": integral.stage,
                "stdout_partial": integral.buffer.decode("utf-8", errors="replace"),
                "stderr": integral.errors.read().decode("utf-8", errors="replace"),
            }
        return diagnostic

    def advance(self, panels, previous, clock):
        self.records = {}
        aliases = {}
        for name, spec in self.jobs.items():
            if spec in aliases:
                self.records[name] = {"same_as": aliases[spec]}
                continue
            self.active = name
            clock.poll()
            if spec not in self.processes:
                integral = StagedIntegral(self.kernel, self.stage_io, list(spec))
                self.processes[spec] = integral
                self.watch_pid(integral.process.pid)
            self.records[name] = self.processes[spec].advance(panels, clock)
            aliases[spec] = name
        self.active = None
        try:
            if self.contact:
                direct = self.value("D")
                result = direct if previous is None else intersect(previous, direct)
                data = {
                    "R2": {"status": "NOT_APPLICABLE", "axis_order": AXES,
                           "parameter_widths": ["NOT_APPLICABLE"] * 5,
                           "angle_width": "NOT_APPLICABLE", "outside": self.records["D"]["outer"],
                           "outside_width": width(read_interval(self.records["D"]["outer"])),
                           "cap": self.records["D"]["cap"], "intersection_width": width(result)},
                    "shape_st": self.telemetry_partial(),
                    "components": {"direct": ivjson(direct)},
                    "stage_interval": ivjson(direct), "interval": ivjson(result),
                }
            else:
                result, data = assemble_interior(self.box, self.value, previous, self.old_previous)
                self.old_previous = unpack(data["shape_st"]["old_cumulative_interval"])
        except RuntimeError as exc:
            raise EvaluationStopped("INCONSISTENT", str(exc)) from exc
        clock.poll()
        return result, dict(data, box=box_json(self.box), contact=self.contact, integrals=self.records)

    def value(self, name):
        entry = self.records[name]
        if "same_as" in entry:
            entry = self.records[entry["same_as"]]
        return unpack(entry["interval"])

    def close(self):
        for integral in self.processes.values():
            integral.close()
