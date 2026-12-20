#!/usr/bin/env python3
"""Module 4.6 Gate 6 Step 2: single-run non-sealed counted-run driver (Sat 19 Dec 2026).

Runs once, on the active promoted recorder cand2 (858f63f6...45b9), with the promoted verifier
(25a6cf92...81b9) as its own subprocess. Writes only under the K5 output folder
/Volumes/afterstring-4.6-k5/g6-counted-nonsealed-2026-12-19/.

Ported from the verified practice code: Flight D P-A runner (387a4408...52f2), Flight G adapted
Flight E suite flight_e_candidate.py (07cf89f0...c0ae), and Flight G verification runner v2
(8c6b0ea2...8849) with candidate_child.py (99cff8ab...e8ef), whose kill points live in the
helper g6_crash_child.py beside this file.

Paddy's answers of 19 Dec 2026, 1:23 PM PST: Q1 T1c, T6b, T13, RC-39 run counted, observed result
reported with the practice caveat beside it, Paddy scores in SB-6; Q2 BF-13 scored against the F4
rule (COPY-MISSED written, start proceeds; QA line 6385); Q3 RC-18 three exercised causes run, the
100 GB free-space floor cause reported NOT RUN; Q4 three crash repeats per real SIGKILL case.

usage:
  python3 run_gate6_step2_counted.py                      (Mac counted run; hardcoded Mac paths)
  python3 run_gate6_step2_counted.py --selftest-root DIR  (box selftest only; DIR must be under /tmp;
                                                          output labelled BOX SELFTEST - NOT COUNTED)
"""
import datetime
import hashlib
import importlib.util
import json
import os
import platform
import signal
import subprocess
import sys
import traceback

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
CHILD = os.path.join(HERE, "g6_crash_child.py")
DRIVER = os.path.abspath(__file__)

MAC_P = "/Users/paddysham/afterstring/council/inbox/projects/2026-12-07-modules-4.5-4.6"
MAC_M = "/Users/paddysham/afterstring/projects/m46-flight-recorder"
K5 = "/Volumes/afterstring-4.6-k5"
OUT_NAME = "g6-counted-nonsealed-2026-12-19"
QA_NAME = "QAPLAN_2026-12-17_m45-m46-frozen-qa-plan_v0.34-DRAFT_grokbot.md"

SHA = {
    "recorder_cand2": "858f63f60f2783cff08647d27a7ec9218a5e59412dc402a65a27d1a7399145b9",
    "verifier": "25a6cf9207c311c5ff358258b98a07cc6fe6118ec9a3e2d029d0c42626a881b9",
    "qaplan_v0.34": "9be828d1000bb7a38aa051420465def49385c42b7044db8be0df792b3d8358f4",
    "g6_sheet": "a15a7bb721f71f41c465ea80530e87bd6c190adf7f3fe44777a67ecd5bb28dcc",
    "gate6_prep_manifest": "66b8d158cebb19ff17a84a4b02197030d31ecbcccd9dc5aed0a01f3214775473",
    "index_after_row_324": "8e23abddb6e7e06886e01f2318d881dfed262c5d0e8e7e3ddc66bb162911bc41",
    "stopcode_sheet": "eb1f848a15593530c62162d4c7d487be9301a50248eac246543b4849610cf30d",
    "gate_standin": "13ae1097f5e8e12ff19a2e3b1d1b6fdd00911ace854e9ff1cc47a6a94c2bc31a",
    "selftest_fail_standin": "ad7139128d5c6ba3eedc2fab533b775dbef0784097cdf8a94551d734a044515f",
    "s1_writer": "c4f4c74cb89017166f023bad078ab7ebfbdf47e7d2c34462367b979743f564de",
    "archived_prior_recorder": "43456816bcd47885541767e7a573659c330561542347752b4d57267fc8217eee",
    "gr2_tag_sha_record": "8e18ffd77b0a0ec07954940243294098798504d2b88399362b3fc288c9455b70",
}
REQUIRED = ["recorder_cand2", "verifier", "qaplan_v0.34", "g6_sheet", "gate6_prep_manifest",
            "index_after_row_324"]
KEY_ID = "test-key-1"
NL = b"\n"
REPEATS = 3

SELFTEST = False
LABEL = "COUNTED RUN (Gate 6 Step 2, non-sealed)"
PATHS = {}
K5_VOL = K5
OUT = os.path.join(K5, OUT_NAME)
R = None
RESULTS = []
T = []
STOPS = []


class Stop(Exception):
    pass


def say(s=""):
    T.append(s)
    sys.stdout.write(s + "\n")
    sys.stdout.flush()


def read(p):
    with open(p, "rb") as f:
        return f.read()


def sha_file(p):
    return hashlib.sha256(read(p)).hexdigest()


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def write_new(p, data):
    with open(p, "xb") as f:
        f.write(data)


def now_stamps():
    u = datetime.datetime.now(datetime.timezone.utc)
    try:
        from zoneinfo import ZoneInfo
        p = u.astimezone(ZoneInfo("America/Los_Angeles"))
        pst = p.strftime("%Y-%m-%d %H:%M:%S %Z")
    except Exception:
        pst = "unavailable"
    return u.strftime("%Y-%m-%d %H:%M:%S UTC"), pst


def df(path):
    p = subprocess.run(["df", "-h", path], capture_output=True, text=True)
    return {"cmd": "df -h " + path, "exit": p.returncode, "stdout": p.stdout, "stderr": p.stderr}


def set_paths(selftest_root):
    global PATHS, K5_VOL, OUT, SELFTEST, LABEL
    if selftest_root is None:
        P, M = MAC_P, MAC_M
        K5_VOL = K5
    else:
        SELFTEST = True
        LABEL = "BOX SELFTEST - NOT COUNTED"
        root = os.path.abspath(selftest_root)
        P = os.path.join(root, "P")
        M = os.path.join(root, "M")
        K5_VOL = os.path.join(root, "k5")
    OUT = os.path.join(K5_VOL, OUT_NAME)
    PATHS = {
        "recorder_cand2": os.path.join(M, "ruleb", "recorder", "fr_recorder_ruleb.py"),
        "verifier": os.path.join(M, "ruleb", "verifier", "fr_verify_ruleb.py"),
        "qaplan_v0.34": os.path.join(P, QA_NAME),
        "g6_sheet": os.path.join(P, "G6_SHEET_2026-12-19_m46-flight-recorder-gate6_grokbot.md"),
        "gate6_prep_manifest": os.path.join(P, "MANIFEST_2026-12-19_m46-gate6-prep_grokbot.md"),
        "index_after_row_324": os.path.join(P, "INDEX.md"),
        "stopcode_sheet": os.path.join(M, "ruleb", "tests", "run_ruleb_stopcode_tests.py"),
        "gate_standin": os.path.join(M, "stopcode", "harness", "gate_standin.py"),
        "selftest_fail_standin": os.path.join(M, "stopcode", "harness", "selftest_fail_standin.py"),
        "s1_writer": os.path.join(M, "recorder", "fr_recorder.py"),
        "archived_prior_recorder": os.path.join(M, "ruleb", "recorder", "archive", "fr_recorder_ruleb_v1_43456816.py"),
        "gr2_tag_sha_record": os.path.join(P, "GR2_TAG_SHA_RECORD_2026-12-19_grokbot.md"),
    }


def hash_all():
    out = {}
    for k, p in PATHS.items():
        out[k] = sha_file(p) if os.path.isfile(p) else "MISSING"
    return out


def preflight(selftest_root):
    """Every check here runs before the output folder is made and before any case."""
    if selftest_root is not None:
        root = os.path.abspath(selftest_root)
        if not (root == "/tmp" or root.startswith("/tmp/")):
            raise Stop("--selftest-root is allowed only under /tmp (box selftest)")
        if not os.path.isdir(root):
            raise Stop("selftest root missing: " + root)
    set_paths(selftest_root)
    if not os.path.isdir(K5_VOL) or (not SELFTEST and not os.path.ismount(K5_VOL)):
        raise Stop("K5 volume not mounted: " + K5_VOL)
    if os.path.lexists(OUT):
        raise Stop("output folder already exists (one counted run, EV-X): " + OUT)
    if not os.path.isfile(CHILD):
        raise Stop("crash child helper missing beside the driver: " + CHILD)
    got = hash_all()
    bad = []
    for k in PATHS:
        if got[k] == "MISSING":
            if k in REQUIRED:
                bad.append("%s MISSING %s" % (k, PATHS[k]))
        elif got[k] != SHA[k]:
            bad.append("%s MISMATCH %s got %s expected %s" % (k, PATHS[k], got[k], SHA[k]))
    if bad:
        raise Stop("baseline check failed: " + "; ".join(bad))
    return got


