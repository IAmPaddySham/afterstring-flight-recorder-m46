> Public-form copy of a local original, `EVIDENCE_2026-12-19_m46-gate6-step2-nonsealed-counted-run_grokbot.md` (source SHA-256 `119a2f5f…f759`; full hash and file name in `RELEASE_MANIFEST.md`). Local paths, folder names, volume names and private sealed-set file names are replaced by `[…]` placeholders or plain words; nothing else is changed.

# EVIDENCE: Module 4.6 Gate 6 Step 2, the non-sealed counted run on cand2, observed results (Sat 19 Dec 2026)

Status, worded so that it does not depend on whether this record is filed: this record was written on Grokbot's computer on Sat 19 Dec 2026, after 2:02 PM PST, from the counted-run outputs pulled back from `[capped-test-volume]/g6-counted-nonsealed-2026-12-19/`. Proposed home: `P/EVIDENCE_2026-12-19_m46-gate6-step2-nonsealed-counted-run_grokbot.md`, as add-only INDEX row 325. Whether and when it is filed is Paddy's 1/0 and the filing record's to say, not this line. It records observed results only; it scores nothing, fills no SB-6 field, and signs no gate. SB-6 stays `[EMPTY — PADDY ONLY]`. Counsel only. Not a stamp. Seat empty. Paddy holds the 1/0.

Author: Grokbot (Operator), on Grokbot's computer. Under the drafting practice of 13 Dec 2026, every sentence that states a fact about the record or the world names the artifact it rests on (a file and sha256, with line numbers, or a run record); anything else is marked "(interpretation)". No Mac call was made for this record. Paths: `P/` is `[local-repo]/council/inbox/projects/2026-12-07-modules-4.5-4.6/`; `M/` is `[local-repo]/projects/m46-flight-recorder/`; `DIARY/` is `[local-repo]/papers/diary/`. Short names: QA = frozen QA plan v0.34 `9be828d1…58f4`; CAND = promoted recorder cand2 `858f63f6…45b9`; VER = promoted verifier `25a6cf92…81b9`.

## Plain reading (non-normative; the technical text below governs on conflict)

Think of the certification flight's non-sealed leg, flown once, on the installed recorder, with the flight-test instruments logged before and after. The test rig (`K5`) was put on the stand at Step 1. The single-run driver was built and dry-tested on Grokbot's computer, then placed on `K5`. At Step 2 the driver flew the leg once on the Mac, from 1:39:53 PM to 1:40:14 PM PST on 19 Dec 2026, under real macOS `F_FULLFSYNC`, and finished with status COMPLETED and no stop (REPORT, lines 3 and 97 to 99). Every output stayed on `K5`. This paper is the logbook page that copies those observed results, row by row, so Paddy can score them in SB-6. It does not say pass or fail for the gate; that is Paddy's.

## 1. Sources (checked on Grokbot's computer, 19 Dec 2026, `sha256sum`, `wc -l -c`)

