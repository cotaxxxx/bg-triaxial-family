#!/usr/bin/env python3
"""Register the frozen, explicitly approved E4 RUN2 result once.

Creates an isolated index-only Git repository in registration_checkout, adds
only the prescribed result prefix, verifies every staged blob, commits, then
pushes once without force. No reset, merge, retry, or unrelated branch access.
"""
import datetime
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path("/home/daybreak/SHAPE_ST_E4_RUN2_20261208_aaa1011")
CHECKOUT = ROOT / "registration_checkout"
PREFIX = "evidence/dig/2026-12-08/SHAPE_ST_E4_PC_RESULT_RUN2"
DEST = CHECKOUT / PREFIX
BRANCH = "evidence/triaxial-chat"
ORIGIN = "https://github.com/cotaxxxx/bg-triaxial-family.git"
IDENTITY_REPO = pathlib.Path("/home/daybreak/bg-triaxial-family")
KNOWN_HEAD = "aaa101106737ebf2e178c26aa8ae8f0a1ad4df72"
PREVIOUS_E4 = "2bf05698001fa898182d04f18e8e5077a8d4d345"
ORDER_RULING_COMMIT = "1c0a3928f80f7961f31a4da6e634a9c792f9979c"
ORDER_DECISION = "complete_third_register_then_e4_run2"
ENV = dict(os.environ, GIT_TERMINAL_PROMPT="0")
commit_record = None
push_started = False


def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_new(path, value):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, sort_keys=True, indent=2)
        stream.write("\n")


def redact(text):
    return re.sub(r"(https?://)[^/@\s]+@", r"\1<redacted>@", text)


def command(label, argv, cwd=None, secret_output=False):
    result = subprocess.run(argv, cwd=cwd, env=ENV, stdin=subprocess.DEVNULL,
                            capture_output=True, text=True)
    with (ROOT / "REGISTRATION_GIT.log").open("a", encoding="utf-8") as log:
        log.write(stamp() + " " + label + " exit=" + str(result.returncode) + "\n")
        if not secret_output:
            log.write(redact(result.stdout + result.stderr))
    if result.returncode:
        raise RuntimeError(label + " failed with exit " + str(result.returncode)
                           + "; see REGISTRATION_GIT.log")
    return result.stdout


def git(label, *args, secret_output=False):
    return command(label, ["git", "-C", str(CHECKOUT), *args],
                   secret_output=secret_output)


def file_inventory():
    paths = sorted(path for path in DEST.rglob("*") if path.is_file())
    if any(path.is_symlink() for path in DEST.rglob("*")):
        raise ValueError("result tree contains a symlink")
    return paths


def verify_manifest(prepared):
    manifest = DEST / "RESULT_SHA256SUMS.txt"
    raw = manifest.read_bytes()
    if sha(raw) != prepared["outer_manifest_sha256"]:
        raise ValueError("outer manifest hash differs from REGISTRATION_PREPARED")
    listed = {}
    for line in raw.decode("utf-8").splitlines():
        digest, name = line.split("  ", 1)
        relative = pathlib.PurePosixPath(name)
        if (not re.fullmatch(r"[0-9a-f]{64}", digest)
                or relative.is_absolute() or ".." in relative.parts
                or name in listed or name == "RESULT_SHA256SUMS.txt"):
            raise ValueError("invalid or duplicate outer manifest entry")
        listed[name] = digest
    paths = file_inventory()
    expected = {path.relative_to(DEST).as_posix() for path in paths if path != manifest}
    if set(listed) != expected:
        raise ValueError("outer manifest does not cover exactly all result files")
    for name, digest in listed.items():
        if sha((DEST / name).read_bytes()) != digest:
            raise ValueError("result SHA-256 mismatch: " + name)
    if (len(paths) != prepared["file_count"]
            or sum(path.stat().st_size for path in paths) != prepared["total_bytes"]):
        raise ValueError("result file count or byte count differs from preparation")
    command("outer SHA-256 check", ["sha256sum", "-c", "RESULT_SHA256SUMS.txt"], cwd=DEST)
    return paths, sha(raw)