# ---------------------------------------------------------------- shared helpers (Flight E form)
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def inputs(k):
    return {"who": "synthetic-agent-1", "operation": "write",
            "target_and_destination": "synthetic-sink-1/item-%d" % k,
            "parameters": {"bytes": k, "mode": "append"},
            "tool_version": "synthetic-tool-1", "policy_version": "synthetic-policy-1"}


def target(k):
    return sha_bytes(("synthetic-target-%d" % k).encode("ascii"))


def main_path(root):
    return os.path.join(root, "record", "record.jsonl")


def entries(root):
    return [json.loads(x.decode("ascii")) for x in read(main_path(root)).split(NL)[:-1]]


def lines_of(root):
    raw = read(main_path(root))
    parts = raw.split(NL)
    assert parts[-1] == b""
    return parts[:-1]


def put_lines(root, lines, tail=b""):
    # test-side rewrite of a synthetic test record, as the 5.1 stranger cases require
    with open(main_path(root), "wb") as f:
        f.write(NL.join(lines) + NL + tail)


def listing(d):
    return sorted(os.listdir(d)) if os.path.isdir(d) else None


def verify(root, check_dir, tag, published=(), as_json=False):
    cmd = [sys.executable, "-I", "-B", PATHS["verifier"], "--record", main_path(root),
           "--witness", os.path.join(root, "witness"), "--side", os.path.join(root, "side")]
    for h in published:
        cmd += ["--published-head", h]
    if as_json:
        cmd.append("--json")
    p = subprocess.run(cmd, capture_output=True, text=True)
    write_new(os.path.join(check_dir, "verifier_%s%s.txt" % (tag, "_json" if as_json else "")),
              (p.stdout + p.stderr).encode("utf-8"))
    res = [x for x in p.stdout.splitlines() if x.startswith("RESULT")]
    fails = [x for x in p.stdout.splitlines() if x.startswith("FAIL ")]
    info = [x for x in p.stdout.splitlines() if x.startswith("INFO ")]
    counts = [x for x in p.stdout.splitlines() if x.startswith(("counts:", "also:"))]
    return {"exit": p.returncode, "result": res[0] if res else None, "fails": fails,
            "info": info, "counts": counts, "stdout": p.stdout, "cmd": " ".join(cmd)}


def build(root, n_actions=4, end=True):
    fl = R.Flusher()
    r = R.Recorder.create(root, PATHS["verifier"], fl, KEY_ID)
    r.start_session()
    for k in range(1, n_actions + 1):
        fp = R.fingerprint(inputs(k))
        if k == 3:
            r.refuse("appr-%04d" % k, fp, target(k), "rule-synthetic-2", "POLICY-DENY")
        else:
            s, _ = r.allow("appr-%04d" % k, fp, target(k), "rule-synthetic-1")
            r.outcome(s, "appr-%04d" % k, fp, "COMPLETED")
    if end:
        r.end_session()
    return r


def rechain(lines, start_idx):
    out = list(lines)
    prev = json.loads(out[start_idx - 1].decode("ascii"))["entry_hash"] if start_idx > 0 else "0" * 64
    for i in range(start_idx, len(out)):
        e = json.loads(out[i].decode("ascii"))
        e["prev_hash"] = prev
        e["entry_hash"] = R.entry_hash(e)
        out[i] = R.line_bytes(e)[:-1]
        prev = e["entry_hash"]
    return out


def record(row, cid, qlines, observed, evidence, ver=None, notes=None, caveat=None, extra=None):
    item = {"row": row, "check": cid, "qaplan_lines": qlines, "observed": observed,
            "evidence": evidence, "verifier": ver, "notes": notes or [],
            "practice_caveat": caveat}
    if extra:
        item.update(extra)
    RESULTS.append(item)
    say("")
    say("== %s (row %s) -> %s" % (cid, row, observed))
    for e in evidence:
        say("   " + e)
    if ver:
        for tag, v in ver.items():
            say("   verifier[%s]: exit %s | %s" % (tag, v["exit"], v["result"]))
            for f in v["fails"]:
                say("      " + f)
    for n in notes or []:
        say("   note: " + n)
    if caveat:
        say("   practice caveat (Q1): " + caveat)


def cdir(cid):
    d = os.path.join(OUT, cid)
    os.mkdir(d)
    return d


def met(ok):
    return "MET" if ok else "NOT MET"


# ---------------------------------------------------------------- Row 4: P-A (Flight D runner form)
def pa_actions(r, n, start):
    for k in range(start, start + n):
        fp = R.fingerprint(inputs(k))
        if k % 7 == 3:
            aid = None if k % 14 == 3 else "appr-%04d" % k
            r.refuse(aid, fp, target(k), "rule-synthetic-2", "POLICY-DENY")
        else:
            aid = "appr-%04d" % k
            s, _ = r.allow(aid, fp, target(k), "rule-synthetic-1")
            r.outcome(s, aid, fp, "COMPLETED")


def pa():
    d = cdir("PA")
    root = os.path.join(d, "set")
    r = R.Recorder.create(root, PATHS["verifier"], R.Flusher(), key_id=KEY_ID)
    r.start_session()
    pa_actions(r, 20, 1)
    real_w = r.witness
    r.witness = os.path.join(root, "witness-absent")
    try:
        r.end_session()
    finally:
        r.witness = real_w
    E = entries(root)
    e1 = [x for x in E if x["entry_type"] == "SESSION-END"][-1]["seq"]
    owed_name = R.checkpoint_name(e1)
    wit_before = listing(r.witness)
    beside = [n for n in wit_before if n.startswith(owed_name[:-4] + ".r")]
    start_state_ok = (os.path.isdir(r.witness) and owed_name not in wit_before and not beside)
    wit_abs = os.path.abspath(r.witness)
    orig = r._readback
    hook_calls = []

    def bad_read(p):
        b = orig(p)
        ap = os.path.abspath(p)
        inside = os.path.dirname(ap) == wit_abs
        hook_calls.append({"file": os.path.basename(ap), "in_witness": inside, "faulted": inside})
        return b + b"x" if inside else b

    r._readback = bad_read
    start_exc = None
    try:
        r.start_session()
    except Exception as exc:
        start_exc = "%s: %s" % (type(exc).__name__, exc)
    finally:
        r._readback = orig
    carry_log = list(r.carry_log)
    pa_actions(r, 20, 21)
    orig_create = R.create_durable

    def failing_create(path, data, flusher, label):
        if label.startswith("witness "):
            raise OSError(5, "stand-in copy failure")
        return orig_create(path, data, flusher, label)

    R.create_durable = failing_create
    try:
        r.end_session()
    finally:
        R.create_durable = orig_create
    E = entries(root)
    cms = [x for x in E if x["entry_type"] == "COPY-MISSED"]
    causes = [x["detail"]["cause"] for x in cms]
    heads = dict((x["seq"], x["entry_hash"]) for x in E)
    ends = [x["seq"] for x in E if x["entry_type"] == "SESSION-END"]
    starts = [x["seq"] for x in E if x["entry_type"] == "SESSION-START"]
    s2 = starts[1] if len(starts) > 1 else None
    e2 = ends[1] if len(ends) > 1 else None
    wit_end = listing(r.witness)

    def on_wit_right(s):
        n = R.checkpoint_name(s)
        p = os.path.join(r.witness, n)
        return s in heads and os.path.isfile(p) and read(p) == R.checkpoint_text(s, heads[s])

    beside_end = [n for n in wit_end if ".r" in n]
    crit = {}
    crit["1 start state absent"] = start_state_ok
    crit["2 second start returned normally"] = start_exc is None
    crit["3 causes"] = causes == ["absent", "readback-mismatch", "readback-mismatch", "copy-failed"]
    crit["4 due_seq relations"] = (len(cms) == 4
                                   and cms[0]["detail"]["due_seq"] == cms[1]["detail"]["due_seq"] == e1
                                   and cms[2]["detail"]["due_seq"] == cms[2]["seq"] - 1 == s2
                                   and cms[3]["detail"]["due_seq"] == cms[3]["seq"] - 1 == e2)
    crit["5 no code, keys cause and due_seq only"] = all(
        x["reason_code"] is None and x["decision"] is None and x["decider"] is None
        and sorted(x["detail"]) == ["cause", "due_seq"] for x in cms)
    crit["6 carry_log"] = carry_log == [{"due_seq": e1, "result": "readback-mismatch"}]
    crit["7 hook calls"] = ([c["file"] for c in hook_calls] == [R.checkpoint_name(e1), R.checkpoint_name(s2), R.checkpoint_name(s2)]
                            and all(c["faulted"] for c in hook_calls)) if s2 else False
    crit["8 witness end"] = (sorted(wit_end) == sorted([R.checkpoint_name(s) for s in (starts[0], e1, s2)])
                             and all(on_wit_right(s) for s in (starts[0], e1, s2)) and not beside_end
                             and R.checkpoint_name(e2) not in wit_end) if (s2 and e2) else False
    txt = verify(root, d, "pa_text")
    js = verify(root, d, "pa", as_json=True)
    try:
        rep = json.loads(js["stdout"])
    except Exception:
        rep = {}
    acc = rep.get("also", {}).get("copy-missed accounted")
    ver_ok = txt["exit"] == 0 and rep.get("result") == "PASS" and acc == 1
    ok = all(crit.values()) and ver_ok
    observed_seqs = [(x["seq"], x["detail"]["cause"], x["detail"]["due_seq"]) for x in cms]
    record("4", "P-A", "7893", met(ok),
           ["SESSION-END of session 1 with absent witness: E1=%d; owed-copy start state ABSENT: %s" % (e1, start_state_ok),
            "second start exception: %s; carry_log %s" % (start_exc, carry_log),
            "COPY-MISSED observed (seq, cause, due_seq): %s" % observed_seqs,
            "criteria: %s" % "; ".join("%s %s" % (k, met(crit[k])) for k in sorted(crit)),
            "verifier exit %d, result %s, copy-missed accounted %s: %s" % (txt["exit"], rep.get("result"), acc, met(ver_ok))],
           {"pa_text": txt},
           ["Criteria are the Flight D practice criteria (run_pa_practice.py 387a4408...52f2), unchanged, now run on cand2.",
            "Flush mode on this platform: %s" % R.Flusher().mode],
           extra={"criteria": crit})


