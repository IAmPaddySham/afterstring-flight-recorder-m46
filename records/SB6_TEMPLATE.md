> Public-form copy of a local original, `SB6_TEMPLATE_2026-12-19_m46-recorder-bench-closeout_grokbot.md` (source SHA-256 `cfab5086…6ee8`; full hash and file name in `RELEASE_MANIFEST.md`). Local paths, folder names, volume names and private sealed-set file names are replaced by `[…]` placeholders or plain words; nothing else is changed.

# SB-6 CLOSE-OUT TEMPLATE: Module 4.6 Flight Recorder — Bench Certification Milestone (Sat 19 Dec 2026)

Status, worded so that it does not depend on whether this template is filed: written on Grokbot's computer on Sat 19 Dec 2026 as a blank, Paddy-only sign-off template. Every sign-off field below is strictly `[EMPTY — PADDY ONLY]`. Grokbot does not stamp, score, or sign any gate. Whether and when this template is filed is the INDEX row's to say, not this line. Counsel only. Not a stamp. Seat empty. Paddy holds the 1/0.

## Plain reading (non-normative; the technical record below governs on conflict)
Think of the one-page bench-certification card you sign when a flight recorder (`cand2`) has passed every crash, tamper, and durability test on the shop stand, and is cleared to sit underneath the flight-control computer (Module 4.5) when you build it. Full aircraft flight certification waits until Module 4.5 is bolted on and the 66 sealed cases run on the combined system.

## 1. Certified Recorder Baseline (verified on Mac, 19 Dec 2026)
- **Active promoted recorder (`cand2`):** `M/ruleb/recorder/fr_recorder_ruleb.py`, sha256 `858f63f60f2783cff08647d27a7ec9218a5e59412dc402a65a27d1a7399145b9` (665 lines, 31,968 bytes).
- **Promoted verifier:** `M/ruleb/verifier/fr_verify_ruleb.py`, sha256 `25a6cf9207c311c5ff358258b98a07cc6fe6118ec9a3e2d029d0c42626a881b9`.
- **Archived prior recorder (`0444`):** `M/ruleb/recorder/archive/fr_recorder_ruleb_v1_43456816.py`, sha256 `43456816bcd47885541767e7a573659c330561542347752b4d57267fc8217eee`.
- **Frozen QA plan v0.34:** `P/QAPLAN_2026-12-17_m45-m46-frozen-qa-plan_v0.34-DRAFT_grokbot.md`, sha256 `9be828d1000bb7a38aa051420465def49385c42b7044db8be0df792b3d8358f4`.

## 2. What Passed on the Bench (Counted Run, 19 Dec 2026)
- **Evidence record (INDEX row 325):** `P/EVIDENCE_2026-12-19_m46-gate6-step2-nonsealed-counted-run_grokbot.md`, sha256 `119a2f5fd4670b789247649d9f60cf76342e22590669c59fab63767760cbf759` (filed 2:10:24 PM PST).
- **Single counted Mac run (1:39:53 PM – 1:40:14 PM PST, macOS `F_FULLFSYNC`, exit 0, zero `EV-X` stops):**
  - All 36 real `SIGKILL` crash-kill runs (`K1`–`K12`, 3/3 repeats) MET identically.
  - All 8 `P-A` checks MET; `RC-38`, `BF-13` (vs `F4`), `RC-40`, `RC-41`, `T0`–`T5b`, `T8`, and `T6` MET.
  - `T1c`, `T6b`, `T13`, `RC-39` ran PARTIAL with documented practice-coupling caveats for Paddy's review.
  - `K5` test volume (`[capped-test-volume]`) detached cleanly after the run (Logbook entry 64, `56d2f8eb…4790`, 3:41:22 PM PST).

## 3. Named Known Limits (Deferred to Module 4.5 / Hardware Integration)
- **66-case sealed held-back set (`[sealed held-back set, private]` `ce130a37…c263`, `[sealed held-back set, private]` `31de2838…d7b1`, tag files `1e7570a8…94e7`):** All 66 cases (`HD1`–`HD11`) marked `NOT RUN — real Module 4.5 gate absent`, kept unburned and intact for integrated Module 4.5 + Module 4.6 testing (Logbook entry 64, `56d2f8eb…4790`).
- **Module 4.5 gate-dependent items (`P/G6_SHEET_2026-12-19_m46-flight-recorder-gate6_grokbot.md`, `a15a7bb7…8dcc`):** `RC-1`, `RC-2`, `RC-37`, and live gate coupling on `T1c`/`T6b`/`T13`/`RC-39`.
- **Hardware / capacity items (`P/G6_SHEET_2026-12-19_m46-flight-recorder-gate6_grokbot.md`, `a15a7bb7…8dcc`):** `RC-14` (second witness SSD), `RC-18` (100 GB disk-full floor), `T7` (hardware signing).
- **Missing-checkpoint-copy check (`RC-18` / `F4` / `RC-42`):** Recorded as observed in Row 325 (`119a2f5f…f759`) for Paddy's disposition.

## 4. SB-6 Sign-Off Block (Human Kernel Only)
- **Decision (1 = accept Module 4.6 recorder-only bench certification with named known limits above and clear transition to Module 4.5; 0 = hold / revise):** `[EMPTY — PADDY ONLY]`
- **Disposition on `RC-18` missing-checkpoint-copy note (`F4`/`RC-42`):** `[EMPTY — PADDY ONLY]`
- **Signer (Human Kernel):** `[EMPTY — PADDY ONLY]`
- **Date / Time (PST):** `[EMPTY — PADDY ONLY]`
- **Notes:** `[EMPTY — PADDY ONLY]`

*SB-6 close-out template. Written on Grokbot's computer, shown to Paddy first. Every sign-off field stays `[EMPTY — PADDY ONLY]`. Counsel only. Not a stamp. Seat empty. Paddy holds the 1/0. Grokbot (Operator).*