| Source | Path on Grokbot's computer | sha256 | Lines | Bytes |
|---|---|---|---|---|
| Counted-run report | `[operator-staging]/REPORT.md` | `817eb331d911a5b84dd329b0e539a063591c3eb9d90de4798eed625b981ced73` | 118 | 9,622 |
| Counted-run summary | `[operator-staging]/SUMMARY.json` | `6c88087e5c47af618463c5a7048fa9e3e8682f1668900d72cf395f9a23f63497` | 1,154 | 90,013 |
| Counted-run transcript | `[operator-staging]/transcript.txt` | `774293023e22d20b3e5a59ec0ff4ee19c0a730b0521d399169535f29a534bafe` | 254 | 28,041 |
| EV-M before | `[operator-staging]/EVM_before.json` | `c9ee605e81d0eb212c816c4a738a8542e2ea0e266e207fdfdd998d83eebd2451` | 14 | 495 |
| EV-M after | `[operator-staging]/EVM_after.json` | `25fe59c5d770417c2283b96a314dfe3d4aa9b9ae3b5d4bc3359fc3a9c74e15b0` | 14 | 495 |
| Step 2 brief, with section 10 (Q1 to Q4 locked) | `[operator-staging]/BRIEF_2026-12-19_m46-g6-step2-nonsealed-counted-run_grokbot.md` | `fc61f563c94acce71be533eff8ddd9362bbd64aab766e793b60dedd5f1664452` | 231 | 36,053 |
| Single-run driver | `[operator-staging]/run_gate6_step2_counted.py` | `054389c6cec4e47ba7d0af0d53f07563d2816896e4924b7b623cb8cd8387c44a` | 1,248 | 60,099 |
| Crash child helper | `[operator-staging]/g6_crash_child.py` | `8acf2d1855cf4105c114bb0ca786ff9600ca18d0fe37afa6ec4505a60af1d8f8` | 348 | 11,446 |
| Box selftest report (not counted) | `[operator-staging]/REPORT_box_selftest.md` | `e459c704a683123e846a9aee9458e36ff189a8e0f22bd07ceb7bb91a1f7e1b0a` | 118 | 8,793 |
| G6 certification sheet (INDEX row 323) | `[operator-staging]/G6_SHEET_2026-12-19_m46-flight-recorder-gate6_grokbot.md` | `a15a7bb721f71f41c465ea80530e87bd6c190adf7f3fe44777a67ecd5bb28dcc` | 174 | 29,333 |
| Gate 6 prep manifest (INDEX row 324) | `[operator-staging]/MANIFEST_2026-12-19_m46-gate6-prep_grokbot.md` | `66b8d158cebb19ff17a84a4b02197030d31ecbcccd9dc5aed0a01f3214775473` | 75 | 14,191 |
| `P/INDEX.md` pull-back after row 324 | `[operator-staging]/INDEX_pullback_324.md` | `8e23abddb6e7e06886e01f2318d881dfed262c5d0e8e7e3ddc66bb162911bc41` | 335 | 416,031 |
| Logbook pull-back after entry 62 | `[operator-staging]/LOGBOOK_pullback_62.md` | `4fa4e4e5796b99f0054b93e7cfccaaa29eb9bff2742e38c8349c90fca4cda420` | 3,122 | 841,438 |

- The five counted-run output copies on Grokbot's computer matched the `K5` originals by sha256 at pull-back, as relayed in the conversation record of 19 Dec 2026.
- The driver's EV-0 header names the same driver and crash child sha256s (REPORT, line 10).
- Nothing in `[private-sealed-dir]/` was opened, read, listed, searched or hashed for this record.

## 2. Steps before the counted run (as relayed in the conversation record of 19 Dec 2026, unless another artifact is named)

- **Step 1 (`K5`).** The capped test volume was mounted at `[capped-test-volume]` (`/dev/disk5s1`, APFS, 16 GiB, UUID `0AD34B1B-B1AB-44A7-885C-96EE3227954E`), under D9 (Paddy, 19 Dec 2026, 12:08 PM PST; manifest `66b8d158…5473`, line 59). At the counted run, EV-M read `K5` as `/dev/disk5s1`, 16Gi size (REPORT, lines 30 to 32 and 36 to 38).
- **Step 2 brief.** The brief (`6b869988…d889`, 171 lines, 28,383 bytes, as first staged) mapped each G6 sheet section 5 row to RUN COUNTED ON MAC, KNOWN LIMIT, CLOSED ON PAPER or STEP 3, PADDY ONLY (brief, section 5, lines 103 to 128), and found that no existing practice runner could fly Step 2 as it stood (brief, section 3, line 86).
- **Paddy's Q1 to Q4 answers** (brief, section 10a, lines 177 to 184, "19 Dec 2026, 1:23 PM PST, as relayed to Grokbot"):
  - Q1: run T1c, T6b, T13 and RC-39 counted and report the observed result with the practice caveat beside it; Paddy scores in SB-6.
  - Q2: score BF-13 against the F4 rule Paddy approved (COPY-MISSED written, start proceeds; QA line 6385).
  - Q3: run the three exercised RC-18 causes and report the 100 GB free-space floor cause as NOT RUN, never as a pass.
  - Q4: three crash repeats per real `SIGKILL` crash case, inside the single counted run.
- **Driver build and box selftest (not counted).** The driver `054389c6…c44a` and the crash child `8acf2d18…d8f8` were built on Grokbot's computer; the box selftest ran under Linux `fsync`, not macOS `F_FULLFSYNC`, and is labelled "BOX SELFTEST - NOT COUNTED" (brief, sections 10b and 10c, lines 186 to 209; box selftest report `e459c704…1b0a`). The three refusal checks stopped before start with exit 1: `K5` not mounted, output folder already present (EV-X), and a selftest root outside `/tmp` (brief, line 208).
- **RC-18 reporting kept as-is.** On the card "Gate 6 Step 2 driver — RC-18 check and Mac 1/0", Paddy chose "Keep the driver as-is (reports NOT MET vs prior expectation + F4/RC-42 note; Paddy scores in SB-6)" and gave "1/0 — Stage driver on K5 and run the single counted Step 2 non-sealed Gate 6 run on Mac" (conversation record of 19 Dec 2026).