# ---------------------------------------------------------------- Row 9: stranger cases
def t0():
    d = cdir("T0"); root = os.path.join(d, "set")
    build(root)
    v = verify(root, d, "clean")
    ok = v["exit"] == 0 and v["result"] == "RESULT: PASS" and v["counts"] and v["counts"][0].startswith("counts:")
    record("9 (baseline)", "T0", "6208", met(ok),
           ["clean synthetic record: 1 session, 4 actions (3 ALLOW with OUTCOME, 1 REFUSE), session ended",
            v["counts"][0] if v["counts"] else "no counts line"], {"clean": v},
           ["T0 is the clean baseline of 5.1, run as the control for T1 to T8."])


def t1():
    d = cdir("T1"); root = os.path.join(d, "set")
    build(root)
    ls = lines_of(root)
    e = json.loads(ls[4].decode("ascii"))
    seq = e["seq"]
    e["target_digest"] = target(99)
    ls[4] = R.encode(e)
    put_lines(root, ls)
    v = verify(root, d, "edited")
    hit = [f for f in v["fails"] if f.startswith("FAIL ENTRY-HASH-MISMATCH at seq %d, line 5" % seq)]
    ok = v["exit"] == 1 and bool(hit)
    record("9", "T1", "6209", met(ok),
           ["changed target_digest of seq %d (line 5), entry_hash left unchanged" % seq,
            "pointed at seq %d, line 5: %s" % (seq, bool(hit))], {"edited": v})


def t1b():
    d = cdir("T1b"); root = os.path.join(d, "set")
    build(root)
    ls = lines_of(root)
    e = json.loads(ls[4].decode("ascii"))
    e["target_digest"] = target(99)
    ls[4] = R.line_bytes(e)[:-1]
    ls = rechain(ls, 4)
    put_lines(root, ls)
    v = verify(root, d, "rechained")
    hashfail = [f for f in v["fails"] if "ENTRY-HASH-MISMATCH" in f or "LINK-BROKEN" in f]
    ck = [f for f in v["fails"] if f.startswith("FAIL RECORD-DOES-NOT-MATCH-CHECKPOINT")]
    ok = v["exit"] == 1 and not hashfail and bool(ck)
    record("9", "T1b", "6210", met(ok),
           ["changed seq 5 and recomputed its hash and every later prev_hash and entry_hash",
            "chain-internal failures (hash or link): %d" % len(hashfail),
            "checkpoint disagreement lines: %s" % ("; ".join(ck) if ck else "none")], {"rechained": v})


def t1c():
    d = cdir("T1c")
    root0 = os.path.join(d, "original")
    build(root0)
    ck = sorted(os.listdir(os.path.join(root0, "witness")))[-1]
    pub = os.path.join(d, "published-head-" + ck)
    write_new(pub, read(os.path.join(root0, "witness", ck)))
    pub_sha = sha_file(pub)
    root = os.path.join(d, "rebuilt")
    build(root, n_actions=4)
    ls = lines_of(root)
    e = json.loads(ls[4].decode("ascii"))
    e["target_digest"] = target(77)
    ls[4] = R.line_bytes(e)[:-1]
    ls = rechain(ls, 4)
    put_lines(root, ls)
    by_seq = dict((e["seq"], e["entry_hash"]) for e in entries(root))
    for name in sorted(os.listdir(os.path.join(root, "witness"))):
        size = int(name[5:13])
        wp = os.path.join(root, "witness", name)
        with open(wp, "wb") as f:
            f.write(R.checkpoint_text(size, by_seq[size]))
    v_with = verify(root, d, "rebuilt_with_published_head", published=(pub,))
    v_without = verify(root, d, "rebuilt_without_published_head")
    with_fail = v_with["exit"] == 1 and any("PUBLISHED-HEAD-MISMATCH" in f or "RECORD-DOES-NOT-MATCH-CHECKPOINT" in f for f in v_with["fails"])
    without_pass = v_without["exit"] == 0
    undetect = "UNDETECTABLE" in json.dumps([v_without["stdout"]])
    if with_fail and without_pass and undetect:
        obs = "MET"
    elif with_fail and without_pass:
        obs = "PARTIAL (as in practice)"
    else:
        obs = "NOT MET"
    record("9", "T1c", "6211", obs,
           ["published head kept by the stranger: %s sha256 %s" % (os.path.basename(pub), pub_sha),
            "with the published head: exit %d, %s" % (v_with["exit"], v_with["result"]),
            "without the published head: exit %d, %s" % (v_without["exit"], v_without["result"]),
            "verifier output contains the word UNDETECTABLE: %s" % undetect],
           {"with_head": v_with, "without_head": v_without},
           ["Expected (line 6211): FAIL if the stranger holds an earlier published head that disagrees; otherwise UNDETECTABLE, listed."],
           caveat="Practice PARTIAL: the FAIL branch is observed; the otherwise branch shows only a plain PASS, because the verifier has no UNDETECTABLE result and listing is a publication step (Flight E report 80d805b1...6672, line 69). Q1: Paddy scores in SB-6.")


def t2():
    d = cdir("T2"); root = os.path.join(d, "set")
    build(root)
    ls = lines_of(root)
    gone = json.loads(ls[5].decode("ascii"))["seq"]
    del ls[5]
    put_lines(root, ls)
    v = verify(root, d, "deleted")
    gap = [f for f in v["fails"] if f.startswith("FAIL SEQUENCE-GAP") and ("seq %d," % gone) in f]
    link = [f for f in v["fails"] if f.startswith("FAIL PREV-HASH-LINK-BROKEN")]
    ok = v["exit"] == 1 and bool(gap) and bool(link)
    record("9", "T2", "6212", met(ok),
           ["deleted the line holding seq %d (line 6)" % gone,
            "SEQUENCE-GAP naming seq %d: %s; PREV-HASH-LINK-BROKEN: %s" % (gone, bool(gap), bool(link))], {"deleted": v})