def main():
    global commit_record, push_started
    if not ROOT.is_dir() or not DEST.is_dir():
        raise SystemExit("STOP: prepared result directory is absent")
    if (CHECKOUT / ".git").exists() or (ROOT / "REGISTRATION_COMMIT.json").exists():
        raise SystemExit("STOP: registration already has Git state; no automatic retry")
    write_new(ROOT / "REGISTRATION_STARTED.json", {
        "started_utc": stamp(), "pid": os.getpid(), "branch": BRANCH,
        "prefix": PREFIX, "known_head_before_fetch": ORDER_RULING_COMMIT,
        "attempt": 2, "approval_commit": KNOWN_HEAD,
        "previous_e4_result_commit": PREVIOUS_E4,
        "order_ruling_commit": ORDER_RULING_COMMIT,
        "registration_script_sha256": sha(pathlib.Path(__file__).read_bytes()),
    })
    started = stamp()
    try:
        prepared = json.loads((ROOT / "REGISTRATION_PREPARED.json").read_text())
        preceding = prepared.get("preceding_stage_registration")
        if (prepared.get("schema") != "shape_st_e4_registration_prepared_v1"
                or prepared.get("status") != "READY" or prepared.get("ready") is not True
                or prepared.get("source_copy_checks_passed") is not True
                or prepared.get("registration_checks_status") not in
                {"PASS", "PASS_WITH_NOT_GENERATED"}
                or prepared.get("attempt") != 2
                or prepared.get("approval_commit") != KNOWN_HEAD
                or prepared.get("previous_e4_result_commit") != PREVIOUS_E4
                or prepared.get("user_order_decision") != ORDER_DECISION
                or prepared.get("order_ruling_commit") != ORDER_RULING_COMMIT
                or prepared.get("prefix") != PREFIX
                or pathlib.Path(prepared.get("destination", "")).resolve() != DEST):
            raise ValueError("packager did not mark this exact result READY")
        if (not isinstance(preceding, dict)
                or preceding.get("stage") != "LAGRANGE_CHECK"
                or preceding.get("repository") != "cotaxxxx/GeoEnclosure"
                or preceding.get("branch") != "dig/lagrange-points-check-result-20261208"
                or preceding.get("registration_complete") is not True
                or preceding.get("order_decision") != ORDER_DECISION
                or not isinstance(preceding.get("commit"), str)
                or re.fullmatch(r"[0-9a-f]{40}", preceding["commit"]) is None):
            raise ValueError("preceding-stage registration metadata is not complete")
        if ("order_ruling_commit" in preceding
                and preceding["order_ruling_commit"] != ORDER_RULING_COMMIT):
            raise ValueError("preceding-stage order amendment metadata differs")
        paths, manifest_hash = verify_manifest(prepared)
        expected_paths = {path.relative_to(CHECKOUT).as_posix() for path in paths}
        git("initialize isolated repository", "init", "--initial-branch=" + BRANCH)
        git("set target origin", "remote", "add", "origin", ORIGIN)
        for key in ("user.name", "user.email"):
            value = command("read " + key + " privately",
                            ["git", "-C", str(IDENTITY_REPO), "config", "--get", key],
                            secret_output=True).strip()
            if not value:
                raise ValueError("existing Git identity has an empty " + key)
            git("copy " + key + " privately", "config", key, value, secret_output=True)
        git("fetch target branch only", "fetch", "--depth=1", "--filter=blob:none",
            "--no-tags", "origin", "refs/heads/" + BRANCH)
        base = git("read fetched base", "rev-parse", "FETCH_HEAD").strip()
        if not re.fullmatch(r"[0-9a-f]{40}", base):
            raise ValueError("fetched base is not a full commit ID")
        if git("check destination absent", "ls-tree", "-r", "--name-only",
               base, "--", PREFIX).strip():
            raise ValueError("result prefix already exists in the fetched base")
        git("set local target branch", "update-ref", "refs/heads/" + BRANCH, base)
        git("load base index without checkout", "read-tree", base)
        git("add only result prefix", "-c", "core.autocrlf=false", "add", "--force", "--", PREFIX)
        changed = git("check staged scope", "diff", "--cached", "--name-status",
                      "--no-renames", "-z").split("\0")
        if changed and changed[-1] == "":
            changed.pop()
        if len(changed) % 2:
            raise ValueError("malformed staged path listing")
        staged_paths = []
        for action, path in zip(changed[::2], changed[1::2]):
            if action != "A" or not path.startswith(PREFIX + "/"):
                raise ValueError("staged change is outside the approved additions")
            staged_paths.append(path)
        if set(staged_paths) != expected_paths or len(staged_paths) != len(expected_paths):
            raise ValueError("staged path inventory differs from frozen files")
        entries = git("read staged object identities", "ls-files", "--stage", "-z",
                      "--", PREFIX).split("\0")
        checked_blobs = 0
        for entry in entries:
            if not entry:
                continue
            metadata, path = entry.split("\t", 1)
            mode, blob, stage = metadata.split()
            data = (CHECKOUT / path).read_bytes()
            expected_blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
            if (stage != "0" or mode not in {"100644", "100755"}
                    or blob != expected_blob or path not in expected_paths):
                raise ValueError("staged bytes/mode differ from source: " + path)
            checked_blobs += 1
        if checked_blobs != len(paths):
            raise ValueError("staged blob count differs")
        # Recheck the complete frozen inventory after staging; do not repair it.
        verify_manifest(prepared)
        message = (
            "dig: preserve approved shape s,t E4 RUN2 PC result\n\n"
            "Approval aaa101106737ebf2e178c26aa8ae8f0a1ad4df72.\n"
            "Bundle d0fe2b85ee229d3901efc57a694f52ccba3f5e3c was attempted once under this new approval.\n"
            "The first E4 stop remains registered at " + PREVIOUS_E4 + ".\n"
            "Judge order amendment " + ORDER_RULING_COMMIT + " section 5 requires the preceding Lagrange check to be registered first.\n"
            "Preceding-stage registration: " + preceding["commit"] + ".\n"
            "Preserve all emitted originals, including stopped/failed stages, "
            "without changing settings or rerunning.\n"
            "Operator status: " + str(prepared["operator_status"]) + ".\n"
            "Scientific judgment remains pending chat.\n"
        )
        (ROOT / "REGISTRATION_COMMIT_MESSAGE.txt").write_text(message)
        git("commit fixed result", "commit", "--quiet", "-F", str(ROOT / "REGISTRATION_COMMIT_MESSAGE.txt"))
        commit = git("read new commit", "rev-parse", "HEAD").strip()
        parent = git("read new parent", "rev-parse", "HEAD^").strip()
        tree = git("read new tree", "rev-parse", "HEAD^{tree}").strip()
        if parent != base:
            raise ValueError("commit parent differs from fetched base")
        committed_paths = set(filter(None, git(
            "check committed scope", "diff-tree", "--no-commit-id", "--name-only",
            "-r", "-z", commit).split("\0")))
        if committed_paths != expected_paths:
            raise ValueError("committed path inventory differs")
        commit_record = {
            "schema": "shape_st_e4_registration_commit_v1", "commit": commit,
            "parent": parent, "tree": tree, "branch": BRANCH, "prefix": PREFIX,
            "attempt": 2, "approval_commit": KNOWN_HEAD,
            "previous_e4_result_commit": PREVIOUS_E4,
            "preceding_stage_registration": preceding,
            "user_order_decision": ORDER_DECISION,
            "order_ruling_commit": ORDER_RULING_COMMIT,
            "source_manifest_sha256": manifest_hash, "source_file_count": len(paths),
            "source_total_bytes": prepared["total_bytes"], "checked_staged_blobs": checked_blobs,
            "source_copy_checks_passed": True, "operator_status": prepared["operator_status"],
            "registration_script_sha256": sha(pathlib.Path(__file__).read_bytes()),
            "prepared_record_sha256": sha((ROOT / "REGISTRATION_PREPARED.json").read_bytes()),
            "started_utc": started, "committed_utc": stamp(),
        }
        write_new(ROOT / "REGISTRATION_COMMIT.json", commit_record)
        push_started = True
        push = subprocess.run(
            ["git", "-C", str(CHECKOUT), "push", "--porcelain", "origin",
             commit + ":refs/heads/" + BRANCH],
            env=ENV, stdin=subprocess.DEVNULL, capture_output=True, text=True)
        push_record = {
            "schema": "shape_st_e4_registration_push_v1",
            "status": "PUSHED" if push.returncode == 0 else "PUSH_FAILED",
            "push_attempted": True, "returncode": push.returncode, "commit": commit,
            "branch": BRANCH, "finished_utc": stamp(),
            "stdout": redact(push.stdout), "stderr": redact(push.stderr),
            "force": False, "retried": False,
        }
        write_new(ROOT / "PUSH_RESULT.json", push_record)
        print(json.dumps({**commit_record, "push_status": push_record["status"],
                          "push_exit_code": push.returncode}, sort_keys=True))
        return 0 if push.returncode == 0 else 2
    except (OSError, ValueError, RuntimeError, KeyError, TypeError) as exc:
        record = {
            "status": "STOPPED", "push_attempted": push_started,
            "commit": None if commit_record is None else commit_record["commit"],
            "reason": type(exc).__name__ + ": " + str(exc),
            "finished_utc": stamp(), "retried": False,
        }
        if not (ROOT / "PUSH_RESULT.json").exists():
            write_new(ROOT / "PUSH_RESULT.json", record)
        print(json.dumps(record, sort_keys=True), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

