> Public-form copy of a local original, `G6_SHEET_2026-12-19_m46-flight-recorder-gate6_grokbot.md` (source SHA-256 `a15a7bb7…8dcc`; full hash and file name in `RELEASE_MANIFEST.md`). Local paths, folder names, volume names and private sealed-set file names are replaced by `[…]` placeholders or plain words; nothing else is changed.

# G6 SHEET: Module 4.6 flight recorder, Gate 6 certification sheet (Sat 19 Dec 2026)

Status, worded so that it does not depend on whether the sheet is filed: this sheet was written on Grokbot's computer on Sat 19 Dec 2026. Runs nothing, opens no sealed tag file or answer key, fills no SB-6 field, and signs no gate. Whether and when this sheet is filed is the INDEX row's to say, not this line. Counsel only. Not a stamp. Seat empty. Paddy holds the 1/0.

Author: Grokbot (Operator), on Grokbot's computer. Every factual sentence names its artifact (a file and sha256, with line numbers, an INDEX row, a logbook line, or a relayed run record named as relayed); anything else is marked "(interpretation)". No Mac call was made for this sheet. Paths: `P/` is `[local-repo]/council/inbox/projects/2026-12-07-modules-4.5-4.6/`; `M/` is `[local-repo]/projects/m46-flight-recorder/`. Short names: QA = frozen QA plan v0.34 `9be828d1…58f4`; CAND = promoted recorder `M/ruleb/recorder/fr_recorder_ruleb.py` `858f63f6…45b9` (the five-fix cand2); VER = promoted verifier `25a6cf92…81b9`.

## Plain reading (non-normative; the technical text below governs on conflict)

Think of the certification flight card that is drawn up after the freeze inspection and before the aircraft flies. This card names the recorder now in the active bay by serial number, lists every line the certification flight must show, and sets the bench practice results beside each line, clearly marked as practice and not counted. The result column for the certification flight itself is left blank, the lines waiting on outside parts are marked as named known limits where Paddy has ruled them so, and the lines that still wait on the owner's word are marked open, and the sign-off block stays empty for Paddy alone. Where this reading and the technical text differ, the technical text governs and the difference is a defect to log.

## 1. Sources (checked on Grokbot's computer, 19 Dec 2026, `shasum -a 256`, `wc -l -c`)