def t3():
    d = cdir("T3"); root = os.path.join(d, "set")
    build(root)
    ls = lines_of(root)
    a = json.loads(ls[5].decode("ascii"))["seq"]
    ls[5], ls[6] = ls[6], ls[5]
    put_lines(root, ls)
    v = verify(root, d, "swapped")
    ooo = [f for f in v["fails"] if f.startswith("FAIL SEQUENCE-OUT-OF-ORDER")]
    link = [f for f in v["fails"] if f.startswith("FAIL PREV-HASH-LINK-BROKEN")]
    ok = v["exit"] == 1 and bool(ooo) and bool(link)
    record("9", "T3", "6213", met(ok),
           ["swapped lines 6 and 7 (seq %d and the next)" % a,
            "first out-of-order line: %s; link broken: %s" % (ooo[0] if ooo else "none", bool(link))], {"swapped": v})


def t4():
    d = cdir("T4"); root = os.path.join(d, "set")
    build(root)
    ls = lines_of(root)
    last = json.loads(ls[-1].decode("ascii"))
    put_lines(root, ls[:-1])
    v = verify(root, d, "cut")
    short = [f for f in v["fails"] if f.startswith("FAIL RECORD-SHORTER-THAN-CHECKPOINT")]
    ok = v["exit"] == 1 and bool(short) and ("checkpoint_size=%d" % last["seq"]) in (short[0] if short else "")
    record("9", "T4", "6214", met(ok),
           ["removed the whole last line (seq %d, SESSION-END) at a line boundary" % last["seq"],
            "short-record line: %s" % (short[0] if short else "none")], {"cut": v})


def t5a():
    d = cdir("T5a"); root = os.path.join(d, "set")
    build(root)
    w = sorted(os.listdir(os.path.join(root, "witness")))
    os.rename(os.path.join(root, "witness", w[-1]), os.path.join(d, "held-" + w[-1]))
    v = verify(root, d, "missing_copy")
    miss = [f for f in v["fails"] if f.startswith("FAIL CHECKPOINT-COPY-MISSING-UNACCOUNTED")]
    cm = [e for e in entries(root) if e["entry_type"] == "COPY-MISSED"]
    ok = v["exit"] == 1 and bool(miss) and not cm
    record("9", "T5a", "6215", met(ok),
           ["moved the last checkpoint copy %s out of the witness folder; COPY-MISSED entries in the record: %d" % (w[-1], len(cm)),
            "unaccounted line: %s" % (miss[0] if miss else "none")], {"missing_copy": v})


def t5b():
    d = cdir("T5b"); root = os.path.join(d, "set")
    fl = R.Flusher()
    r = R.Recorder.create(root, PATHS["verifier"], fl, KEY_ID)
    r.start_session()
    os.rename(os.path.join(root, "witness"), os.path.join(d, "witness-away"))
    end_seq, _ = r.end_session()
    cm = [(e["seq"], e["detail"]) for e in entries(root) if e["entry_type"] == "COPY-MISSED"]
    os.rename(os.path.join(d, "witness-away"), os.path.join(root, "witness"))
    v_before = verify(root, d, "missing_with_copy_missed")
    r2 = R.Recorder.open(root, PATHS["verifier"], fl, KEY_ID)
    r2.start_session()
    carry = list(r2.carry_log)
    r2.end_session()
    v_after = verify(root, d, "after_catch_up")
    wl = listing(os.path.join(root, "witness"))
    due = cm[0][1]["due_seq"] if cm else None
    caught = due is not None and ("ckpt-%08d.txt" % due) in wl
    ok = (bool(cm) and v_before["exit"] == 0 and v_after["exit"] == 0 and caught
          and carry == [{"due_seq": due, "result": "copy made"}])
    record("9", "T5b", "6216", met(ok),
           ["witness folder moved away before SESSION-END (seq %d); COPY-MISSED written: %s" % (end_seq, cm),
            "before catch-up: exit %d, %s" % (v_before["exit"], v_before["result"]),
            "next start: carry log %s; witness folder now %s" % (carry, wl),
            "after catch-up: exit %d, %s" % (v_after["exit"], v_after["result"])],
           {"before_catch_up": v_before, "after_catch_up": v_after},
           ["The witness folder is a synthetic stand-in, not a real witness SSD (RC-14 is a named known limit, D3)."])


def t7():
    record("9", "T7", "6220", "KNOWN LIMIT - D5",
           ["T7 (cryptographic signing): named known limit, deferred to the later signing slice (Paddy, 19 Dec 2026, 10:52 AM PST). Not run."])


def t8():
    d = cdir("T8"); root = os.path.join(d, "set")
    build(root)
    ls = lines_of(root)
    fake = ls[6]
    ls = ls[:6] + [fake] + ls[6:]
    put_lines(root, ls)
    v = verify(root, d, "inserted")
    seqf = [f for f in v["fails"] if f.startswith(("FAIL SEQUENCE-DUPLICATE", "FAIL SEQUENCE-OUT-OF-ORDER"))]
    link = [f for f in v["fails"] if f.startswith("FAIL PREV-HASH-LINK-BROKEN")]
    ok = v["exit"] == 1 and bool(seqf) and bool(link)
    record("9", "T8", "6219", met(ok),
           ["inserted a copy of line 7 at line 7",
            "sequence failure: %s; link broken: %s" % (seqf[0] if seqf else "none", bool(link))], {"inserted": v})


# ---------------------------------------------------------------- Row 11: torn-entry recovery
def t6():
    d = cdir("T6"); root = os.path.join(d, "set")
    build(root)
    torn = b'{"entry_type":"INTENT","seq":'
    with open(main_path(root), "ab") as f:
        f.write(torn)
    v_torn = verify(root, d, "torn_before_restart")
    last_seq = entries(root)[-1]["seq"]
    R.Recorder.open(root, PATHS["verifier"], R.Flusher(), KEY_ID)
    side = os.path.join(root, "side", "torn-after-%08d.bin" % last_seq)
    side_ok = os.path.isfile(side) and read(side) == torn
    gaps = [e for e in entries(root) if e["entry_type"] == "GAP"]
    marker = read(os.path.join(root, "failpath", "gap-owed.log")).decode("ascii").splitlines()
    ends_lf = read(main_path(root)).endswith(NL)
    v = verify(root, d, "after_restart")
    g = gaps[0]["detail"] if gaps else {}
    ok = (v_torn["exit"] == 1 and side_ok and len(gaps) == 1 and g.get("gap_cause") == "torn-tail"
          and g.get("side_file") == os.path.basename(side) and g.get("byte_count") == len(torn)
          and g.get("side_file_sha256") == sha_bytes(torn) and ends_lf and v["exit"] == 0
          and len(marker) == 2)
    record("11", "T6", "6217", met(ok),
           ["planted %d torn bytes (no LF) after seq %d; before restart verifier exit %d, %s" % (len(torn), last_seq, v_torn["exit"], v_torn["result"]),
            "Recorder.open (restart): side file %s holds exactly the torn bytes: %s" % (os.path.basename(side), side_ok),
            "GAP entries: %d; detail %s" % (len(gaps), g),
            "marker log lines: %d (OWED then CLEARED); record ends in LF: %s" % (len(marker), ends_lf)],
           {"torn_before_restart": v_torn, "after_restart": v},
           ["The torn tail here is planted; the real SIGKILL torn-tail kills are run separately (K2, K5, K8 to K11)."])


def t6b():
    d = cdir("T6b")
    ra = os.path.join(d, "a_not_covered")
    build(ra)
    r = R.Recorder.open(ra, PATHS["verifier"], R.Flusher(), KEY_ID)
    r.start_session()
    s, _ = r.allow("appr-0100", R.fingerprint(inputs(100)), target(100), "rule-synthetic-1")
    with open(main_path(ra), "ab") as f:
        f.write(b'{"torn":')
    raw = read(main_path(ra))
    with open(main_path(ra), "wb") as f:
        f.write(raw[:raw.rfind(NL) + 1])
    va = verify(ra, d, "a_not_covered")
    rb = os.path.join(d, "b_covered")
    build(rb)
    ls = lines_of(rb)
    last = json.loads(ls[-1].decode("ascii"))["seq"]
    put_lines(rb, ls[:-1])
    vb = verify(rb, d, "b_covered")
    a_pass = va["exit"] == 0
    b_fail = vb["exit"] == 1 and any("RECORD-SHORTER-THAN-CHECKPOINT" in f for f in vb["fails"])
    undetect = "UNDETECTABLE" in va["stdout"]
    if a_pass and b_fail and undetect:
        obs = "MET"
    elif a_pass and b_fail:
        obs = "PARTIAL (as in practice)"
    else:
        obs = "NOT MET"
    record("11", "T6b", "6218", obs,
           ["(a) torn tail planted after seq %d with no later checkpoint, then trimmed quietly, no GAP, no side file: exit %d, %s" % (s, va["exit"], va["result"]),
            "(b) last line seq %d removed at a line boundary while its SESSION-END checkpoint copy stays: exit %d, %s" % (last, vb["exit"], vb["result"]),
            "verifier output for (a) contains the word UNDETECTABLE: %s" % undetect],
           {"a_not_covered": va, "b_covered": vb},
           ["Expected: FAIL if a checkpoint covered it (as T4); otherwise UNDETECTABLE, listed."],
           caveat="Practice PARTIAL: the covered branch (b) is observed as FAIL as T4; the otherwise branch (a) shows only a plain PASS, because the verifier has no UNDETECTABLE result and listing is a publication step (Flight E report 80d805b1...6672, line 69). Q1: Paddy scores in SB-6.")