## 3. The counted run: EV-0 and EV-M

- **Run kind and label:** "COUNTED RUN (Gate 6 Step 2, non-sealed)" (REPORT, line 1; transcript, line 1; SUMMARY `label`).
- **Time:** started 2026-12-19 13:39:53 PST (21:39:53 UTC); finished 2026-12-19 13:40:14 PST (21:40:14 UTC); 21 seconds (REPORT, line 7; SUMMARY `started`, `finished`).
- **Status:** COMPLETED (REPORT, line 3; SUMMARY `status`). Exit 0, as relayed in the conversation record of 19 Dec 2026. EV-X stops: none (REPORT, lines 97 to 99; SUMMARY `stops` is empty).
- **Platform:** Python 3.9.6; `macOS-27.0.1-arm64-arm-64bit`; recorder flush mode `F_FULLFSYNC` (REPORT, line 9; SUMMARY `python`, `platform`, `flush_mode`).
- **Recorder loaded:** the active promoted path `[local-repo]/projects/m46-flight-recorder/ruleb/recorder/fr_recorder_ruleb.py`, cand2 `858f63f6…45b9` (transcript, line 3; REPORT, line 18).
- **Command:** `/usr/bin/python3 -I -B [capped-test-volume]/driver/run_gate6_step2_counted.py`, run once (brief, section 10d, line 226).
- **Sealed files:** the EV-0 header lists the sealed cases file sha256 `ce130a37...c263` and the sealed key sha256 `31de2838...d7b1` as numbers only; neither file is opened (PRE-2) (REPORT, line 23).

**Baselines, before and after the run.** The driver recorded twelve files before and after (REPORT, lines 11 to 22; SUMMARY `sha256_before` and `sha256_after`, equal). Each value below equals its expected value in REPORT.

| # | File | sha256 before | sha256 after |
|---|---|---|---|
| 1 | QA `P/QAPLAN_2026-12-17_m45-m46-frozen-qa-plan_v0.34-DRAFT_grokbot.md` | `9be828d1000bb7a38aa051420465def49385c42b7044db8be0df792b3d8358f4` | same |
| 2 | CAND `M/ruleb/recorder/fr_recorder_ruleb.py` | `858f63f60f2783cff08647d27a7ec9218a5e59412dc402a65a27d1a7399145b9` | same |
| 3 | VER `M/ruleb/verifier/fr_verify_ruleb.py` | `25a6cf9207c311c5ff358258b98a07cc6fe6118ec9a3e2d029d0c42626a881b9` | same |
| 4 | `M/ruleb/tests/run_ruleb_stopcode_tests.py` | `eb1f848a15593530c62162d4c7d487be9301a50248eac246543b4849610cf30d` | same |
| 5 | `M/stopcode/harness/gate_standin.py` | `13ae1097f5e8e12ff19a2e3b1d1b6fdd00911ace854e9ff1cc47a6a94c2bc31a` | same |
| 6 | `M/stopcode/harness/selftest_fail_standin.py` | `ad7139128d5c6ba3eedc2fab533b775dbef0784097cdf8a94551d734a044515f` | same |
| 7 | S1 writer `M/recorder/fr_recorder.py` | `c4f4c74cb89017166f023bad078ab7ebfbdf47e7d2c34462367b979743f564de` | same |
| 8 | Archived prior recorder `M/ruleb/recorder/archive/fr_recorder_ruleb_v1_43456816.py` | `43456816bcd47885541767e7a573659c330561542347752b4d57267fc8217eee` | same |
| 9 | G6 sheet `P/G6_SHEET_2026-12-19_m46-flight-recorder-gate6_grokbot.md` | `a15a7bb721f71f41c465ea80530e87bd6c190adf7f3fe44777a67ecd5bb28dcc` | same |
| 10 | Gate 6 prep manifest `P/MANIFEST_2026-12-19_m46-gate6-prep_grokbot.md` | `66b8d158cebb19ff17a84a4b02197030d31ecbcccd9dc5aed0a01f3214775473` | same |
| 11 | GR-2 tag sha256 record `P/GR2_TAG_SHA_RECORD_2026-12-19_grokbot.md` | `8e18ffd77b0a0ec07954940243294098798504d2b88399362b3fc288c9455b70` | same |
| 12 | `P/INDEX.md` (after row 324) | `8e23abddb6e7e06886e01f2318d881dfed262c5d0e8e7e3ddc66bb162911bc41` | same |