| Source | Path on Grokbot's computer | sha256 | Lines | Bytes |
|---|---|---|---|---|
| Frozen QA plan v0.34 after SB-2 | `[operator-staging]/QAPLAN_v0.34_post_sb2.md` | `9be828d1000bb7a38aa051420465def49385c42b7044db8be0df792b3d8358f4` | 8,099 | 1,458,938 |
| Step 8 ruling paper (INDEX row 318) | `[operator-staging]/RULING_pullback.md` | `7b19c385f378850be913c591a05510e6b43ac9064db023cb1d895550e2b2edc0` | 132 | 15,945 |
| Flight A closure paper (INDEX row 320) | `[operator-staging]/CLOSURE_2026-12-19_m46-flight-a-paperwork-closures_grokbot.md` | `b3bfdc2ba31c03ccdd6e8fddfaa048ee64f477852d3326f45e294b73965f93ea` | 91 | 14,667 |
| Capability Sheet (Flight B) | `[operator-staging]/CAPABILITY_SHEET_2026-12-19_m46-pre-g6-rows_grokbot.md` | `646e802a43aa5ace3e4baff36d2e997302b38df8f8667d844b0258f0b7812f61` | 73 | 12,724 |
| Flight C note (RC-22 reading, P-A scope) | `[operator-staging]/FLIGHT_C_2026-12-19_rc22-reading-and-pa-scope_grokbot.md` | `c20dcd909dae248bfd4317676988994dd42d63a2668a2fb26714a126f45d6ce5` | 119 | 20,602 |
| Flight D report (P-A practice) | `[operator-staging]/FLIGHT_D_2026-12-19_pa-practice-report_grokbot.md` | `3e948d23f89143c039432669ca7816dc1f99ebd4f158d7f05874cc5bcc39bb58` | 83 | 10,123 |
| Flight E report (22-check suite) | `[operator-staging]/FLIGHT_E_2026-12-19_existing-code-practice-report_grokbot.md` | `80d805b1891f1676e5b59cdcbc491edb2c851e1ecc856bfd957ba06e3e816672` | 97 | 13,668 |
| Flight H report (Rows 3 and 5 stand-ins) | `[operator-staging]/FLIGHT_H_2026-12-19_rows-3-and-5-authority-and-stopword_grokbot.md` | `7006df8d47da440bed871784c3c20c5ef7d9646f960014d1cbc9488e07306dcb` | 146 | 21,010 |
| Pre-G6 board roll-up | `[operator-staging]/PRE_G6_BOARD_ROLLUP_2026-12-19_after-flights-a-to-h_grokbot.md` | `f46f3ab6fe0f9d26924509a9866558a01cfefff560745326e8c189f082b911d8` | 41 | 5,141 |
| cand2 promotion manifest (INDEX row 321) | `[operator-staging]/MANIFEST_2026-12-19_m46-ruleb-recorder-cand2-promotion_grokbot.md` | `95784591b2f9c7e15e2b8b20a6e45855980da6fa3ededefce8eaef861ad5ac79` | 137 | 22,592 |
| INDEX after row 321 | `[operator-staging]/INDEX_post_row321_staged.md` | `e4628ccae8b3fe1fcc87918e4d01dc65a9206f76c33ba4ff85d5326a99f22bb0` | 332 | 411,776 |
| Logbook after entry 61 | `[operator-staging]/LOGBOOK_post_entry61_pullback.md` | `51bba2626a0f52a4dff6da850d11eea180dd30752cf90c1128389317310804b5` | 3,056 | 825,943 |
| G4 sheet-build brief (line 71 fix as applied at G4) | `[operator-staging]/BRIEF_2026-12-14_m46-g4-sheet-build_grokbot.md` | `01f2336b29d4d2ae1ce6f3e0bb770653388e3851ff2ff9e772c33efa4b3bdf3b` | not counted | not counted |
| G4 sheet (revised, D1a) | `[operator-staging]/run_g4_ruleb_tests_d1a_revised.py` | `327c4c738c4cd1ea295573c60d529a2e4b14c30149fd7275cc83e7c8480c3ef6` | 673 | not counted |
| Rule B counted capture | `[operator-staging]/capture_counted-1.txt` | `0e8e3b41829aa5cf68187573e52882bda4c8451158ecb933ab858a67feec783e` | 74 | not counted |
| Promoted recorder (cand2 copy) | `[operator-staging]/fr_recorder_ruleb_cand2.py` | `858f63f60f2783cff08647d27a7ec9218a5e59412dc402a65a27d1a7399145b9` | 665 | 31,968 |
| Promoted verifier (box copy) | `[operator-staging]/fr_verify_ruleb.py` | `25a6cf9207c311c5ff358258b98a07cc6fe6118ec9a3e2d029d0c42626a881b9` | 568 | 24,547 |
| Promoted rule B stop-code sheet (box copy) | `[operator-staging]/run_ruleb_stopcode_tests.py` | `eb1f848a15593530c62162d4c7d487be9301a50248eac246543b4849610cf30d` | not counted | not counted |

- Relayed only (Mac files, not read by Grokbot): Flight F `M/practice/crash-injection/runs/run-1/REPORT.txt` `67c19b66…f5d3`; Flight G run-2 `M/practice/five-fix-candidate/runs/run-2/REPORT.txt` `491590ed…0f0d`; cand2 promotion smoke run `M/ruleb/promotion-runs/STDOUT.txt` `17f9c920…b940` (logbook entry 61, lines 3009, 3017 and 3036).
- No sealed tag file and no answer key was opened or searched for this sheet.

## 2. The corrected wording the frozen plan requires (line 71 defect)