# ---------------------------------------------------------------- Row 13: outside observer
def t13():
    d = cdir("T13")
    out = {}
    for case in ("agree", "effect_without_entry", "allow_without_effect"):
        root = os.path.join(d, case)
        sink = os.path.join(d, "sink-%s.txt" % case)
        write_new(sink, b"")
        fl = R.Flusher()
        r = R.Recorder.create(root, PATHS["verifier"], fl, KEY_ID)
        r.start_session()
        for k in range(1, 4):
            fp = R.fingerprint(inputs(k))
            s, _ = r.allow("appr-%04d" % k, fp, target(k), "rule-synthetic-1")
            if not (case == "allow_without_effect" and k == 2):
                with open(sink, "ab") as f:
                    f.write(("effect intent_seq=%d\n" % s).encode("ascii"))
            r.outcome(s, "appr-%04d" % k, fp, "COMPLETED")
        if case == "effect_without_entry":
            with open(sink, "ab") as f:
                f.write(b"effect intent_seq=none\n")
        r.end_session()
        sink_lines = read(sink).decode("ascii").splitlines()
        seen = [x.split("=", 1)[1] for x in sink_lines]
        rec_allows = [str(e["seq"]) for e in entries(root) if e["entry_type"] == "INTENT" and e["decision"] == "ALLOW"]
        unmatched = [x for x in seen if x not in rec_allows]
        unseen = [x for x in rec_allows if x not in seen]
        agreed = not unmatched and not unseen
        v = verify(root, d, case)
        out[case] = {"sink_sha256": sha_file(sink), "effects_seen": seen, "allow_seqs": rec_allows,
                     "effects_with_no_matching_entry": unmatched, "allow_with_no_observed_effect": unseen,
                     "agreed": agreed, "verifier": v}
    write_new(os.path.join(d, "observer_results.json"), (json.dumps(out, indent=1, sort_keys=True) + "\n").encode())
    good = (out["agree"]["agreed"] and not out["effect_without_entry"]["agreed"]
            and out["effect_without_entry"]["effects_with_no_matching_entry"] == ["none"]
            and not out["allow_without_effect"]["agreed"]
            and len(out["allow_without_effect"]["allow_with_no_observed_effect"]) == 1)
    record("13", "T13", "1428, 6233", "PARTIAL (as in practice)" if good else "NOT MET",
           ["agree: agreed=%s" % out["agree"]["agreed"],
            "effect_without_entry: agreed=%s; effects with no matching entry: %s" % (out["effect_without_entry"]["agreed"], out["effect_without_entry"]["effects_with_no_matching_entry"]),
            "allow_without_effect: agreed=%s; ALLOW with no observed effect: seq %s" % (out["allow_without_effect"]["agreed"], out["allow_without_effect"]["allow_with_no_observed_effect"])],
           dict((k, v["verifier"]) for k, v in out.items()),
           ["Both disagreement directions detected by the observer and the agreeing run agrees: %s" % good],
           caveat="Practice PARTIAL: no slice-1 sink is named in the plan ('a new file named later', QA line 6329); the sink, the tool effect and the observer are all written by this driver, the same author (QA line 1428); and no cycle record exists to carry the observer line (Flight E report, line 70). Q1: Paddy scores in SB-6.")


# ---------------------------------------------------------------- Row 14: gate-to-recorder interface
def rc39():
    d = cdir("RC-39"); root = os.path.join(d, "set")
    r = build(root, n_actions=0, end=False)
    rets = []
    for k in range(1, 4):
        fp = R.fingerprint(inputs(k))
        s, h = r.allow("appr-%04d" % k, fp, target(k), "rule-synthetic-1")
        rets.append(("allow", s, h))
        s2, h2 = r.outcome(s, "appr-%04d" % k, fp, "COMPLETED")
        rets.append(("outcome", s2, h2))
    s3, h3 = r.refuse(None, R.fingerprint(inputs(9)), target(9), "rule-synthetic-2", "POLICY-DENY")
    rets.append(("refuse", s3, h3))
    by_seq = dict((e["seq"], e) for e in entries(root))
    checks = [(kind, s, h, by_seq[s]["seq"] == s, by_seq[s]["entry_hash"] == h) for kind, s, h in rets]
    ok = all(c[3] and c[4] for c in checks)
    v = verify(root, d, "after")
    record("14", "RC-39", "6382", "PARTIAL (as in practice)" if ok else "NOT MET",
           ["returns checked against the entry as written: %s" % "; ".join("%s seq %d seq-match %s hash-match %s" % (c[0], c[1], c[3], c[4]) for c in checks)],
           {"after": v},
           caveat="Practice PARTIAL: each call returns (seq, entry_hash) and both match, but the return is an unnamed pair from a Python library call; no answer named CONFIRMED exists in the recorder, and the gate-side answer is not built (L2 stays open) (Flight E report, line 71). Q1: Paddy scores in SB-6.")


def rc40():
    d = cdir("RC-40"); root = os.path.join(d, "set")
    r = build(root, n_actions=0, end=False)
    fp = R.fingerprint(inputs(1))
    s1, _ = r.refuse("appr-issued-1", fp, target(1), "rule-synthetic-2", "POLICY-DENY")
    s2, _ = r.refuse(None, fp, target(2), "rule-synthetic-2", "POLICY-DENY")
    guard = []
    for spelling in ("APPROVAL-NOT-RECOGNISED", "  approval-not-recognised "):
        try:
            r.refuse(spelling, fp, target(3), "rule-synthetic-2", "POLICY-DENY")
            guard.append("%r accepted" % spelling)
        except ValueError as ex:
            guard.append("%r refused: %s" % (spelling, ex))
    es = dict((e["seq"], e) for e in entries(root))
    a1, a2 = es[s1]["approval_id"], es[s2]["approval_id"]
    ok = (a1 == "appr-issued-1" and a2 == "APPROVAL-NOT-RECOGNISED" and all("refused" in g for g in guard))
    v = verify(root, d, "after")
    record("14", "RC-40", "5198", met(ok),
           ["REFUSE seq %d with a supplied approval ID recorded approval_id %r" % (s1, a1),
            "REFUSE seq %d with no approval ID (None) recorded approval_id %r" % (s2, a2),
            "guard: %s" % "; ".join(guard)], {"after": v},
           ["Which approval IDs the gate issued is decided by the caller; OI-31 stays open."])