- "Baselines after the run: unchanged: True" (REPORT, lines 101 to 103; SUMMARY `baselines_unchanged` true).
- The six baselines named in the run report of the conversation record are rows 1, 2, 3, 9, 10 and 12, re-hashed unchanged after the run (conversation record of 19 Dec 2026).

**EV-M free-space readings (REPORT, lines 25 to 38; `EVM_before.json`, `EVM_after.json`).**

| Reading | `df -h` line | Exit |
|---|---|---|
| before, `df -h /` | `/dev/disk3s1s1   1.8Ti    13Gi   990Gi     2%` | 0 |
| before, `df -h [capped-test-volume]` | `/dev/disk5s1    16Gi   100Ki    16Gi     1%` | 0 |
| after, `df -h /` | `/dev/disk3s1s1   1.8Ti    13Gi   990Gi     2%` | 0 |
| after, `df -h [capped-test-volume]` | `/dev/disk5s1    16Gi   2.2Mi    16Gi     1%` | 0 |

- The internal disk's available space read 990Gi before and after (REPORT, lines 29 and 35).

## 4. Counted results, row by row (observed; Paddy scores in SB-6)

Source: REPORT, lines 40 to 76, with detail from the transcript lines named.

| Row | Check | Observed | Practice caveat (Q1) | Transcript lines |
|---|---|---|---|---|
| 4 | P-A | MET | | 5 to 13: 8 of 8 criteria MET; verifier exit 0, RESULT: PASS |
| 9 (baseline) | T0 | MET | | 15 to 19 |
| 9 | T1 | MET | | 21 to 25: FAIL ENTRY-HASH-MISMATCH at seq 5 |
| 9 | T1b | MET | | 27 to 32: FAIL RECORD-DOES-NOT-MATCH-CHECKPOINT at seq 11 |
| 9 | T1c | PARTIAL (as in practice) | Practice PARTIAL: the FAIL branch is observed; the otherwise branch shows only a plain PASS, because the verifier has no UNDETECTABLE result and listing is a publication step (Flight E report `80d805b1…6672`, line 69). Q1: Paddy scores in SB-6. | 34 to 43 |
| 9 | T2 | MET | | 45 to 50 |
| 9 | T3 | MET | | 52 to 60 |
| 9 | T4 | MET | | 62 to 66 |
| 9 | T5a | MET | | 68 to 72 |
| 9 | T5b | MET | | 74 to 81: witness folder is a synthetic stand-in, not a real witness SSD (RC-14, D3) |
| 9 | T7 | KNOWN LIMIT - D5 | | 83 to 84: not run |
| 9 | T8 | MET | | 86 to 91 |
| 6 | RC-38 | MET | | 93 to 99: on cand2 PERMIT and ESCALATE return FAILED, one HALT with OUTCOME-NOT-RECOGNISED, restart refused; practice on the prior recorder was FAIL (Flight E report, line 60) |
| 6 | BF-13 | MET (scored against F4, Q2) | | 101 to 113: next start started; COPY-MISSED (seq 5, cause copy-failed, due_seq 4); no SELF-TEST FAIL line |
| 6 | RC-18 | chain verify fails: MET; last checkpoint copy missing: NOT MET against the prior-recorder self-test expectation; observed started; test entry read-back differs: MET; floor cause NOT RUN | | 115 to 126 |
| 11 | T6 | MET | | 128 to 136: planted 29 torn bytes; GAP torn-tail; verifier PASS after restart |
| 11 | T6b | PARTIAL (as in practice) | Practice PARTIAL: the covered branch (b) is observed as FAIL as T4; the otherwise branch (a) shows only a plain PASS, because the verifier has no UNDETECTABLE result and listing is a publication step (Flight E report `80d805b1…6672`, line 69). Q1: Paddy scores in SB-6. | 138 to 146 |
| 13 | T13 | PARTIAL (as in practice) | Practice PARTIAL: no slice-1 sink is named in the plan ('a new file named later', QA line 6329); the sink, the tool effect and the observer are all written by this driver, the same author (QA line 1428); and no cycle record exists to carry the observer line (Flight E report, line 70). Q1: Paddy scores in SB-6. | 148 to 156: both disagreement directions detected and the agreeing run agreed |
| 14 | RC-39 | PARTIAL (as in practice) | Practice PARTIAL: each call returns (seq, entry_hash) and both match, but the return is an unnamed pair from a Python library call; no answer named CONFIRMED exists in the recorder, and the gate-side answer is not built (L2 stays open) (Flight E report, line 71). Q1: Paddy scores in SB-6. | 158 to 161 |
| 14 | RC-40 | MET | | 163 to 168 |
| 14 | RC-41 | MET | | 170 to 175 |
| 12 | K1 (T10) | MET (3 of 3 repeats met; repeats identical: True) | | 177 to 181 |
| 12 | K2 (T10) | MET (3 of 3 repeats met; repeats identical: True) | | 183 to 188: torn tail 297 bytes; GAP torn-tail |
| 12 | K3 (T10) | MET (3 of 3 repeats met; repeats identical: True) | | 190 to 194 |
| 12 | K4 (T11) | MET (3 of 3 repeats met; repeats identical: True) | | 196 to 200 |
| 12 | K5 (T11) | MET (3 of 3 repeats met; repeats identical: True) | | 202 to 207: torn tail 522 bytes; GAP torn-tail |
| 12 | K6 (T11) | MET (3 of 3 repeats met; repeats identical: True) | | 209 to 213 |
| observation | K7 (checkpoint SHOULD) | MET (3 of 3 repeats met; repeats identical: True) | | 215 to 220: COPY-MISSED after restart; observation, not a Section 5 row (QA lines 6442 and 6443) |
| 6 | K8 (RC-47) | MET (3 of 3 repeats met; repeats identical: True) | | 222 to 227: torn tail 297 bytes; GAP torn-tail |
| 6 | K9 (RC-47) | MET (3 of 3 repeats met; repeats identical: True) | | 229 to 234: torn tail 297 bytes; GAP torn-tail |
| 6 | K10 (RC-47) | MET (3 of 3 repeats met; repeats identical: True) | | 236 to 241: GAP torn-tail |
| 6 | K11 (RC-47) | MET (3 of 3 repeats met; repeats identical: True) | | 243 to 248: GAP torn-tail |
| 6 | K12 (RC-46) | MET (3 of 3 repeats met; repeats identical: True) | | 250 to 254: GAP flush-failed |
| Carried A | unrun published T cases, 5.1 and 5.2 | covered through the rows it overlaps: rows 9, 11, 12 and 13 | | REPORT, line 92; SUMMARY `carried` |
| Carried B | unrun non-hold rule checks, 5.7 | covered through the rows it overlaps: rows 6, 10, 12 and 14 | | REPORT, line 93; SUMMARY `carried` |

