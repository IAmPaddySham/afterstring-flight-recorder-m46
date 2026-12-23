# Afterstring — Module 4.6 Flight Recorder (Bench-Certified With Named Known Limits; SB-6 Not Yet Signed)

> **Status addendum — 23 December 2026 (updating dated 19 December 2026 release notes below)**
>
> New to all of this? Start with [`PLAIN_LANGUAGE.md`](PLAIN_LANGUAGE.md).
>
> The original 19 December 2026 text below is kept verbatim as dated history.
>
> References below to **"SB-6 not yet signed"** were superseded when Paddy Sham signed **SB-6 = 1** for Module 4.6 on **21 December 2026 at 6:59 AM PST**, anchored publicly in Paddy Sham's Module 4.5 release write-up: https://www.onebyzero.io/blog/module-45-fail-close-runtime-governor-gate-6-closed-an-earlier-yes-is-not-an-endless-one-let-it-stay-
>
> References below to **"The Governor is not built yet"** were superseded when **Module 4.5 Fail-Close Runtime Governor (v1.0.0)** completed Gate 6 (one blind counted run on 66/66 sealed cases, closed by Paddy Sham's Human Kernel `1/0` on 21 December 2026 at 3:16 PM PST) and was published at https://github.com/IAmPaddySham/afterstring-governor-m45 (commit `7ab4721f40fb29afcd41eb430dc7c70f7597891c`; X Article: https://x.com/i_am_Paddy_Sham/status/2135186389570580943).
>
> Neither Module 4.6 nor Module 4.5 claims independent verification, FAA/EASA approval, or DO-178C certification.

---

Repository: `afterstring-flight-recorder-m46`. New to all of this? Start with [`PLAIN_LANGUAGE.md`](PLAIN_LANGUAGE.md). The claim-by-claim statement is [`CLAIMS_AND_LIMITS.md`](CLAIMS_AND_LIMITS.md).

## Plain reading

Think of a flight recorder that has passed every check on the shop bench: crash kills, tamper checks, chain checks and save-to-disk durability. It is ready to sit under the flight-control computer, the Governor (Module 4.5). The Governor is not built yet, so the combined flight test, including the 66 sealed held-back cases, has not been flown. The sign-off block, SB-6, is still blank and is Paddy's alone.

## Status

**Bench-Certified With Named Known Limits; SB-6 not yet signed.**

This is a recorder-only (bench) certification. It is **not** a combined Module 4.5 + Module 4.6 pass, and it claims none.

## What passed on the bench

One counted Mac bench run, 19 December 2026, 1:39:53 PM to 1:40:14 PM PST, under macOS `F_FULLFSYNC`, finished with status COMPLETED and no `EV-X` stop ([`records/REPORT_step2-counted-run.md`](records/REPORT_step2-counted-run.md); [`records/EVIDENCE_step2-nonsealed-counted-run.md`](records/EVIDENCE_step2-nonsealed-counted-run.md)).

- All 36 real `SIGKILL` crash-kill runs (`K1` to `K12`, 3 repeats each) were MET, with identical repeats.
- All 8 `P-A` checks MET; `RC-38`, `BF-13` (scored against `F4`), `RC-40`, `RC-41`, `T0` to `T5b`, `T8` and `T6` MET.
- `T1c`, `T6b`, `T13` and `RC-39` ran PARTIAL, with the practice caveats recorded beside each row.
- `RC-18`: chain verification fails as expected (MET); the missing last checkpoint copy was NOT MET against the prior-recorder self-test expectation, and is recorded for Paddy's disposition.
- Scoring and the verdict are Paddy's in SB-6, which stays `[EMPTY — PADDY ONLY]`.

## Code in this repository

| File | SHA-256 | Note |
|---|---|---|
| `code/fr_recorder_ruleb.py` | `858f63f60f2783cff08647d27a7ec9218a5e59412dc402a65a27d1a7399145b9` | The promoted recorder (`cand2`), byte-identical. Its header still calls it a candidate. |
| `code/fr_verify_ruleb.py` | `25a6cf9207c311c5ff358258b98a07cc6fe6118ec9a3e2d029d0c42626a881b9` | The promoted separate verifier, byte-identical. |
| `code/archive/fr_recorder_ruleb_v1_43456816.py` | `43456816bcd47885541767e7a573659c330561542347752b4d57267fc8217eee` | The archived prior recorder, byte-identical. |
| `code/run_gate6_step2_counted.py` | `054389c6cec4e47ba7d0af0d53f07563d2816896e4924b7b623cb8cd8387c44a` | The counted-run bench driver, byte-identical. **Disclosure:** lines 40 and 41 hold two hard-coded local folder paths from the Mac bench run, and lines 6 and 42 name the capped test volume used for that run. They are kept so the hash of the driver that ran stays checkable. They are local folder names, not addresses anyone can open. |
| `code/g6_crash_child.py` | `8acf2d1855cf4105c114bb0ca786ff9600ca18d0fe37afa6ec4505a60af1d8f8` | The crash-child helper, byte-identical. |

All code uses the Python standard library only.

## Named known limits (deferred)

- **66 sealed held-back cases:** all 66 (`HD1` to `HD11`) are `NOT RUN — real Module 4.5 gate absent`, and stay unburned for integrated Module 4.5 + Module 4.6 testing.
- **Module 4.5 gate:** `RC-1`, `RC-2`, `RC-37`, and live gate coupling on `T1c`, `T6b`, `T13` and `RC-39`.
- **Hardware and capacity:** `RC-14` (second witness SSD), `RC-18` (100 GB disk-full floor, NOT RUN), `T7` (hardware signing).
- **SB-6:** not yet signed; every SB-6 field is `[EMPTY — PADDY ONLY]` ([`records/SB6_TEMPLATE.md`](records/SB6_TEMPLATE.md)).

## What is in this repository

- **Read first:** `README.md`, `PLAIN_LANGUAGE.md`, `CLAIMS_AND_LIMITS.md`, `ARTICLE.md` (the design-intent note, written before G0).
- **Code:** `code/`, as listed above.
- **Records:** `records/G6_SHEET.md`, `records/MANIFEST_gate6-prep.md`, `records/EVIDENCE_step2-nonsealed-counted-run.md`, `records/REPORT_step2-counted-run.md`, `records/SB6_TEMPLATE.md`. These are public-form copies of local originals: local paths, volume names and private sealed-set file names are replaced by placeholders, and each carries a one-line header with the original's short hash.
- **Journals:** `journals/`, three public journals from 12, 14 and 18 December 2026.
- **Housekeeping:** `RELEASE_MANIFEST.md`, `SHA256SUMS` (written last, covering every file but itself), `LICENSE` (Apache-2.0, code), `LICENSE-DOCS` (CC BY 4.0, documents), `NOTICE`, `CITATION.cff`.
- **Cited by hash only, not included:** the frozen QA plan v0.34, the counted-run `SUMMARY.json`, and the local logbook. See `RELEASE_MANIFEST.md`.

## Check the files

From the repository root:

```
sha256sum -c SHA256SUMS
```

or, on macOS, `shasum -a 256 -c SHA256SUMS`.

## Licence

Code (`code/`) is licensed under the Apache License 2.0 (`LICENSE`). Documents, records and journals are licensed under Creative Commons Attribution 4.0 International (`LICENSE-DOCS`). See `NOTICE`.

Let it stay →∞❤️