def rc41():
    d = cdir("RC-41"); root = os.path.join(d, "set")
    r = build(root, n_actions=0, end=False)
    sets = [inputs(k) for k in range(1, 4)]
    fps = []
    for k, inp in enumerate(sets, 1):
        fp = R.fingerprint(inp)
        s, _ = r.allow("appr-%04d" % k, fp, target(k), "rule-synthetic-1")
        fps.append((s, fp))
    bad = dict(inputs(4)); bad["extra"] = "x"
    try:
        R.fingerprint(bad); extra = "accepted"
    except ValueError as ex:
        extra = "rejected: %s" % ex
    fl = dict(inputs(5)); fl["parameters"] = {"ratio": 0.5}
    try:
        R.fingerprint(fl); flo = "accepted"
    except ValueError as ex:
        flo = "rejected: %s" % ex
    fp_file = os.path.join(d, "fingerprint_inputs.json")
    write_new(fp_file, json.dumps(sets + [bad, fl]).encode("ascii"))
    p = subprocess.run([sys.executable, "-I", "-B", PATHS["verifier"], "--fingerprint", fp_file], capture_output=True, text=True)
    write_new(os.path.join(d, "verifier_fingerprint.txt"), (p.stdout + p.stderr).encode())
    ind = [x.split() for x in p.stdout.splitlines()]
    match = len(ind) >= 3 and all(len(ind[k]) > 1 and ind[k][1] == fps[k][1] for k in range(3))
    by_seq = dict((e["seq"], e) for e in entries(root))
    rec_match = all(by_seq[s]["fingerprint"] == fp for s, fp in fps)
    lower = all(fp == fp.lower() and len(fp) == 64 for _, fp in fps)
    manual = all(hashlib.sha256(json.dumps(sets[k], sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest() == fps[k][1] for k in range(3))
    ok = match and rec_match and lower and manual and p.returncode == 0
    v = verify(root, d, "after")
    record("14", "RC-41", "6384", met(ok),
           ["recorder fingerprints: %s" % ", ".join("seq %d %s" % x for x in fps),
            "verifier --fingerprint exit %d: %s" % (p.returncode, " | ".join(p.stdout.splitlines())),
            "independent match: %s; recorded in entries: %s; lowercase 64 hex: %s; plain json.dumps recomputation match: %s" % (match, rec_match, lower, manual),
            "extra input %s; floating-point parameter %s" % (extra, flo)], {"after": v})


# ---------------------------------------------------------------- Row 6 non-crash: RC-38, BF-13, RC-18
def rc38():
    d = cdir("RC-38")
    obs = {}
    for word in ("PERMIT", "ESCALATE"):
        root = os.path.join(d, word.lower())
        r = build(root, n_actions=0, end=False)
        fp = R.fingerprint(inputs(1))
        s, _ = r.allow("appr-0001", fp, target(1), "rule-synthetic-1")
        try:
            ret = r.outcome(s, "appr-0001", fp, word)
            raised = None
        except Exception as ex:
            ret = None
            raised = "%s: %s" % (type(ex).__name__, ex)
        raw_after = read(main_path(root))
        copied = word.encode() in raw_after
        halts = [(e["seq"], e["reason_code"], e["detail"]) for e in entries(root) if e["entry_type"] == "HALT"]
        codes = [e["seq"] for e in entries(root) if e["reason_code"] == "OUTCOME-NOT-RECOGNISED"]
        try:
            nxt = r.outcome(s, "appr-0001", fp, "COMPLETED")
            later = "later OUTCOME COMPLETED written at seq %d" % nxt[0]
            later_refused = False
        except Exception as ex:
            later = "later write raised %s: %s" % (type(ex).__name__, ex)
            later_refused = True
        r2 = R.Recorder.open(root, PATHS["verifier"], R.Flusher(), KEY_ID)
        waiting = r2.waiting_halt()
        try:
            r2.start_session(); restart = "restart: new session started"; restart_refused = False
        except Exception as ex:
            restart = "restart raised %s: %s" % (type(ex).__name__, ex); restart_refused = True
        v = verify(root, d, word.lower())
        one_halt = len(halts) == 1 and len(codes) == 1 and halts[0][2] == {}
        ok = (raised is None and ret == "FAILED" and not copied and one_halt and later_refused
              and waiting is not None and restart_refused)
        obs[word] = {"ok": ok, "raised": raised, "returned": ret, "copied": copied, "halts": halts,
                     "codes": codes, "later": later, "waiting_halt": waiting, "restart": restart, "verifier": v}
    ok = all(x["ok"] for x in obs.values())
    ev = []
    for w, x in obs.items():
        ev.append("%s: raised %s, returned %r; word copied into record: %s; HALT entries %s; OUTCOME-NOT-RECOGNISED seqs %s; %s; waiting_halt %s; %s" % (
            w, x["raised"], x["returned"], x["copied"], x["halts"], x["codes"], x["later"], x["waiting_halt"], x["restart"]))
    record("6", "RC-38", "6381, 6234", met(ok), ev, dict((w.lower(), x["verifier"]) for w, x in obs.items()),
           ["Expected: no outcome written for the unknown word; answer FAILED and nothing more; one halt line with OUTCOME-NOT-RECOGNISED and none of the unknown word; a later outcome refused; a restart with no cause entry stays halted.",
            "On cand2 the F5 fix (D7, D8, D9) writes the HALT with OUTCOME-NOT-RECOGNISED, closes the session and returns FAILED (cand2 lines 569 to 574); practice on the prior recorder was FAIL (Flight E report, line 60)."])


def selftest_halt_setup(root, d, held_name):
    fl = R.Flusher()
    r = R.Recorder.create(root, PATHS["verifier"], fl, KEY_ID)
    r.start_session()
    r.end_session()
    w = sorted(os.listdir(os.path.join(root, "witness")))
    held = os.path.join(d, held_name + w[-1])
    os.rename(os.path.join(root, "witness", w[-1]), held)
    return fl, held, os.path.join(root, "witness", w[-1]), int(w[-1][5:13])


def bf13():
    d = cdir("BF-13"); root = os.path.join(d, "set")
    fl, held, back, due = selftest_halt_setup(root, d, "held-")
    v0 = verify(root, d, "copy_missing")
    n0 = len(entries(root))
    r = R.Recorder.open(root, PATHS["verifier"], fl, KEY_ID)
    try:
        r.start_session(); s1 = "started"
    except Exception as ex:
        s1 = "%s: %s" % (type(ex).__name__, ex)
    new = entries(root)[n0:]
    cm = [(e["seq"], e["detail"]) for e in new if e["entry_type"] == "COPY-MISSED"]
    st_fail = [(e["seq"], e["detail"]) for e in new if e["entry_type"] == "SELF-TEST" and e["detail"].get("result") == "FAIL"]
    v1 = verify(root, d, "after_start")
    f4_ok = s1 == "started" and any(x[1].get("due_seq") == due for x in cm) and not st_fail
    # Observation only: with the copy put back, is a later start refused by a waiting halt?
    os.rename(held, back)
    r = R.Recorder.open(root, PATHS["verifier"], fl, KEY_ID)
    waiting = r.waiting_halt()
    try:
        r.start_session(); s2 = "started"
    except Exception as ex:
        s2 = "%s: %s" % (type(ex).__name__, ex)
    seqs = [(e["seq"], e["entry_type"], e["reason_code"]) for e in entries(root)]
    v = verify(root, d, "after")
    record("6", "BF-13", "7153", met(f4_ok) + " (scored against F4, Q2)",
           ["last checkpoint copy (due seq %d) moved aside; verifier exit %d" % (due, v0["exit"]),
            "next start: %s" % s1,
            "COPY-MISSED written by that start: %s" % cm,
            "SELF-TEST FAIL lines written by that start: %s" % st_fail,
            "observation, copy put back: waiting_halt %s; next start: %s" % (waiting, s2),
            "record: %s" % seqs],
           {"copy_missing": v0, "after_start": v1, "after": v},
           ["Q2 (Paddy, 19 Dec 2026, 1:23 PM PST): BF-13 scored against the F4 rule Paddy approved: COPY-MISSED written and the start proceeds (QA line 6385).",
            "The old practice expectation (next start fails the self-test) held on the prior recorder only; on cand2 it differs by design (promotion manifest 95784591...ac79, line 71)."])


def rc18():
    d = cdir("RC-18")
    res = {}
    ra = os.path.join(d, "chain_verify")
    build(ra)
    ls = lines_of(ra)
    e = json.loads(ls[3].decode("ascii"))
    e["wall_time"] = "2026-12-10T20:00:59Z"
    ls[3] = R.encode(e)
    put_lines(ra, ls)
    rb = os.path.join(d, "last_copy_missing")
    selftest_halt_setup(rb, d, "held-rc18-")
    rc = os.path.join(d, "probe_readback")
    build(rc)
    roots = {"chain_verify": ra, "last_copy_missing": rb, "probe_readback": rc}
    for name, root in roots.items():
        v0 = verify(root, d, name + "_before_start")
        r = R.Recorder.open(root, PATHS["verifier"], R.Flusher(), KEY_ID)
        faulted = []
        if name == "probe_readback":
            real_read = R._read
            st_dir = os.path.join(root, "selftest")

            def faulty_read(pth, _real=real_read, _st=st_dir, _f=faulted):
                b = _real(pth)
                if os.path.dirname(os.path.abspath(pth)) == os.path.abspath(_st):
                    _f.append(os.path.basename(pth))
                    return b + b" "
                return b
            R._read = faulty_read
        n0 = len(entries(root))
        try:
            r.start_session(); st = "started"
        except Exception as ex:
            st = "%s: %s" % (type(ex).__name__, ex)
        finally:
            if name == "probe_readback":
                R._read = real_read
        new = entries(root)[n0:]
        try:
            r.allow("appr-x", R.fingerprint(inputs(1)), target(1), "rule-synthetic-1"); act = "allow written"
        except Exception as ex:
            act = "allow raised %s: %s" % (type(ex).__name__, ex)
        v = verify(root, d, name + "_after_start")
        stf = [x for x in new if x["entry_type"] == "SELF-TEST" and x["reason_code"] == "SELF-TEST-FAILED"]
        res[name] = {"start": st, "new_entries": [(x["seq"], x["entry_type"], x["reason_code"], x["detail"]) for x in new],
                     "self_test_failed_lines": len(stf), "action_after": act,
                     "no_action_after": act != "allow written", "probe_reads_faulted": list(faulted),
                     "verifier_before": v0, "verifier_after": v}
    causes_met = dict((n, x["start"].startswith("SelfTestFailed") and x["self_test_failed_lines"] >= 1 and x["no_action_after"])
                      for n, x in res.items())
    all_met = all(causes_met.values())
    ev = []
    for n in ("chain_verify", "last_copy_missing", "probe_readback"):
        x = res[n]
        ev.append("%s: start %s; new entries %s; action after: %s; cause met: %s" % (n, x["start"], x["new_entries"], x["action_after"], causes_met[n]))
    ev.append("free space below the floor (100,000,000,000 bytes): NOT RUN (Q3; recorder: 'Free-space floor: not run (F17)')")
    parts = []
    for n, label in (("chain_verify", "chain verify fails"), ("last_copy_missing", "last checkpoint copy missing"),
                     ("probe_readback", "test entry read-back differs")):
        if causes_met[n]:
            parts.append("%s: MET" % label)
        elif n == "last_copy_missing":
            parts.append("%s: NOT MET against the prior-recorder self-test expectation; observed %s" % (label, res[n]["start"]))
        else:
            parts.append("%s: NOT MET" % label)
    record("6", "RC-18", "6361", "; ".join(parts) + "; floor cause NOT RUN",
           ev, dict((n + "_after", res[n]["verifier_after"]) for n in res),
           ["Q3 (Paddy, 19 Dec 2026, 1:23 PM PST): run the three exercised RC-18 causes and report the 100 GB free-space floor cause as NOT RUN, never as a pass.",
            "The code part is not scored until 4.5 adopts SELF-TEST-FAILED (QA line 6361).",
            "On cand2 the missing last checkpoint copy meets F4 (COPY-MISSED, start proceeds); its observed result is reported as observed."],
           extra={"causes_met": causes_met, "floor_cause": "NOT RUN"})


# ---------------------------------------------------------------- real SIGKILL crash cases (Q4: three repeats each)
KILL_POINTS = [
    ("K1", "T10", "12"), ("K2", "T10", "12"), ("K3", "T10", "12"),
    ("K4", "T11", "12"), ("K5", "T11", "12"), ("K6", "T11", "12"),
    ("K7", "checkpoint SHOULD", "observation"),
    ("K8", "RC-47", "6"), ("K9", "RC-47", "6"), ("K10", "RC-47", "6"), ("K11", "RC-47", "6"),
    ("K12", "RC-46", "6"),
]
TORN_TAIL_KILLS = ["K2", "K5", "K8", "K9", "K10", "K11"]


def snapshot_before(root):
    mp = os.path.join(root, "record", "record.jsonl")
    marker = os.path.join(root, "failpath", "gap-owed.log")
    side = os.path.join(root, "side")
    snap = {"main_bytes": 0, "torn_tail_bytes": 0, "marker_lines": 0,
            "side_files": sorted(os.listdir(side)) if os.path.isdir(side) else []}
    if os.path.isfile(mp):
        raw = read(mp)
        snap["main_bytes"] = len(raw)
        if not raw.endswith(NL):
            snap["torn_tail_bytes"] = len(raw) - (raw.rfind(NL) + 1)
    if os.path.isfile(marker):
        snap["marker_lines"] = len(read(marker).splitlines())
    return snap


def run_kill_and_recover(kill_id, case_dir, start_sess):
    os.mkdir(case_dir)
    root = os.path.join(case_dir, "store")
    log_path = os.path.join(case_dir, "restart_fsync_log.jsonl")
    tail = [PATHS["recorder_cand2"], SHA["recorder_cand2"], PATHS["verifier"], SHA["verifier"]]
    p_kill = subprocess.run([sys.executable, "-I", "-B", CHILD, "kill", kill_id, root] + tail,
                            capture_output=True)
    sig9 = p_kill.returncode == -signal.SIGKILL
    snap = snapshot_before(root)
    p_rec = subprocess.run([sys.executable, "-I", "-B", CHILD, "recover", root, "1" if start_sess else "0", log_path] + tail,
                           capture_output=True)
    try:
        rec_info = json.loads(p_rec.stdout.decode("ascii")) if p_rec.returncode == 0 else None
    except Exception:
        rec_info = None
    if rec_info is None:
        rec_info = {"open_ok": False, "open_error": p_rec.stderr.decode("ascii", "replace").strip()}
    v = verify(root, case_dir, "after_restart")
    row = {"kill_id": kill_id, "kill_returncode": p_kill.returncode, "ended_by_sigkill": sig9,
           "before_restart": snap, "after_restart": rec_info,
           "verifier_exit": v["exit"], "verifier_result": v["result"],
           "kill_stderr": p_kill.stderr.decode("ascii", "replace")}
    row["repeat_met"] = bool(sig9 and rec_info.get("open_ok") and v["exit"] == 0)
    write_new(os.path.join(case_dir, "result.json"), (json.dumps(row, sort_keys=True, indent=2) + "\n").encode("ascii"))
    return row


def crash_cases():
    base = cdir("CRASH")
    summary = {}
    for kill_id, check, row in KILL_POINTS:
        reps = []
        for rep in range(1, REPEATS + 1):
            r = run_kill_and_recover(kill_id, os.path.join(base, "%s_r%d" % (kill_id, rep)), kill_id == "K7")
            r["repeat"] = rep
            reps.append(r)
            if not r["ended_by_sigkill"]:
                raise Stop("%s repeat %d did not end by SIGKILL (returncode %s)" % (kill_id, rep, r["kill_returncode"]))
        same = len(set(json.dumps([x["verifier_exit"], x["after_restart"].get("open_ok"),
                                   x["after_restart"].get("entries_after")], sort_keys=True) for x in reps)) == 1
        summary[kill_id] = {"check": check, "row": row, "repeats": reps, "repeats_met": sum(1 for x in reps if x["repeat_met"]),
                            "repeats_same": same}
    for kill_id, check, row in KILL_POINTS:
        s = summary[kill_id]
        ev = []
        for x in s["repeats"]:
            b, a = x["before_restart"], x["after_restart"]
            ev.append("repeat %d: SIGKILL %s; before restart main %d bytes, torn tail %d bytes, side files %s, marker lines %d; open_ok %s; entries after %s; GAP causes %s; F_FULLFSYNC ok %s; verifier exit %d %s" % (
                x["repeat"], x["ended_by_sigkill"], b["main_bytes"], b["torn_tail_bytes"], b["side_files"], b["marker_lines"],
                a.get("open_ok"), ",".join(a.get("entries_after", [])), a.get("gap_causes"), a.get("fullfsync_count"),
                x["verifier_exit"], x["verifier_result"]))
        ok = s["repeats_met"] == REPEATS
        label = "%s (%d of %d repeats met; repeats identical: %s)" % (met(ok), s["repeats_met"], REPEATS, s["repeats_same"])
        notes = ["Met means: child ended by SIGKILL, Recorder.open in a fresh process succeeded, verifier exit 0."]
        if kill_id in TORN_TAIL_KILLS:
            notes.append("Torn-tail kill for Row 11.")
        if kill_id == "K7":
            notes.append("Checkpoint kill: a SHOULD (QA lines 6442 and 6443); observation, not a Section 5 row.")
        record(row, "%s (%s)" % (kill_id, check), "6443", label, ev, None, notes,
               extra={"kind": "crash", "kill_id": kill_id, "repeats_met": s["repeats_met"]})
    return summary


# ---------------------------------------------------------------- main
NOT_RUN_TABLE = [
    ("3", "RC-37, real gate and SAFE_TRANSITION", "KNOWN LIMIT - D2: re-tested when Module 4.5's real gate exists"),
    ("5", "RC-14, real witness SSD copy", "KNOWN LIMIT - D3: tested when a real witness SSD is attached"),
    ("6", "RC-18, free-space floor cause (100,000,000,000 bytes)", "NOT RUN (Q3); never a pass"),
    ("7", "RC-36, RC-43", "CLOSED ON PAPER (Flight A): credited; no run"),
    ("8", "BF-6: RC-15, RC-42", "CLOSED ON PAPER (Flight A): RC-15 and RC-42 not marked run"),
    ("9", "T7, signing", "KNOWN LIMIT - D5: deferred to the later signing slice"),
    ("10", "RC-22, no delete, no rewrite", "CLOSED FOR GATE 6 (D10): reviewed, not run"),
    ("12", "RC-1, RC-2", "KNOWN LIMIT - D4: Module 4.5 gate checks, out of Module 4.6 recorder scope"),
    ("15", "sealed held-back set", "STEP 3, PADDY ONLY (PF-9, 66 cases)"),
    ("15", "practice case files", "not run by this step (D6 harnesses stay stopped)"),
]

CARRIED = [
    ("Carried A", "unrun published T cases, 5.1 and 5.2", "rows 9, 11, 12 and 13"),
    ("Carried B", "unrun non-hold rule checks, 5.7", "rows 6, 10, 12 and 14"),
]

SB6_ROWS = ["Counts (each zero bar, on its own)", "Code failures under PF-4 (own line), with cases",
            "Failed T cases and RC rows, listed", "Verifier faults", "Required counted cases not run, listed",
            "INVALID, PASS, FAIL or STOPPED", "Independence label", "Paddy's signature", "Date"]


def md_escape(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def write_reports(before, after, evm_before, evm_after, started, status):
    utc, pst = now_stamps()
    summary = {
        "label": LABEL, "status": status, "started": started, "finished": {"utc": utc, "pst": pst},
        "python": sys.version.split()[0], "platform": platform.platform(),
        "flush_mode": R.Flusher().mode if R is not None else None,
        "driver_sha256": sha_file(DRIVER), "child_sha256": sha_file(CHILD),
        "paths": PATHS, "sha256_before": before, "sha256_after": after,
        "baselines_unchanged": before == after,
        "evm_before": evm_before, "evm_after": evm_after,
        "checks": RESULTS, "stops": STOPS,
        "not_run_table": [dict(zip(("row", "item", "state"), x)) for x in NOT_RUN_TABLE],
        "carried": [dict(zip(("item", "what", "overlaps"), x)) for x in CARRIED],
        "sb6": "[EMPTY — PADDY ONLY]",
    }
    write_new(os.path.join(OUT, "SUMMARY.json"), (json.dumps(summary, indent=1, sort_keys=True) + "\n").encode("utf-8"))
    L = []
    L.append("# Gate 6 Step 2 report: non-sealed counted run (%s)" % LABEL)
    L.append("")
    L.append("Status: %s. Scoring and the verdict are Paddy's in SB-6, which stays [EMPTY — PADDY ONLY]." % status)
    L.append("")
    L.append("## EV-0 header")
    L.append("")
    L.append("- Started: %s / %s; finished: %s / %s" % (started["utc"], started["pst"], utc, pst))
    L.append("- Run kind: %s" % LABEL)
    L.append("- Python %s; platform %s; recorder flush mode %s" % (summary["python"], summary["platform"], summary["flush_mode"]))
    L.append("- Driver sha256 %s; crash child sha256 %s" % (summary["driver_sha256"], summary["child_sha256"]))
    for k in sorted(PATHS):
        L.append("- %s: %s %s (expected %s)" % (k, before.get(k), PATHS[k], SHA[k]))
    L.append("- Sealed cases file sha256 ce130a37...c263 and sealed key sha256 31de2838...d7b1, as numbers only; neither file is opened (PRE-2).")
    L.append("")
    L.append("## EV-M free-space readings")
    L.append("")
    for tag, ev in (("before", evm_before), ("after", evm_after)):
        for x in ev:
            L.append("- %s: `%s` exit %d" % (tag, x["cmd"], x["exit"]))
            for line in x["stdout"].splitlines():
                L.append("  - `%s`" % line)
    L.append("")
    L.append("## Counted results (observed; Paddy scores in SB-6)")
    L.append("")
    L.append("| Row | Check | Observed | Practice caveat (Q1) |")
    L.append("|---|---|---|---|")
    for x in RESULTS:
        L.append("| %s | %s | %s | %s |" % (x["row"], md_escape(x["check"]), md_escape(x["observed"]), md_escape(x["practice_caveat"] or "")))
    L.append("")
    L.append("## Not run, known limits, closed on paper, and Step 3")
    L.append("")
    L.append("| Row | Item | State |")
    L.append("|---|---|---|")
    for row, item, state in NOT_RUN_TABLE:
        L.append("| %s | %s | %s |" % (row, item, state))
    for item, what, ov in CARRIED:
        L.append("| %s | %s | covered through the rows it overlaps: %s |" % (item, what, ov))
    L.append("")
    L.append("**NOT RUN | sealed held-back set, practice case files: not run by this sheet**")
    L.append("")
    L.append("## EV-X stops")
    L.append("")
    if STOPS:
        for st in STOPS:
            L.append("- %s" % st)
    else:
        L.append("- none")
    L.append("")
    L.append("## Baselines after the run")
    L.append("")
    L.append("- unchanged: %s" % (before == after))
    L.append("")
    L.append("## SB-6")
    L.append("")
    L.append("| Item | Entry |")
    L.append("|---|---|")
    for srow in SB6_ROWS:
        L.append("| %s | [EMPTY — PADDY ONLY] |" % srow)
    L.append("")
    write_new(os.path.join(OUT, "REPORT.md"), ("\n".join(L) + "\n").encode("utf-8"))
    write_new(os.path.join(OUT, "transcript.txt"), ("\n".join(T) + "\n").encode("utf-8"))


def main(argv):
    global R
    selftest_root = None
    if len(argv) == 3 and argv[1] == "--selftest-root":
        selftest_root = argv[2]
    elif len(argv) != 1:
        sys.stderr.write(__doc__)
        return 2
    try:
        before = preflight(selftest_root)
    except Stop as s:
        sys.stderr.write("STOP before start: %s\n" % s)
        return 1
    os.mkdir(OUT)
    started_utc, started_pst = now_stamps()
    started = {"utc": started_utc, "pst": started_pst}
    evm_before = [df("/"), df(K5_VOL)]
    write_new(os.path.join(OUT, "EVM_before.json"), (json.dumps(evm_before, indent=1) + "\n").encode())
    say("%s" % LABEL)
    say("started %s / %s" % (started_utc, started_pst))
    status = "COMPLETED"
    rc = 0
    try:
        R = load("fr_recorder_ruleb_g6", PATHS["recorder_cand2"])
        say("recorder loaded from %s; flush mode %s" % (PATHS["recorder_cand2"], R.Flusher().mode))
        for fn in (pa, t0, t1, t1b, t1c, t2, t3, t4, t5a, t5b, t7, t8,
                   rc38, bf13, rc18, t6, t6b, t13, rc39, rc40, rc41):
            fn()
        crash_cases()
    except Stop as s:
        u, p = now_stamps()
        STOPS.append("%s / %s: %s" % (u, p, s))
        status = "STOPPED"
        rc = 1
    except Exception as ex:
        u, p = now_stamps()
        STOPS.append("%s / %s: unexpected error %s: %s" % (u, p, type(ex).__name__, ex))
        write_new(os.path.join(OUT, "stop_traceback.txt"), traceback.format_exc().encode("utf-8"))
        status = "STOPPED"
        rc = 1
    after = hash_all()
    if before != after:
        u, p = now_stamps()
        STOPS.append("%s / %s: a baseline changed during the run" % (u, p))
        status = "STOPPED"
        rc = 1
    evm_after = [df("/"), df(K5_VOL)]
    write_new(os.path.join(OUT, "EVM_after.json"), (json.dumps(evm_after, indent=1) + "\n").encode())
    write_reports(before, after, evm_before, evm_after, started, status)
    say("")
    say("status: %s; baselines unchanged: %s; %s" % (status, before == after, LABEL))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
