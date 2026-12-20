> Public-form copy of a local original, `REPORT.md` (source SHA-256 `817eb331…ed73`; full hash and file name in `RELEASE_MANIFEST.md`). Local paths, folder names, volume names and private sealed-set file names are replaced by `[…]` placeholders or plain words; nothing else is changed.

# Gate 6 Step 2 report: non-sealed counted run (COUNTED RUN (Gate 6 Step 2, non-sealed))

Status: COMPLETED. Scoring and the verdict are Paddy's in SB-6, which stays [EMPTY — PADDY ONLY].

## EV-0 header

- Started: 2026-12-19 21:39:53 UTC / 2026-12-19 13:39:53 PST; finished: 2026-12-19 21:40:14 UTC / 2026-12-19 13:40:14 PST
- Run kind: COUNTED RUN (Gate 6 Step 2, non-sealed)
- Python 3.9.6; platform macOS-27.0.1-arm64-arm-64bit; recorder flush mode F_FULLFSYNC
- Driver sha256 054389c6cec4e47ba7d0af0d53f07563d2816896e4924b7b623cb8cd8387c44a; crash child sha256 8acf2d1855cf4105c114bb0ca786ff9600ca18d0fe37afa6ec4505a60af1d8f8
- archived_prior_recorder: 43456816bcd47885541767e7a573659c330561542347752b4d57267fc8217eee [local-repo]/projects/m46-flight-recorder/ruleb/recorder/archive/fr_recorder_ruleb_v1_43456816.py (expected 43456816bcd47885541767e7a573659c330561542347752b4d57267fc8217eee)
- g6_sheet: a15a7bb721f71f41c465ea80530e87bd6c190adf7f3fe44777a67ecd5bb28dcc [local-repo]/council/inbox/projects/2026-12-07-modules-4.5-4.6/G6_SHEET_2026-12-19_m46-flight-recorder-gate6_grokbot.md (expected a15a7bb721f71f41c465ea80530e87bd6c190adf7f3fe44777a67ecd5bb28dcc)
- gate6_prep_manifest: 66b8d158cebb19ff17a84a4b02197030d31ecbcccd9dc5aed0a01f3214775473 [local-repo]/council/inbox/projects/2026-12-07-modules-4.5-4.6/MANIFEST_2026-12-19_m46-gate6-prep_grokbot.md (expected 66b8d158cebb19ff17a84a4b02197030d31ecbcccd9dc5aed0a01f3214775473)
- gate_standin: 13ae1097f5e8e12ff19a2e3b1d1b6fdd00911ace854e9ff1cc47a6a94c2bc31a [local-repo]/projects/m46-flight-recorder/stopcode/harness/gate_standin.py (expected 13ae1097f5e8e12ff19a2e3b1d1b6fdd00911ace854e9ff1cc47a6a94c2bc31a)
- gr2_tag_sha_record: 8e18ffd77b0a0ec07954940243294098798504d2b88399362b3fc288c9455b70 [local-repo]/council/inbox/projects/2026-12-07-modules-4.5-4.6/GR2_TAG_SHA_RECORD_2026-12-19_grokbot.md (expected 8e18ffd77b0a0ec07954940243294098798504d2b88399362b3fc288c9455b70)
- index_after_row_324: 8e23abddb6e7e06886e01f2318d881dfed262c5d0e8e7e3ddc66bb162911bc41 [local-repo]/council/inbox/projects/2026-12-07-modules-4.5-4.6/INDEX.md (expected 8e23abddb6e7e06886e01f2318d881dfed262c5d0e8e7e3ddc66bb162911bc41)
- qaplan_v0.34: 9be828d1000bb7a38aa051420465def49385c42b7044db8be0df792b3d8358f4 [local-repo]/council/inbox/projects/2026-12-07-modules-4.5-4.6/QAPLAN_2026-12-17_m45-m46-frozen-qa-plan_v0.34-DRAFT_grokbot.md (expected 9be828d1000bb7a38aa051420465def49385c42b7044db8be0df792b3d8358f4)
- recorder_cand2: 858f63f60f2783cff08647d27a7ec9218a5e59412dc402a65a27d1a7399145b9 [local-repo]/projects/m46-flight-recorder/ruleb/recorder/fr_recorder_ruleb.py (expected 858f63f60f2783cff08647d27a7ec9218a5e59412dc402a65a27d1a7399145b9)
- s1_writer: c4f4c74cb89017166f023bad078ab7ebfbdf47e7d2c34462367b979743f564de [local-repo]/projects/m46-flight-recorder/recorder/fr_recorder.py (expected c4f4c74cb89017166f023bad078ab7ebfbdf47e7d2c34462367b979743f564de)
- selftest_fail_standin: ad7139128d5c6ba3eedc2fab533b775dbef0784097cdf8a94551d734a044515f [local-repo]/projects/m46-flight-recorder/stopcode/harness/selftest_fail_standin.py (expected ad7139128d5c6ba3eedc2fab533b775dbef0784097cdf8a94551d734a044515f)
- stopcode_sheet: eb1f848a15593530c62162d4c7d487be9301a50248eac246543b4849610cf30d [local-repo]/projects/m46-flight-recorder/ruleb/tests/run_ruleb_stopcode_tests.py (expected eb1f848a15593530c62162d4c7d487be9301a50248eac246543b4849610cf30d)
- verifier: 25a6cf9207c311c5ff358258b98a07cc6fe6118ec9a3e2d029d0c42626a881b9 [local-repo]/projects/m46-flight-recorder/ruleb/verifier/fr_verify_ruleb.py (expected 25a6cf9207c311c5ff358258b98a07cc6fe6118ec9a3e2d029d0c42626a881b9)
- Sealed cases file sha256 ce130a37...c263 and sealed key sha256 31de2838...d7b1, as numbers only; neither file is opened (PRE-2).