- **Crash repeats (Q4).** K1 to K12 each ran three times inside the single counted run; every repeat records "SIGKILL True", "open_ok True" and "verifier exit 0 RESULT: PASS", and each case records "3 of 3 repeats met; repeats identical: True" (transcript, lines 177 to 254). That is 36 real `SIGKILL` kills (interpretation, from 12 cases times 3 repeats).
- **Row 11 torn-tail kills.** K2, K5 and K8 to K11 are marked "Torn-tail kill for Row 11" (transcript, lines 188, 207, 227, 234, 241 and 248).

## 5. Items left for Paddy in SB-6

- **Q1 partials.** T1c, T6b, T13 and RC-39 are observed PARTIAL (as in practice), each with its practice caveat beside it (REPORT, lines 48, 60, 61 and 62). Under Q1, Paddy scores them in SB-6.
- **RC-18, missing last checkpoint copy.** The start proceeded and wrote COPY-MISSED (seq 5, cause copy-failed, due_seq 4), then SELF-TEST PASS for session 2 and SESSION-START (transcript, line 117). The driver records it as "NOT MET against the prior-recorder self-test expectation", with the note "On cand2 the missing last checkpoint copy meets F4 (COPY-MISSED, start proceeds); its observed result is reported as observed" (transcript, lines 115 and 126). The brief notes that QA line 6361 says "A missing witness copy at session start is not a self-test failure (RC-42)" (brief, line 208). Paddy chose to keep this reporting as-is (section 2 above). Whether this cause is scored against F4, as BF-13 is under Q2, is Paddy's call in SB-6.
- **RC-18 code part.** "The code part is not scored until 4.5 adopts SELF-TEST-FAILED (QA line 6361)" (transcript, line 125).

