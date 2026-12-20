#!/usr/bin/env python3
"""Crash child for the Module 4.6 Gate 6 Step 2 non-sealed counted run.

Derived from the Flight G practice child candidate_child.py (99cff8ab...e8ef), with the recorder
and verifier paths passed in by the driver instead of fixed to the practice copy, so the child
loads the active promoted recorder. Every kill targets os.getpid() (this child process only) with
SIGKILL. Kill points K1 to K12 are unchanged from the practice child.

usage:
  g6_crash_child.py kill <KILL_ID> <root> <recorder_path> <recorder_sha> <verifier_path> <verifier_sha>
  g6_crash_child.py recover <root> <0|1> <log_path> <recorder_path> <recorder_sha> <verifier_path> <verifier_sha>
"""
import hashlib
import importlib.util
import json
import os
import signal
import sys

sys.dont_write_bytecode = True

KEY_ID = "g6-counted-crash-key-1"
RECORDER_PATH = None
VERIFIER_PATH = None


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def load_recorder(rec_sha, ver_sha):
    if sha_file(RECORDER_PATH) != rec_sha:
        sys.stderr.write("STOP: recorder sha256 mismatch\n")
        sys.exit(2)
    if sha_file(VERIFIER_PATH) != ver_sha:
        sys.stderr.write("STOP: verifier sha256 mismatch\n")
        sys.exit(2)
    spec = importlib.util.spec_from_file_location("fr_recorder_ruleb_g6", RECORDER_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class FlushLog:
    def __init__(self):
        self.rows = []

    def __call__(self, row):
        self.rows.append(row)


def write_flush_log(path, mod, rows):
    with open(path, "xb") as f:
        for r in rows:
            f.write(mod.encode(r) + b"\n")


def sample_action(mod, case_id):
    inputs = {
        "who": "g6-counted-crash-agent",
        "operation": "write_file",
        "target_and_destination": "g6-counted-crash-target-" + case_id,
        "parameters": {"case": case_id},
        "tool_version": "g6-counted-tool-1",
        "policy_version": "g6-counted-policy-1",
    }
    fp = mod.fingerprint(inputs)
    td = hashlib.sha256(("g6-counted-crash-target-" + case_id).encode("ascii")).hexdigest()
    return "appr-crash-" + case_id, fp, td, "rule-g6-counted-crash-1"


def kill_self():
    os.kill(os.getpid(), signal.SIGKILL)


def prepare_torn_record(mod, root, case_id):
    fl = mod.Flusher(FlushLog())
    rec = mod.Recorder.create(root, VERIFIER_PATH, fl, key_id=KEY_ID)
    rec.start_session()
    aid, fp, td, rule = sample_action(mod, case_id)
    e = rec._build("INTENT", {"approval_state": "USED"}, approval_id=aid,
                   decider="gate", decision="ALLOW", fingerprint=fp, mark="INTENT",
                   policy_rule_id=rule, target_digest=td)
    raw = mod.line_bytes(e)
    partial = raw[:len(raw) // 2]
    fd = os.open(rec.main, os.O_WRONLY | os.O_APPEND)
    try:
        os.write(fd, partial)
        fl.flush_fd(fd, "file", "planted torn INTENT")
    finally:
        os.close(fd)


def run_kill_case(mod, kill_id, root):
    aid, fp, td, rule = sample_action(mod, kill_id)
    log = FlushLog()
    fl = mod.Flusher(log)

    if kill_id == "K1":
        rec = mod.Recorder.create(root, VERIFIER_PATH, fl, key_id=KEY_ID)
        rec.start_session()
        orig_w = mod._write_all_once

        def wrap_w(fd, data, label):
            if label.endswith(" INTENT"):
                kill_self()
            return orig_w(fd, data, label)

        mod._write_all_once = wrap_w
        rec.allow(aid, fp, td, rule)

    elif kill_id == "K2":
        rec = mod.Recorder.create(root, VERIFIER_PATH, fl, key_id=KEY_ID)
        rec.start_session()
        orig_w = mod._write_all_once

        def wrap_w(fd, data, label):
            if label.endswith(" INTENT"):
                os.write(fd, data[:len(data) // 2])
                kill_self()
            return orig_w(fd, data, label)

        mod._write_all_once = wrap_w
        rec.allow(aid, fp, td, rule)

    elif kill_id == "K3":
        rec = mod.Recorder.create(root, VERIFIER_PATH, fl, key_id=KEY_ID)
        rec.start_session()
        orig_f = fl.flush_fd

        def wrap_f(fd, target, label):
            if target == "file" and label.endswith(" INTENT"):
                kill_self()
            return orig_f(fd, target, label)

        fl.flush_fd = wrap_f
        rec.allow(aid, fp, td, rule)

    elif kill_id == "K4":
        rec = mod.Recorder.create(root, VERIFIER_PATH, fl, key_id=KEY_ID)
        rec.start_session()
        rec.allow(aid, fp, td, rule)
        kill_self()

    elif kill_id == "K5":
        rec = mod.Recorder.create(root, VERIFIER_PATH, fl, key_id=KEY_ID)
        rec.start_session()
        seq, _ = rec.allow(aid, fp, td, rule)
        orig_w = mod._write_all_once

        def wrap_w(fd, data, label):
            if label.endswith(" OUTCOME"):
                os.write(fd, data[:-1])
                kill_self()
            return orig_w(fd, data, label)

        mod._write_all_once = wrap_w
        rec.outcome(seq, aid, fp, "COMPLETED")

    elif kill_id == "K6":
        rec = mod.Recorder.create(root, VERIFIER_PATH, fl, key_id=KEY_ID)
        rec.start_session()
        seq, _ = rec.allow(aid, fp, td, rule)
        orig_f = fl.flush_fd

        def wrap_f(fd, target, label):
            if target == "file" and label.endswith(" OUTCOME"):
                kill_self()
            return orig_f(fd, target, label)

        fl.flush_fd = wrap_f
        rec.outcome(seq, aid, fp, "COMPLETED")

    elif kill_id == "K7":
        rec = mod.Recorder.create(root, VERIFIER_PATH, fl, key_id=KEY_ID)
        rec.start_session()
        orig_cd = mod.create_durable

        def wrap_cd(path, data, flusher, label):
            if label.startswith("witness "):
                kill_self()
            return orig_cd(path, data, flusher, label)

        mod.create_durable = wrap_cd
        rec.end_session()

    elif kill_id == "K8":
        prepare_torn_record(mod, root, kill_id)
        orig_m = mod.Recorder._marker

        def wrap_m(self, state, owed):
            if state == "OWED":
                kill_self()
            return orig_m(self, state, owed)

        mod.Recorder._marker = wrap_m
        mod.Recorder.open(root, VERIFIER_PATH, fl, key_id=KEY_ID)

    elif kill_id == "K9":
        prepare_torn_record(mod, root, kill_id)
        orig_ft = mod.os.ftruncate

        def wrap_ft(fd, length):
            kill_self()
            return orig_ft(fd, length)

        mod.os.ftruncate = wrap_ft
        mod.Recorder.open(root, VERIFIER_PATH, fl, key_id=KEY_ID)

    elif kill_id == "K10":
        prepare_torn_record(mod, root, kill_id)
        orig_ap = mod.Recorder._append

        def wrap_ap(self, entry_type, detail, **kw):
            if entry_type == "GAP":
                kill_self()
            return orig_ap(self, entry_type, detail, **kw)

        mod.Recorder._append = wrap_ap
        mod.Recorder.open(root, VERIFIER_PATH, fl, key_id=KEY_ID)

    elif kill_id == "K11":
        prepare_torn_record(mod, root, kill_id)
        orig_m = mod.Recorder._marker

        def wrap_m(self, state, owed):
            if state == "CLEARED":
                kill_self()
            return orig_m(self, state, owed)

        mod.Recorder._marker = wrap_m
        mod.Recorder.open(root, VERIFIER_PATH, fl, key_id=KEY_ID)

    elif kill_id == "K12":
        rec = mod.Recorder.create(root, VERIFIER_PATH, fl, key_id=KEY_ID)
        rec.start_session()
        orig_f = fl.flush_fd

        def wrap_f(fd, target, label):
            if target == "file" and label.endswith(" STOP"):
                raise OSError("planted flush failure on STOP")
            return orig_f(fd, target, label)

        fl.flush_fd = wrap_f
        try:
            rec.stop()
        except mod.RecorderHalt:
            pass
        kill_self()

    else:
        sys.stderr.write("unknown kill_id: %s\n" % kill_id)
        sys.exit(2)
    # Reaching here means the kill point was never hit: exit 0, which the driver reports as a stop.
    sys.stderr.write("kill point not reached: %s\n" % kill_id)
    return 0


def run_recover(mod, root, start_new_session, log_path):
    log = FlushLog()
    fl = mod.Flusher(log)
    info = {
        "flush_mode": fl.mode,
        "open_ok": False,
        "open_error": None,
        "session_start_ok": None,
        "session_start_error": None,
        "entries_after": [],
        "gap_causes": [],
        "marker_exists": False,
        "marker_lines": [],
        "side_files": [],
        "witness_files": [],
        "fullfsync_count": 0,
    }
    try:
        rec = mod.Recorder.open(root, VERIFIER_PATH, fl, key_id=KEY_ID)
        info["open_ok"] = True
        if start_new_session:
            try:
                rec.start_session()
                info["session_start_ok"] = True
            except Exception as exc:
                info["session_start_ok"] = False
                info["session_start_error"] = "%s: %s" % (type(exc).__name__, exc)
    except Exception as exc:
        info["open_ok"] = False
        info["open_error"] = "%s: %s" % (type(exc).__name__, exc)

    write_flush_log(log_path, mod, log.rows)
    info["fullfsync_count"] = sum(1 for r in log.rows if r.get("call") == "F_FULLFSYNC" and r.get("result") == "ok")

    main_path = os.path.join(root, "record", "record.jsonl")
    if os.path.isfile(main_path):
        raw = open(main_path, "rb").read()
        info["main_bytes"] = len(raw)
        info["main_ends_lf"] = raw.endswith(b"\n")
        for lb in raw.split(b"\n")[:-1]:
            if not lb:
                continue
            try:
                e = json.loads(lb.decode("ascii"))
                info["entries_after"].append("%d:%s" % (e.get("seq", 0), e.get("entry_type", "")))
                if e.get("entry_type") == "GAP":
                    info["gap_causes"].append(e.get("detail", {}).get("gap_cause"))
            except Exception:
                info["entries_after"].append("UNPARSEABLE")
    marker_path = os.path.join(root, "failpath", "gap-owed.log")
    if os.path.isfile(marker_path):
        info["marker_exists"] = True
        info["marker_lines"] = open(marker_path, "rb").read().decode("ascii", "replace").splitlines()
    side_dir = os.path.join(root, "side")
    if os.path.isdir(side_dir):
        info["side_files"] = sorted(os.listdir(side_dir))
    wit_dir = os.path.join(root, "witness")
    if os.path.isdir(wit_dir):
        info["witness_files"] = sorted(os.listdir(wit_dir))
    sys.stdout.write(json.dumps(info, sort_keys=True) + "\n")
    return 0


def main(argv):
    global RECORDER_PATH, VERIFIER_PATH
    if len(argv) < 2:
        sys.stderr.write(__doc__)
        return 2
    mode = argv[1]
    if mode == "kill" and len(argv) == 8:
        _, _, kill_id, root, RECORDER_PATH, rec_sha, VERIFIER_PATH, ver_sha = argv
        mod = load_recorder(rec_sha, ver_sha)
        return run_kill_case(mod, kill_id, root)
    if mode == "recover" and len(argv) == 9:
        _, _, root, flag, log_path, RECORDER_PATH, rec_sha, VERIFIER_PATH, ver_sha = argv
        mod = load_recorder(rec_sha, ver_sha)
        return run_recover(mod, root, flag == "1", log_path)
    sys.stderr.write("invalid args\n")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