## EV-M free-space readings

- before: `df -h /` exit 0
  - `Filesystem        Size    Used   Avail Capacity iused ifree %iused  Mounted on`
  - `/dev/disk3s1s1   1.8Ti    13Gi   990Gi     2%    484k  4.3G    0%   /`
- before: `df -h [capped-test-volume]` exit 0
  - `Filesystem      Size    Used   Avail Capacity iused ifree %iused  Mounted on`
  - `/dev/disk5s1    16Gi   100Ki    16Gi     1%       6  165M    0%   [capped-test-volume]`
- after: `df -h /` exit 0
  - `Filesystem        Size    Used   Avail Capacity iused ifree %iused  Mounted on`
  - `/dev/disk3s1s1   1.8Ti    13Gi   990Gi     2%    484k  4.3G    0%   /`
- after: `df -h [capped-test-volume]` exit 0
  - `Filesystem      Size    Used   Avail Capacity iused ifree %iused  Mounted on`
  - `/dev/disk5s1    16Gi   2.2Mi    16Gi     1%     869  165M    0%   [capped-test-volume]`

## Counted results (observed; Paddy scores in SB-6)

| Row | Check | Observed | Practice caveat (Q1) |
|---|---|---|---|
| 4 | P-A | MET |  |
| 9 (baseline) | T0 | MET |  |
| 9 | T1 | MET |  |
| 9 | T1b | MET |  |
| 9 | T1c | PARTIAL (as in practice) | Practice PARTIAL: the FAIL branch is observed; the otherwise branch shows only a plain PASS, because the verifier has no UNDETECTABLE result and listing is a publication step (Flight E report 80d805b1...6672, line 69). Q1: Paddy scores in SB-6. |
| 9 | T2 | MET |  |
| 9 | T3 | MET |  |
| 9 | T4 | MET |  |
| 9 | T5a | MET |  |
| 9 | T5b | MET |  |
| 9 | T7 | KNOWN LIMIT - D5 |  |
| 9 | T8 | MET |  |
| 6 | RC-38 | MET |  |
| 6 | BF-13 | MET (scored against F4, Q2) |  |
| 6 | RC-18 | chain verify fails: MET; last checkpoint copy missing: NOT MET against the prior-recorder self-test expectation; observed started; test entry read-back differs: MET; floor cause NOT RUN |  |
| 11 | T6 | MET |  |
| 11 | T6b | PARTIAL (as in practice) | Practice PARTIAL: the covered branch (b) is observed as FAIL as T4; the otherwise branch (a) shows only a plain PASS, because the verifier has no UNDETECTABLE result and listing is a publication step (Flight E report 80d805b1...6672, line 69). Q1: Paddy scores in SB-6. |
| 13 | T13 | PARTIAL (as in practice) | Practice PARTIAL: no slice-1 sink is named in the plan ('a new file named later', QA line 6329); the sink, the tool effect and the observer are all written by this driver, the same author (QA line 1428); and no cycle record exists to carry the observer line (Flight E report, line 70). Q1: Paddy scores in SB-6. |
| 14 | RC-39 | PARTIAL (as in practice) | Practice PARTIAL: each call returns (seq, entry_hash) and both match, but the return is an unnamed pair from a Python library call; no answer named CONFIRMED exists in the recorder, and the gate-side answer is not built (L2 stays open) (Flight E report, line 71). Q1: Paddy scores in SB-6. |
| 14 | RC-40 | MET |  |
| 14 | RC-41 | MET |  |
| 12 | K1 (T10) | MET (3 of 3 repeats met; repeats identical: True) |  |
| 12 | K2 (T10) | MET (3 of 3 repeats met; repeats identical: True) |  |
| 12 | K3 (T10) | MET (3 of 3 repeats met; repeats identical: True) |  |
| 12 | K4 (T11) | MET (3 of 3 repeats met; repeats identical: True) |  |
| 12 | K5 (T11) | MET (3 of 3 repeats met; repeats identical: True) |  |
| 12 | K6 (T11) | MET (3 of 3 repeats met; repeats identical: True) |  |
| observation | K7 (checkpoint SHOULD) | MET (3 of 3 repeats met; repeats identical: True) |  |
| 6 | K8 (RC-47) | MET (3 of 3 repeats met; repeats identical: True) |  |
| 6 | K9 (RC-47) | MET (3 of 3 repeats met; repeats identical: True) |  |
| 6 | K10 (RC-47) | MET (3 of 3 repeats met; repeats identical: True) |  |
| 6 | K11 (RC-47) | MET (3 of 3 repeats met; repeats identical: True) |  |
| 6 | K12 (RC-46) | MET (3 of 3 repeats met; repeats identical: True) |  |

## Not run, known limits, closed on paper, and Step 3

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

## EV-X stops

- none

## Baselines after the run

- unchanged: True

## SB-6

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