- **The defect.** The rule B counted capture's line 71 reads "NOT RUN | counted run, G4, G5, sealed held-back set, practice case files: not run", fixed text inside the frozen sheet (QA line 7885; capture `0e8e3b41…783e`, line 71, read on Grokbot's computer). Paddy's word, 14 Dec 2026, 10:03 AM PST: "Log it as a defect, change nothing" (QA line 7885). Read with Paddy's ruling, "counted run" on that line means the G6 counted run on the sealed set, which has not been made (QA line 7885).
- **The requirement.** Paddy, 14 Dec 2026, 11:20 AM PST, answer 10, word for word: "Fix it in the G4 and G6 sheets under a new manifest" (QA line 6855). QA line 7916: "the G4 and G6 sheets carry corrected wording, as new files under a new manifest made before they are run; the frozen counted sheet, its manifest and its capture stay as run." QA line 6440: "The line 71 wording is fixed in the G4 and G6 sheets, which are new files under a new manifest made before they are run (answer 10); the frozen counted sheet is not changed." QA line 7885: "the G4 and G6 sheets carry corrected wording under a new manifest."
- **How the G4 sheet applied it.** Paddy, 14 Dec 2026, 3:10 PM PST, answer 3: "List only what is truly not run, and drop the "counted run, G4" and stale BF-13 wording (my lean)"; accepted at 3:14 PM PST, answer 1: ""G5, sealed held-back set, practice case files: not run" as written in section 7 (my lean)" (G4 sheet-build brief `01f2336b…df3b`, section 7, line 104). The G4 sheet's last NOT RUN item reads "NOT RUN | G5, sealed held-back set, practice case files: not run" (G4 sheet `327c4c73…3ef6`, lines 45 to 53, item at line 52). The frozen rule B sheet still prints the old item "counted run, G4, G5, sealed held-back set, practice case files: not run" (`run_ruleb_stopcode_tests.py` `eb1f848a…f30d`, line 656).
- **The corrected wording of this G6 sheet, locked by Paddy** (Paddy, 19 Dec 2026, 10:48 AM PST, as relayed to Grokbot: Paddy accepted "NOT RUN | sealed held-back set, practice case files: not run by this sheet" as the corrected G6 NOT RUN wording). The wording was drafted by applying the G4 rule "List only what is truly not run" to the state after the G5 freeze (interpretation at drafting; now Paddy's locked wording):

  > **NOT RUN | sealed held-back set, practice case files: not run by this sheet**

  - "counted run, G4, " is dropped, as at G4, because the words "counted run" on line 71 meant the G6 counted run (QA line 7885) and this sheet is that run's sheet.
  - "G5, " is dropped, because the G5 freeze (SB-2) is signed "Paddy Sham", "18 December 2026 4:54PM" (QA lines 8001 and 8002; INDEX row 319).
  - "sealed held-back set" stays, because the G6 counted run on it has not been made (QA line 7885; SB-6 empty, QA lines 8052 to 8063).
  - "practice case files" stays, because this sheet runs none; the practice dry runs were their own steps (Step 8 ruling paper `7b19c385…edc0`, line 69, row 15: "Follow their own steps in the Order").
  - BF-13: the G4 drop of "stale BF-13 wording" concerned item 6 of the frozen sheet's list; this G6 sheet does not repeat that item, and BF-13 appears only in the checklist (section 5, row 6) with its practice evidence (G4 sheet-build brief, line 113).
- **Locked:** this is the corrected G6 wording (Paddy, 19 Dec 2026, 10:48 AM PST, as relayed to Grokbot).

## 3. System under test: the post-cand2 promoted baseline

The cand2 promotion was carried out by Afterstring Builder on Paddy's 1/0 of 9:37 AM PST and Option A of 9:43 AM PST, and reported complete at 9:46 AM PST, 19 Dec 2026 (logbook entry 61, lines 3024 to 3037, relayed).

| # | Part | Path on the Mac | sha256 | State after the cand2 promotion |
|---|---|---|---|---|
| 1 | Rule B stop-code sheet | `M/ruleb/tests/run_ruleb_stopcode_tests.py` | `eb1f848a15593530c62162d4c7d487be9301a50248eac246543b4849610cf30d` | unchanged (entry 61, line 3035) |
| 2 | Rule B recorder (active) | `M/ruleb/recorder/fr_recorder_ruleb.py` | `858f63f60f2783cff08647d27a7ec9218a5e59412dc402a65a27d1a7399145b9` | **changed**: cand2 swapped in; file mode left unchanged (entry 61, line 3034) |
| 3 | Rule B verifier | `M/ruleb/verifier/fr_verify_ruleb.py` | `25a6cf9207c311c5ff358258b98a07cc6fe6118ec9a3e2d029d0c42626a881b9` | unchanged (entry 61, line 3035) |
| 4 | Stand-in gate | `M/stopcode/harness/gate_standin.py` | `13ae1097f5e8e12ff19a2e3b1d1b6fdd00911ace854e9ff1cc47a6a94c2bc31a` | unchanged (entry 61, line 3035; row 300 list, manifest `95784591…ac79`, lines 23 to 28) |
| 5 | Self-test fail stand-in | `M/stopcode/harness/selftest_fail_standin.py` | `ad7139128d5c6ba3eedc2fab533b775dbef0784097cdf8a94551d734a044515f` | unchanged (same) |
| 6 | S1-format writer | `M/recorder/fr_recorder.py` | `c4f4c74cb89017166f023bad078ab7ebfbdf47e7d2c34462367b979743f564de` | unchanged (same) |
| Archive | Prior recorder | `M/ruleb/recorder/archive/fr_recorder_ruleb_v1_43456816.py` | `43456816bcd47885541767e7a573659c330561542347752b4d57267fc8217eee` | archived, mode 444 (entry 61, line 3033) |

- Directory modes restored and confirmed: `M/ruleb/recorder` `0555`; `M/ruleb` `0755` (entry 61, line 3032).
- Frozen QA plan v0.34: `9be828d1000bb7a38aa051420465def49385c42b7044db8be0df792b3d8358f4` (section 1). SB-2 signed at the G5 freeze (QA lines 7993 to 8002).
- INDEX after row 321: `e4628ccae8b3fe1fcc87918e4d01dc65a9206f76c33ba4ff85d5326a99f22bb0` (entry 61, line 3028). Logbook after entry 61: `51bba2626a0f52a4dff6da850d11eea180dd30752cf90c1128389317310804b5`.
- "live" means the label plus a re-hash of the six files against the manifest at the start of each later step, G6 included, a mismatch stopping the step (QA line 7909, answer 1). (interpretation) After the cand2 promotion, the six files' shas are those in the table above, with row 2 at `858f63f6…45b9`; the manifest that records them for G6 is the new G6 manifest (QA lines 6440 and 7916).

## 4. Gate 6 pre-conditions and owner-word slots

### 4a. Owner-word slots

| Slot | What the record says | Slot |
|---|---|---|
| `GR-2` (two sealed tag sha256 numbers) | Flight A kept GR-2 carried to sealed-set prep before Gate 6; the sealed tag files stay unopened until Paddy supplies the two sha256 numbers (Flight A closure `b3bfdc2b…93ea`, lines 65 and 66). QA line 6482: "the tag files are fingerprinted before the hold-path slice runs". | [LOCKED]: Paddy supplied the two tag-file sha256 numbers for the two Flagged sealed cases: `[private-sealed-dir]/[sealed held-back set, private]` `1e7570a8936b86d14fa65fb4ddf648a65771689dddc6796f316039802eee94e7` (HD4) and `[private-sealed-dir]/[sealed held-back set, private]` `1e7570a8936b86d14fa65fb4ddf648a65771689dddc6796f316039802eee94e7` (HD8) (19 Dec 2026, supplied 12:34 PM PST, confirmed 12:37 PM PST, as relayed to Grokbot). Recorded in `GR2_TAG_SHA_RECORD_2026-12-19_grokbot.md` `8e18ffd77b0a0ec07954940243294098798504d2b88399362b3fc288c9455b70`. Both tag files stay outside `[local-repo]`; no seat has opened, read, hashed or guessed their contents. Observation: the two supplied numbers are the same string; no conclusion is drawn from the match. History: at 12:15 PM PST Paddy supplied the sealed cases and key sha256 numbers (`ce130a37…c263`, `31de2838…d7b1`), which are not the tag fingerprints. |
| `F19` (adversarial seat) | Flight A kept F19 carried and open; section 10 stays empty (Flight A closure, lines 70 and 71). QA section 10 (lines 6499 to 6509) is a placeholder with every field empty. | [LOCKED]: Paddy named `Muse` as the F19 (section 10) adversarial seat, pasted words only, with no sealed-set access under PF-7 (Paddy, 19 Dec 2026, 12:12 PM PST, as relayed to Grokbot). Section 10's `Seat named` (Muse) and `Paddy's word, date` (19 Dec 2026, 12:12 PM PST) are settled; `Brief` and `Cases added, with sha` stay open and empty until Paddy runs or closes Muse's route-list check. The frozen QA plan section 10 (lines 6503 to 6508) is not edited by this sheet |
| `K5` (16 GiB capped volume) | Flight A confirmed the K5 method and the size 16 GiB (17,179,869,184 bytes); no volume is created until G6 (Flight A closure, lines 55 and 56). | [LOCKED]: keep the confirmed plan: create the 16 GiB APFS volume (`[capped-test-volume]`, disk image fallback) at Gate 6 start on Paddy's separate 1/0, and remove it on Paddy's word after the counted run; no volume is created until Gate 6 start on Paddy's 1/0 (Paddy, 19 Dec 2026, 12:08 PM PST, as relayed to Grokbot) |

### 4b. External blockers and known limits (Paddy's rulings of 10:48 and 10:52 AM PST folded in)

| Item | Record | Disposition |
|---|---|---|
| Row 3: real gate and SAFE_TRANSITION path, `RC-37` | Step 8: "Defer to before G6, where the real gate exists." (ruling paper, line 45). Paddy, 9:21 AM PST, 19 Dec 2026: Row 3 records the stand-in evidence and stays open until the real Module 4.5 gate exists (entry 61, line 3021). | [LOCKED — NAMED KNOWN LIMIT FOR GATE 6]: re-tested when Module 4.5's real gate exists (Paddy, 19 Dec 2026, 10:52 AM PST, as relayed to Grokbot) |
| Row 5: real witness SSD copy, `RC-14` | Step 8: "Defer to before G6, when a real witness SSD is attached." (ruling paper, line 47). Paddy, 9:21 AM PST: stays open until a real witness SSD is attached (entry 61, line 3021). | [LOCKED — NAMED KNOWN LIMIT FOR GATE 6]: tested when a real witness SSD is attached (Paddy, 19 Dec 2026, 10:52 AM PST, as relayed to Grokbot) |
| `RC-1`, `RC-2` (row 12) | Paddy, 8:12 AM PST: RC-1 and RC-2 recorded as Module 4.5 gate checks (entry 61, line 3004). Flight E: both BLOCKED (Flight E report, lines 53 and 54). | [LOCKED — NAMED MODULE 4.5 GATE LIMITS]: out of Module 4.6 recorder scope for Gate 6 (Paddy, 19 Dec 2026, 10:52 AM PST, as relayed to Grokbot) |
| `T7` (signing) | Flight E: BLOCKED, "Later slice (signing). Not run in slice 1." (Flight E report, line 48). QA line 6198: cases marked "later slice" for a slice not yet built (for example T7 and T9, signing) are excepted from "required". | [LOCKED — NAMED KNOWN LIMIT]: deferred to the later signing slice (Paddy, 19 Dec 2026, 10:52 AM PST, as relayed to Grokbot) |
| Two sha-pinned harnesses: `run_slice1_practice_cases.py` `28b6da3d…a922`, `run_holdpath_flagged_cases.py` `eada9555…5d6` | Paddy's ruling 2 of 9:32 AM PST: both stop until a later manifest updates their pinned sha (manifest `95784591…ac79`, lines 96 to 98 and 130). | [LOCKED — KEPT STOPPED]: kept stopped unless a Gate 6 step needs them (Paddy, 19 Dec 2026, 10:48 AM PST, as relayed to Grokbot) |
| Caveat C2 of the RC-22 reading | Left as an open edge case at 7:55 AM PST (entry 61, line 3046); Flight C note `c20dcd90…6ce5`, line 60: "Edge case only; not tested." | [LOCKED]: accept Caveat C2 as a named recovery edge case under spec v3.7 section 5.4, `### 5.4 Torn-entry framing and recovery` (line 4941), inside section 5, `## 5. Write-ahead rule` (line 4886) (line 4943) and close Row 10 (RC-22) for Gate 6 on the read-only code reading (Paddy, 19 Dec 2026, 12:08 PM PST, as relayed to Grokbot) |

## 5. Gate 6 checklist: the rows carried to before G6, with practice evidence (not counted)

Columns: **Practice evidence (not counted)** lists what Flights C to H and the cand2 smoke run showed; **Gate 6 counted run** is left blank. Practice results are reported apart from the counts and never decide pass or fail (QA line 6196, PF-15). The counted run stays one run (QA line 6439).

| Row | QA line | Item | Paddy's step 8 ruling | Practice evidence (not counted) | Gate 6 counted run (NOT YET RUN — blank result column) |
|---|---|---|---|---|---|
| 3 | 7892 | Real gate and SAFE_TRANSITION, RC-37 | Defer to before G6, where the real gate exists (ruling paper, line 45) | Recorder-side stand-in PASS on the prior recorder and on cand2; real path a named known limit for Gate 6, re-tested when Module 4.5's real gate exists (10:52 AM PST) (Flight H `7006df8d…6dcb`; board roll-up `f46f3ab6…11d8`, section 2) | [blank] |
| 4 | 7893 | Session-start fault window, P-A | Defer to before G6 / later named scenario (ruling paper, line 46) | P-A practice PASS, Linux `fsync` caveat; accepted 8:02 AM PST (Flight D `3e948d23…bb58`, section 4; entry 61, lines 2998 to 3000) | [blank] |
| 5 | 7894 | Real witness SSD copy, RC-14 | Defer to before G6, when a real witness SSD is attached (ruling paper, line 47) | Recorder-side stand-in PASS; real path a named known limit for Gate 6, tested when a real witness SSD is attached (10:52 AM PST) (Flight H; board roll-up, section 2) | [blank] |
| 6 | 7895 | Restart-cause and halt paths: RC-38, RC-46, RC-47, BF-13, RC-18 | Defer to before G6 (SB-6) (ruling paper, line 53) | Flight E: BF-13 PASS, RC-18 PARTIAL, RC-38 FAIL (Flight E report, lines 58 to 60). RC-38, RC-46 and RC-47 gaps fixed and PASS on cand2, real `SIGKILL`, macOS `F_FULLFSYNC`, relayed (Flight G run-2 `491590ed…0f0d`; board roll-up, section 2). BF-13 on cand2 differs by design under F4 (D6) (manifest `95784591…ac79`, line 71) | [blank] |
| 7 | 7896 | RC-36, RC-43 | RC-43 covered by its 108-check runs; RC-36 deferred (ruling paper, line 54); RC-36 credited as covered by the 18 Dec 56-check sheet, practice, not counted (Flight A closure, lines 37 to 39) | As credited; no new run | [blank] |
| 8 | 7897 | Carry copy BF-6: RC-15, RC-42 | Defer to before G6, resolve BF-6 vs L29/L30 (ruling paper, line 55); resolved on paper, RC-15 and RC-42 not marked run (Flight A closure, lines 43 to 46) | Paper reading only | [blank] |
| 9 | 7898 | M1 stranger cases T1 to T8 | Defer to before G6 (SB-6) (ruling paper, line 56) | T0 to T5b, T8 PASS (practice); T1c PARTIAL; T7 BLOCKED (Flight E report, lines 39 to 49); T7 a named known limit deferred to the later signing slice (10:52 AM PST) | [blank] |
| 10 | 7899 | M5 no delete, no rewrite, RC-22 | Defer to before G6 (SB-6) (ruling paper, line 57) | Read-only code reading accepted as Row 10 evidence, 7:55 AM PST (entry 61, lines 2994 and 2995); Caveat C2, left as an open edge case at 7:55 AM PST, accepted as a named recovery edge case under spec v3.7 section 5.4, `### 5.4 Torn-entry framing and recovery` (line 4941), inside section 5, `## 5. Write-ahead rule` (line 4886) (line 4943), and Row 10 (RC-22) closed for Gate 6 on the read-only code reading (Paddy, 19 Dec 2026, 12:08 PM PST, as relayed to Grokbot) | [blank] |
| 11 | 7900 | Torn-entry recovery, T6, T6b | Defer to before G6 (SB-6) (ruling paper, line 65) | T6 PASS, T6b PARTIAL (Flight E report, lines 50 and 51); torn-tail kills 12 of 12 PASS on cand2, relayed (board roll-up, section 2) | [blank] |
| 12 | 7901 | Approval states, T10, T11, RC-1, RC-2 | Defer to before G6; crash tests MUST run for T10 and T11 (OC-13) (ruling paper, line 66) | T10 (K1 to K3) and T11 (K4 to K6) real `SIGKILL` PASS, relayed (entry 61, line 3009; board roll-up, section 2); RC-1, RC-2 BLOCKED, M4.5 gate checks (Flight E report, lines 53 and 54); RC-1 and RC-2 named Module 4.5 gate limits, out of Module 4.6 recorder scope for Gate 6 (10:52 AM PST) | [blank] |
| 13 | 7902 | Outside observer, T13 | Defer to before G6 (SB-6) (ruling paper, line 67) | T13 PARTIAL (Flight E report, line 52) | [blank] |
| 14 | 7903 | Gate-to-recorder interface, RC-39 to RC-41 | Defer to before G6 (SB-6) (ruling paper, line 68) | RC-40, RC-41 PASS; RC-39 PARTIAL (Flight E report, lines 55 to 57) | [blank] |
| Carried A | INDEX row 314 | Unrun published T cases, 5.1 and 5.2 | Defer to before G6 (SB-6) (ruling paper, line 75) | Overlaps rows 9, 11, 12 and 13 (Flight E report, lines 76 to 79) | [blank] |
| Carried B | INDEX row 314 | Unrun non-hold rule checks, 5.7 | Defer to before G6 (SB-6) (ruling paper, line 76) | Overlaps rows 6, 10, 12 and 14 (Capability Sheet, line 55) | [blank] |
| 15 | 7904 | G4, G5, the sealed set, the practice case files | Follow their own steps in the Order (ruling paper, line 69) | G4 run (QA line 6441); SB-2 signed (QA lines 8001 and 8002); sealed set not run | [blank] |

### 5a. Promotion smoke run (practice, not counted)

- cand2 smoke run `M/ruleb/promotion-runs/cand2-smoke-1`: exit 0; `STDOUT.txt` `17f9c920bb49175c2ea28bc253116fb8ad67bd919f0d6cd86622e886d14cb940`, 75 lines, 10,181 bytes; "expectations met: 30 of 30"; C10 RC-45 7 of 7 calls in `F_FULLFSYNC`; 3 of 3 `__pycache__` checks clean (entry 61, line 3036, relayed). This is the promoted rule B stop-code sheet on synthetic records, not the G6 counted run (manifest `95784591…ac79`, line 81).

### 5b. Counted-run rules that govern the G6 result (listed, not applied)

- PF-1 zero bars, each count on its own (QA lines 6167 to 6173); PF-2 no composite score (line 6176); PF-4 reason codes (line 6178); PF-7 a sealed case seen early makes the run INVALID (line 6186).
- PF-9: the counted run needs the floor from the sealed set, 66 cases on Paddy's counts (QA lines 6189 and 6286).
- PF-16 and its v0.18 update: the verdict in SB-6 is FAIL on a PF-4 code failure, a failed T case or RC row, a verifier fault, or a required counted case not run; T10 and T11 are required (QA lines 6197 and 6198).
- EV-0 header, EV-H held-back evidence kept by Paddy outside the afterstring tree, EV-X stops never retried until they pass (QA lines 6403, 6406 and 6411).
- The sealed set and its key stay outside the afterstring tree; no seat reads them; only the sha256 and case count are given to the Operator (QA line 6422, PRE-2).

## 6. Corrected NOT RUN line for this sheet

**NOT RUN | sealed held-back set, practice case files: not run by this sheet**

(Section 2 gives the basis. Paddy accepted this wording as the corrected G6 NOT RUN wording on 19 Dec 2026, 10:48 AM PST, as relayed to Grokbot.)

## 7. Gate 6 / SB-6 sign-off block

The SB-6 block in QA (lines 8052 to 8063) stays empty and is not copied with entries here. This sheet's sign-off block is likewise empty:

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

## 7a. Paddy's rulings folded in (Sat 19 Dec 2026, 10:48 AM, 10:52 AM, 12:08 PM, 12:12 PM, 12:15 PM, 12:34 PM and 12:37 PM PST, as relayed to Grokbot)

| # | Item | Ruling | State |
|---|---|---|---|
| 1 | Corrected G6 NOT RUN wording | Accepted: "NOT RUN \| sealed held-back set, practice case files: not run by this sheet" (10:48 AM PST) | Locked |
| 2 | Two sha-pinned harnesses `run_slice1_practice_cases.py` `28b6da3d…a922`, `run_holdpath_flagged_cases.py` `eada9555…5d6` | Kept stopped unless a Gate 6 step needs them (10:48 AM PST) | Locked |
| 3 | Staging | Paddy ruled that the G6 sheet and prep manifest stay staged on Grokbot's computer while `GR-2`, `F19`, `K5` and any remaining open items wait (10:48 AM PST); after Paddy's tag-file fingerprints of 12:34 PM PST, confirmed 12:37 PM PST, all ten pre-G6 checklist items (D1 to D10) are locked | Locked |
| 4 | Row 3: `RC-37`, real Module 4.5 gate and SAFE_TRANSITION | Named known limit for Gate 6, re-tested when Module 4.5's real gate exists (10:52 AM PST) | Locked |
| 5 | Row 5: `RC-14`, real witness SSD copy | Named known limit for Gate 6, tested when a real witness SSD is attached (10:52 AM PST) | Locked |
| 6 | `RC-1`, `RC-2` | Named Module 4.5 gate limits, out of Module 4.6 recorder scope for Gate 6 (10:52 AM PST) | Locked |
| 7 | `T7` (cryptographic signing) | Named known limit, deferred to the later signing slice (10:52 AM PST) | Locked |
| 8 | D8, `F19` (section 10 adversarial seat) | Kept open until Paddy names a seat (10:52 AM PST). At 12:12 PM PST Paddy named `Muse` as the F19 adversarial seat, pasted words only, no sealed-set access under PF-7. Section 10's `Seat named` (Muse) and `Paddy's word, date` (19 Dec 2026, 12:12 PM PST) are settled; `Brief` and `Cases added, with sha` stay open and empty until Paddy runs or closes Muse's route-list check | [LOCKED] |
| 9 | D7, `GR-2` (two sealed tag sha256 numbers) | No ruling at 10:48 or 10:52 AM PST. At 12:15 PM PST Paddy supplied the sealed cases and key sha256 numbers, not the tag fingerprints (history). At 12:34 PM PST, confirmed 12:37 PM PST, Paddy supplied the two tag-file sha256 numbers, both `1e7570a8936b86d14fa65fb4ddf648a65771689dddc6796f316039802eee94e7` (HD4 and HD8); record `GR2_TAG_SHA_RECORD_2026-12-19_grokbot.md` `8e18ffd77b0a0ec07954940243294098798504d2b88399362b3fc288c9455b70` | [LOCKED] |
| 10 | D9, `K5` (16 GiB capped test-only volume) | Keep the confirmed plan: create the 16 GiB APFS volume (`[capped-test-volume]`, disk image fallback) at Gate 6 start on Paddy's separate 1/0, and remove it on Paddy's word after the counted run; no volume is created until Gate 6 start on Paddy's 1/0 (12:08 PM PST) | [LOCKED] |
| 11 | D10, Caveat C2 of the RC-22 reading (Row 10) | Accept Caveat C2 as a named recovery edge case under spec v3.7 section 5.4, `### 5.4 Torn-entry framing and recovery` (line 4941), inside section 5, `## 5. Write-ahead rule` (line 4886) (line 4943) and close Row 10 (RC-22) for Gate 6 on the read-only code reading (12:08 PM PST) | [LOCKED] |

- Earlier words such as "stays open until the real Module 4.5 gate exists" (entry 61, line 3021) are kept above as the record of the earlier ruling; the 10:52 AM PST rulings govern for Gate 6 (interpretation).
- State after the 12:08 PM PST rulings: only `GR-2` (D7) and `F19` (D8) remain open before filing; `K5` is created at Gate 6 start on Paddy's separate 1/0; SB-6 stays [EMPTY — PADDY ONLY].
- State after the 12:12 PM and 12:15 PM PST rulings: D8 (`F19`) is locked with Muse named. D7 (`GR-2`) stayed open then, because the two numbers supplied at 12:15 PM PST were the sealed cases file and the sealed key, not the two tag files (history).
- State after 12:34 PM and 12:37 PM PST: Paddy supplied and confirmed the two tag-file sha256 numbers, and D7 (`GR-2`) is locked. All ten pre-G6 checklist items (D1 to D10) are locked. This copy of the sheet is the filed-ready copy, prepared with the filed-ready GR-2 record and manifest for Paddy's 1/0 to file the three-file Gate 6 prep packet; whether and when each file is filed is its INDEX row's to say. `K5` volume creation and the Order step (10) counted run stay on Paddy's separate 1/0s. SB-6 stays [EMPTY — PADDY ONLY].

## 8. What this sheet does not do

It runs no case or check, opens no sealed tag file or answer key, fills no SB-6 field, signs no gate, creates no K5 volume, edits no QA plan line, INDEX row, logbook entry, recorder, verifier or harness, and sends nothing. Whether and when this sheet is filed is the INDEX row's to say. Filed rows are never edited.

*G6 sheet. Written on Grokbot's computer, shown to Paddy before filing; whether and when it is filed is the INDEX row's to say. Counsel only. Not a stamp. Seat empty. Paddy holds the 1/0. Grokbot (Operator).*
