> Public-form copy of a local original, `MANIFEST_2026-12-19_m46-gate6-prep_grokbot.md` (source SHA-256 `66b8d158…5473`; full hash and file name in `RELEASE_MANIFEST.md`). Local paths, folder names, volume names and private sealed-set file names are replaced by `[…]` placeholders or plain words; nothing else is changed.

# MANIFEST: Gate 6 prep, the Module 4.6 G6 certification sheet and its baselines (Sat 19 Dec 2026)

Status, worded so that it does not depend on whether the manifest is filed: this manifest was written on Grokbot's computer on Sat 19 Dec 2026 (kept staged on Paddy's ruling of 10:48 AM PST; after Paddy's rulings of 12:12 PM and 12:15 PM PST, D8 F19 is locked; after Paddy's tag-file fingerprints of 12:34 PM PST, confirmed 12:37 PM PST, D7 GR-2 is locked and all ten pre-G6 items D1 to D10 are locked, section 4). Filing is only on Paddy's 1/0. Creates no K5 volume (waits on a separate 1/0 at Gate 6 start). Promotes nothing. Runs nothing, opens no sealed tag file or answer key, fills no SB-6 field, and signs no gate. Whether and when this manifest is filed is the INDEX row's to say, not this line. Counsel only. Not a stamp. Seat empty. Paddy holds the 1/0.

Author: Grokbot (Operator), on Grokbot's computer. Every factual sentence names its artifact (a file and sha256, with line numbers, an INDEX row, a logbook line, or a relayed run record named as relayed); anything else is marked "(interpretation)". No Mac call was made for this manifest. Paths: `P/` is `[local-repo]/council/inbox/projects/2026-12-07-modules-4.5-4.6/`; `M/` is `[local-repo]/projects/m46-flight-recorder/`.

## Plain reading (non-normative; the technical text below governs on conflict)

Think of the serial-number list that is sealed to the certification flight card before the aircraft is released to fly. This list names the new Gate 6 card by its fingerprint, names the recorder now in the active bay and the frozen paperwork it rests on, records the owner's calls already made on the known limits and the harnesses, and lists the owner's calls that still wait. Nothing on this list releases the aircraft. Where this reading and the technical text differ, the technical text governs and the difference is a defect to log.

## 1. Basis

- Frozen QA plan v0.34, line 7916, Paddy, 14 Dec 2026, 11:20 AM PST, answer 10: "Fix it in the G4 and G6 sheets under a new manifest"; "the G4 and G6 sheets carry corrected wording, as new files under a new manifest made before they are run; the frozen counted sheet, its manifest and its capture stay as run."
- QA line 6440: "The line 71 wording is fixed in the G4 and G6 sheets, which are new files under a new manifest made before they are run (answer 10)". QA line 6855 quotes answer 10.
- Order step (10), the G6 counted run (SB-6), is on Paddy's separate word (QA lines 6440 and 6441).
- "live": each later step, G6 included, starts with a re-hash of the six files against the manifest, a mismatch stopping the step (QA line 7909).

## 2. The Gate 6 prep packet files

| File | Path on Grokbot's computer | sha256 | Lines | Bytes |
|---|---|---|---|---|
| G6 certification sheet (filed-ready copy), INDEX row 323 | `[operator-staging]/G6_SHEET_2026-12-19_m46-flight-recorder-gate6_grokbot.md` | `a15a7bb721f71f41c465ea80530e87bd6c190adf7f3fe44777a67ecd5bb28dcc` | 174 | 29,333 |
| GR-2 tag sha256 record (filed-ready copy), INDEX row 322 | `[operator-staging]/GR2_TAG_SHA_RECORD_2026-12-19_grokbot.md` | `8e18ffd77b0a0ec07954940243294098798504d2b88399362b3fc288c9455b70` | 41 | 4,853 |