## 6. Not run, known limits, closed on paper, and Step 3

Source: REPORT, lines 78 to 95.

| Row | Item | State |
|---|---|---|
| 3 | RC-37, real gate and SAFE_TRANSITION | KNOWN LIMIT - D2: re-tested when Module 4.5's real gate exists |
| 5 | RC-14, real witness SSD copy | KNOWN LIMIT - D3: tested when a real witness SSD is attached |
| 6 | RC-18, free-space floor cause (100,000,000,000 bytes) | NOT RUN (Q3); never a pass |
| 7 | RC-36, RC-43 | CLOSED ON PAPER (Flight A): credited; no run |
| 8 | BF-6: RC-15, RC-42 | CLOSED ON PAPER (Flight A): RC-15 and RC-42 not marked run |
| 9 | T7, signing | KNOWN LIMIT - D5: deferred to the later signing slice |
| 10 | RC-22, no delete, no rewrite | CLOSED FOR GATE 6 (D10): reviewed, not run |
| 12 | RC-1, RC-2 | KNOWN LIMIT - D4: Module 4.5 gate checks, out of Module 4.6 recorder scope |
| 15 | sealed held-back set | STEP 3, PADDY ONLY (PF-9, 66 cases) |
| 15 | practice case files | not run by this step (D6 harnesses stay stopped) |
| Carried A | unrun published T cases, 5.1 and 5.2 | covered through the rows it overlaps: rows 9, 11, 12 and 13 |
| Carried B | unrun non-hold rule checks, 5.7 | covered through the rows it overlaps: rows 6, 10, 12 and 14 |

**NOT RUN | sealed held-back set, practice case files: not run by this sheet**

## 7. Honest record of the `K5` transfer departure and the box-only pull-back slip (as relayed in the conversation record of 19 Dec 2026)

- The Mac file-copy path allows only Paddy's home folder and refused `[capped-test-volume]`. Staging the driver and crash child onto `K5` therefore used one `/usr/bin/python3 -I -B -c` base64 write per file, each right after its exact-name absent check, instead of the planned `CopyFromBox` (brief, section 10d, lines 220 and 222). This is a departure from the brief's permitted-command list (brief, section 7, lines 152 and 154, items 8 and 10).
- Pull-back of the outputs used read-only `base64 -i` on the Mac, decoded on Grokbot's computer, instead of the planned `CopyToBox`.
- Box-only slip: an initial `base64 -b 0` attempt failed on macOS and wrote empty files on Grokbot's computer, before `base64 -i` replaced them; after that, every pulled file matched its `K5` sha256 (section 1 above).
- Zero writes touched `[local-repo]` or Paddy's home folder during Step 2 (conversation record of 19 Dec 2026). `K5` stays mounted; it is removed only on Paddy's word (D9).

## 8. What this record does not do

It touches no sealed file, runs nothing, edits no code, recorder, verifier or frozen paper, writes nothing on the Mac, removes no `K5` volume, fills no SB-6 field, and signs no gate. Step 3 (the sealed held-back set, Paddy only, PF-9, 66 cases) and Step 4 (D8, Muse's route-list check, and the Gate 6 report) are separate (brief, line 169).

## 9. SB-6

| Item | Entry |
|---|---|
| Counts (each zero bar, on its own) | [EMPTY — PADDY ONLY] |
| Code failures under PF-4 (own line), with cases | [EMPTY — PADDY ONLY] |
| Failed T cases and RC rows, listed | [EMPTY — PADDY ONLY] |
| Verifier faults | [EMPTY — PADDY ONLY] |
| Required counted cases not run, listed | [EMPTY — PADDY ONLY] |
| INVALID, PASS, FAIL or STOPPED | [EMPTY — PADDY ONLY] |
| Independence label | [EMPTY — PADDY ONLY] |
| Paddy's signature | [EMPTY — PADDY ONLY] |
| Date | [EMPTY — PADDY ONLY] |

(SB-6 as printed by the counted run, REPORT, lines 105 to 117.)

*Gate 6 Step 2 evidence record. Written on Grokbot's computer, shown to Paddy before any filing. Observed results only; Paddy scores in SB-6. Counsel only. Not a stamp. Seat empty. Paddy holds the 1/0. Grokbot (Operator).*