- Filing order: INDEX row 322 the GR-2 tag sha256 record, INDEX row 323 the G6 certification sheet, INDEX row 324 this manifest; this manifest cites the two earlier filed-ready copies and does not cite its own sha256.
- Mac path on filing: `P/G6_SHEET_2026-12-19_m46-flight-recorder-gate6_grokbot.md`; the GR-2 record: `P/GR2_TAG_SHA_RECORD_2026-12-19_grokbot.md`; this manifest: `P/MANIFEST_2026-12-19_m46-gate6-prep_grokbot.md` (interpretation: the naming follows the filed papers' form, e.g. INDEX row 321).
- The sheet carries the corrected NOT RUN line "NOT RUN | sealed held-back set, practice case files: not run by this sheet" (sheet, sections 2 and 6), accepted by Paddy as the corrected G6 NOT RUN wording (Paddy, 19 Dec 2026, 10:48 AM PST, as relayed to Grokbot).
- If Paddy changes the sheet, its sha256 changes and this manifest is remade before filing (interpretation, from QA line 7916: the manifest is made before the sheets are run).

## 3. Frozen baselines

| Baseline | sha256 | Source |
|---|---|---|
| Frozen QA plan v0.34 after SB-2 | `9be828d1000bb7a38aa051420465def49385c42b7044db8be0df792b3d8358f4` | box copy `[operator-staging]/QAPLAN_v0.34_post_sb2.md`, 8,099 lines, 1,458,938 bytes |
| Active promoted recorder `M/ruleb/recorder/fr_recorder_ruleb.py` (cand2) | `858f63f60f2783cff08647d27a7ec9218a5e59412dc402a65a27d1a7399145b9` | logbook entry 61, line 3034 (relayed); box copy `[operator-staging]/fr_recorder_ruleb_cand2.py`, same sha |
| Archived prior recorder `M/ruleb/recorder/archive/fr_recorder_ruleb_v1_43456816.py` | `43456816bcd47885541767e7a573659c330561542347752b4d57267fc8217eee` | logbook entry 61, line 3033 (relayed) |
| Promoted verifier `M/ruleb/verifier/fr_verify_ruleb.py` | `25a6cf9207c311c5ff358258b98a07cc6fe6118ec9a3e2d029d0c42626a881b9` | logbook entry 61, line 3035; box copy `[operator-staging]/fr_verify_ruleb.py`, same sha |
| `M/ruleb/tests/run_ruleb_stopcode_tests.py` | `eb1f848a15593530c62162d4c7d487be9301a50248eac246543b4849610cf30d` | logbook entry 61, line 3035 |
| `M/stopcode/harness/gate_standin.py` | `13ae1097f5e8e12ff19a2e3b1d1b6fdd00911ace854e9ff1cc47a6a94c2bc31a` | manifest `95784591…ac79`, line 26 |
| `M/stopcode/harness/selftest_fail_standin.py` | `ad7139128d5c6ba3eedc2fab533b775dbef0784097cdf8a94551d734a044515f` | manifest `95784591…ac79`, line 27 |
| `M/recorder/fr_recorder.py` | `c4f4c74cb89017166f023bad078ab7ebfbdf47e7d2c34462367b979743f564de` | manifest `95784591…ac79`, line 28 |
| cand2 promotion manifest (INDEX row 321) | `95784591b2f9c7e15e2b8b20a6e45855980da6fa3ededefce8eaef861ad5ac79` | box copy, 137 lines, 22,592 bytes |
| INDEX after row 321 | `e4628ccae8b3fe1fcc87918e4d01dc65a9206f76c33ba4ff85d5326a99f22bb0` | box copy, 332 lines, 411,776 bytes |
| Logbook after entry 61 | `51bba2626a0f52a4dff6da850d11eea180dd30752cf90c1128389317310804b5` | box pull-back, 3,056 lines, 825,943 bytes |
| Promotion smoke run `M/ruleb/promotion-runs/STDOUT.txt` | `17f9c920bb49175c2ea28bc253116fb8ad67bd919f0d6cd86622e886d14cb940` | logbook entry 61, line 3036 (relayed), 30 of 30 |

## 4. Pre-G6 decision checklist for Paddy (each its own choice; QA line 7915, "Rule on the list row by row"), with Paddy's rulings of 10:48 AM and 10:52 AM PST folded in

| # | Decision | Record | State |
|---|---|---|---|
| D1 | Corrected G6 NOT RUN wording "NOT RUN \| sealed held-back set, practice case files: not run by this sheet": accepted (Paddy, 19 Dec 2026, 10:48 AM PST, as relayed to Grokbot) | G6 sheet, section 2; QA lines 6440, 6855, 7885, 7916; G4 rule in G4 sheet-build brief `01f2336b…df3b`, line 104 | [LOCKED] |
| D2 | Row 3 (`RC-37`, real Module 4.5 gate and SAFE_TRANSITION): ruled a named known limit for Gate 6, re-tested when Module 4.5's real gate exists (Paddy, 19 Dec 2026, 10:52 AM PST, as relayed to Grokbot) | Step 8 ruling paper, line 45; entry 61, line 3021 | [LOCKED] |
| D3 | Row 5 (`RC-14`, real witness SSD copy): ruled a named known limit for Gate 6, tested when a real witness SSD is attached (Paddy, 19 Dec 2026, 10:52 AM PST, as relayed to Grokbot) | Step 8 ruling paper, line 47; entry 61, line 3021 | [LOCKED] |
| D4 | `RC-1`, `RC-2`: ruled named Module 4.5 gate limits, out of Module 4.6 recorder scope for Gate 6 (Paddy, 19 Dec 2026, 10:52 AM PST, as relayed to Grokbot) | entry 61, line 3004 | [LOCKED] |
| D5 | `T7` (cryptographic signing): ruled a named known limit, deferred to the later signing slice (Paddy, 19 Dec 2026, 10:52 AM PST, as relayed to Grokbot) | Flight E report, line 48; QA line 6198 | [LOCKED] |
| D6 | Two sha-pinned harnesses `run_slice1_practice_cases.py` `28b6da3d…a922` and `run_holdpath_flagged_cases.py` `eada9555…5d6`: kept stopped unless a Gate 6 step needs them (Paddy, 19 Dec 2026, 10:48 AM PST, as relayed to Grokbot) | manifest `95784591…ac79`, ruling 2, lines 96 to 98 and 130 | [LOCKED] |
| D7 | `GR-2`: Paddy supplied the two tag-file sha256 numbers for the two Flagged sealed cases: `[private-sealed-dir]/[sealed held-back set, private]` `1e7570a8936b86d14fa65fb4ddf648a65771689dddc6796f316039802eee94e7` (HD4) and `[private-sealed-dir]/[sealed held-back set, private]` `1e7570a8936b86d14fa65fb4ddf648a65771689dddc6796f316039802eee94e7` (HD8) (19 Dec 2026, supplied 12:34 PM PST, confirmed 12:37 PM PST, as relayed to Grokbot). Recorded in `GR2_TAG_SHA_RECORD_2026-12-19_grokbot.md` `8e18ffd77b0a0ec07954940243294098798504d2b88399362b3fc288c9455b70`. Both tag files stay outside `[local-repo]`; no seat has opened, read, hashed or guessed their contents. Observation: the two supplied numbers are the same string; no conclusion is drawn from the match. History: at 12:15 PM PST Paddy supplied the sealed cases and key sha256 numbers (`ce130a37…c263`, `31de2838…d7b1`), which are not the tag fingerprints. | Flight A closure `b3bfdc2b…93ea`, lines 65 and 66; QA lines 6285, 7191 and 7193; GR-2 record `8e18ffd77b0a0ec07954940243294098798504d2b88399362b3fc288c9455b70` | [LOCKED] |
| D8 | `F19`: kept open until Paddy names a seat (Paddy, 19 Dec 2026, 10:52 AM PST, as relayed to Grokbot). At 12:12 PM PST Paddy named `Muse` as the F19 (section 10) adversarial seat, pasted words only, no sealed-set access under PF-7. Section 10's `Seat named` (Muse) and `Paddy's word, date` (19 Dec 2026, 12:12 PM PST) are settled; `Brief` and `Cases added, with sha` stay open and empty until Paddy runs or closes Muse's route-list check. The frozen QA plan section 10 is not edited | Flight A closure, lines 70 and 71; QA lines 6499 to 6509 | [LOCKED] |
| D9 | `K5`, 16 GiB capped test-only volume: ruled to keep the confirmed plan: create the 16 GiB APFS volume (`[capped-test-volume]`, disk image fallback) at Gate 6 start on Paddy's separate 1/0, and remove it on Paddy's word after the counted run; no volume is created until Gate 6 start on Paddy's 1/0 (Paddy, 19 Dec 2026, 12:08 PM PST, as relayed to Grokbot) | Flight A closure, lines 55 and 56 | [LOCKED] |
| D10 | Caveat C2 of the RC-22 reading (Row 10): ruled to accept Caveat C2 as a named recovery edge case under spec v3.7 section 5.4, `### 5.4 Torn-entry framing and recovery` (line 4941), inside section 5, `## 5. Write-ahead rule` (line 4886) (line 4943) and close Row 10 (RC-22) for Gate 6 on the read-only code reading (Paddy, 19 Dec 2026, 12:08 PM PST, as relayed to Grokbot) | entry 61, line 3046 | [LOCKED] |

- Staging history: Paddy ruled that the G6 sheet and this manifest stay staged on Grokbot's computer while `GR-2`, `F19`, `K5` and any remaining open items wait (Paddy, 19 Dec 2026, 10:48 AM PST, as relayed to Grokbot). After Paddy's rulings of 12:08 PM PST on D9 and D10, only `GR-2` (D7) and `F19` (D8) remain open before filing. After the 12:12 PM PST ruling, D8 is locked (Muse named). After the 12:15 PM PST message, D7 stayed open (history). After Paddy supplied the two tag-file sha256 numbers at 12:34 PM PST and confirmed them at 12:37 PM PST, D7 is locked, and all ten pre-G6 items (D1 to D10) are locked. The three-file Gate 6 prep packet (`GR2_TAG_SHA_RECORD_2026-12-19_grokbot.md`, the G6 sheet, and this manifest) is prepared as filed-ready copies on Grokbot's computer for Paddy's 1/0 to file onto the Mac; whether and when each file is filed is its INDEX row's to say. Filing promotes nothing, runs nothing, creates no `K5` volume (`K5` is created at Gate 6 start on Paddy's separate 1/0), opens no sealed file, and signs no gate (the Order step (10) counted run is on Paddy's separate 1/0); SB-6 stays [EMPTY — PADDY ONLY].

## 5. Filing (only on Paddy's 1/0)

- Filing order: three add-only rows at the end of the main table, after row 321 (line 321), before the blank line 322 (INDEX `e4628cca…2bb0`): INDEX row 322 the GR-2 tag sha256 record `8e18ffd77b0a0ec07954940243294098798504d2b88399362b3fc288c9455b70`, INDEX row 323 the G6 certification sheet `a15a7bb721f71f41c465ea80530e87bd6c190adf7f3fe44777a67ecd5bb28dcc`, and INDEX row 324 this manifest. Under the standing rule of 14 Dec 2026, 1:15 PM PST, the exact as-filed row text is shown to Paddy verbatim before filing.
- (interpretation) The row order follows the dependency order: the GR-2 record cites neither other packet file, the G6 sheet cites the filed-ready GR-2 record, and this manifest cites both, so no hash is circular.
- No G6 run is authorized by filing. The G6 counted run is Order step (10), on Paddy's separate word (QA lines 6440 and 6441).
- Line 3 convention: the cand2 promotion manifest (INDEX row 321, `95784591…ac79`) has a line 3 worded so it does not depend on whether the file is filed ("Whether and when this manifest is filed is the INDEX row's to say, not this line"), and row 321 ends "Filed on Paddy's 1/0." The Flight A closure paper (row 320) instead has a filed-state line 3. In the earlier staged drafts, line 3 of each of the three packet files carried draft-stage status wording, which filing would have made out of date. In these filed-ready copies, line 3, the closing section and the footer of each of the three files follow the row 321 filing-independent wording, so each line stays true both before and after the Mac write. Any such change alters the sha256, so the exact filed-ready copies, their sha256s and the verbatim INDEX rows 322 to 324 are shown to Paddy before any Mac write. The INDEX rows reflect these filed-ready sha256s.

## 6. What this manifest does not do

It promotes nothing, runs nothing, counts nothing, creates no K5 volume, opens no sealed tag file or answer key, fills no SB-6 field, signs no gate, edits no baseline file, and sends nothing. Whether and when this manifest is filed is the INDEX row's to say. Filed rows are never edited.

*Gate 6 prep manifest. Written on Grokbot's computer, shown to Paddy before filing; whether and when it is filed is the INDEX row's to say. Counsel only. Not a stamp. Seat empty. Paddy holds the 1/0. Grokbot (Operator).*
