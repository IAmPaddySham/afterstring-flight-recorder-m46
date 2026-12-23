# Release manifest: Afterstring Module 4.6 Flight Recorder

> **Status addendum — 23 December 2026 (updating dated 19 December 2026 release notes below)**
>
> The original 19 December 2026 text below is kept verbatim as dated history.
>
> References below to **"SB-6 not yet signed"** were superseded when Paddy Sham signed **SB-6 = 1** for Module 4.6 on **21 December 2026 at 6:59 AM PST**, anchored publicly in Paddy Sham's Module 4.5 release write-up: https://www.onebyzero.io/blog/module-45-fail-close-runtime-governor-gate-6-closed-an-earlier-yes-is-not-an-endless-one-let-it-stay-
>
> References below to **"The Governor is not built yet"** were superseded when **Module 4.5 Fail-Close Runtime Governor (v1.0.0)** completed Gate 6 (one blind counted run on 66/66 sealed cases, closed by Paddy Sham's Human Kernel `1/0` on 21 December 2026 at 3:16 PM PST) and was published at https://github.com/IAmPaddySham/afterstring-governor-m45 (commit `7ab4721f40fb29afcd41eb430dc7c70f7597891c`; X Article: https://x.com/i_am_Paddy_Sham/status/2135186389570580943).
>
> Neither Module 4.6 nor Module 4.5 claims independent verification, FAA/EASA approval, or DO-178C certification.

---

Every file in this repository except this manifest and `SHA256SUMS`, with its SHA-256. `SHA256SUMS` covers every file except itself, this manifest included. From the repository root, `sha256sum -c SHA256SUMS` (or `shasum -a 256 -c SHA256SUMS`) checks all of them.

Status of this release: **Bench-Certified With Named Known Limits; SB-6 not yet signed.** Recorder-only bench certification; not a combined Module 4.5 + Module 4.6 pass.

Code (`code/`) is licensed under the Apache License 2.0 (`LICENSE`). Documents, records and journals are licensed under CC BY 4.0 (`LICENSE-DOCS`). See `NOTICE`.

## 1. Files in this repository

### 1.1 Documents

| File | SHA-256 | Note |
|---|---|---|
| `README.md` | `09dbd6dfaaf130af486397f08fec10e6bd2f7aa8c3a59407fe3d3b537841ac3e` | Front door |
| `PLAIN_LANGUAGE.md` | `7121c92e1cbb7e7eda92f45755e1922c098e476b0236893aa4b24e0a28196fcb` | Plain-language guide |
| `CLAIMS_AND_LIMITS.md` | `b6a9d01bb72a15a823ade9c0df37058e32ac946c6081f1bffe464969c886de1e` | What is shown on the bench, and what is not claimed yet |
| `ARTICLE.md` | `347034fa20c1602bf6a4596c04c1032400e668e5054c9aa25b7fee23839e316f` | Design-intent note. Public-form copy of the local draft `ARTICLE_DRAFT_flight-recorder-design-intent_grokbot.md`, SHA-256 `48a7bcb6a3db80599b249539787f71e397a05c64037975d46ea12abd0e152a30`; the draft's opening reading block, marked "remove before posting", is left out, and a 2-line dated "Historical pre-G0 design-intent note" header is added at the top; the article text itself is unchanged |
| `LICENSE` | `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` | Apache-2.0 legal code, byte-identical to `LICENSE` in `afterstring-citation-screen` |
| `LICENSE-DOCS` | `9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411` | CC BY 4.0 legal code, byte-identical to `LICENSE-DOCS` in `afterstring-citation-screen` |
| `NOTICE` | `a44b4254ad2f19a1f31fc74a4b048e75630c1e7505bdf5d9aff8fce0dab22cfa` | Copyright and licence notice, in the form used by `afterstring-citation-screen` |
| `CITATION.cff` | `6fa763cf2dc9df645e90036f025fde33e7c96a8ecb9f91d992334868d1353ea7` | Citation file; date-released 2026-12-19 |

### 1.2 Code (byte-identical)

| File | SHA-256 | Note |
|---|---|---|
| `code/fr_recorder_ruleb.py` | `858f63f60f2783cff08647d27a7ec9218a5e59412dc402a65a27d1a7399145b9` | Promoted recorder (`cand2`) |
| `code/fr_verify_ruleb.py` | `25a6cf9207c311c5ff358258b98a07cc6fe6118ec9a3e2d029d0c42626a881b9` | Promoted verifier |
| `code/archive/fr_recorder_ruleb_v1_43456816.py` | `43456816bcd47885541767e7a573659c330561542347752b4d57267fc8217eee` | Archived prior recorder |
| `code/run_gate6_step2_counted.py` | `054389c6cec4e47ba7d0af0d53f07563d2816896e4924b7b623cb8cd8387c44a` | Counted-run bench driver. **Disclosure:** lines 40 and 41 hold two hard-coded local folder paths from the Mac bench run (the project papers folder and the recorder project folder under the local home folder), and lines 6 and 42 name the capped test volume used for that run. Kept unchanged so this hash stays checkable; they are local folder names, not addresses anyone can open |
| `code/g6_crash_child.py` | `8acf2d1855cf4105c114bb0ca786ff9600ca18d0fe37afa6ec4505a60af1d8f8` | Crash-child helper |

### 1.3 Records (public-form copies)

| Public file | SHA-256 (public copy) | Local original | SHA-256 (local original) |
|---|---|---|---|
| `records/G6_SHEET.md` | `ac48021853859743b0cf822aa88dd0caf7f0079399957ec979491ea95fbae322` | `G6_SHEET_2026-12-19_m46-flight-recorder-gate6_grokbot.md` | `a15a7bb721f71f41c465ea80530e87bd6c190adf7f3fe44777a67ecd5bb28dcc` |
| `records/MANIFEST_gate6-prep.md` | `0a8490cda7642416d6e41d787444fc25f0d4d4f46dc420b8b9a85c0f415db602` | `MANIFEST_2026-12-19_m46-gate6-prep_grokbot.md` | `66b8d158cebb19ff17a84a4b02197030d31ecbcccd9dc5aed0a01f3214775473` |
| `records/EVIDENCE_step2-nonsealed-counted-run.md` | `375d9e9fad6572aba17f54064cf03995b4bfe2b1c6d34292ced292c8c18c3eef` | `EVIDENCE_2026-12-19_m46-gate6-step2-nonsealed-counted-run_grokbot.md` (INDEX row 325) | `119a2f5fd4670b789247649d9f60cf76342e22590669c59fab63767760cbf759` |
| `records/REPORT_step2-counted-run.md` | `d70510116551cd44c98688ab579fe346fbe35dd5c3e250452efe6e1c3f13757c` | `REPORT.md` (counted-run output) | `817eb331d911a5b84dd329b0e539a063591c3eb9d90de4798eed625b981ced73` |
| `records/SB6_TEMPLATE.md` | `7541247eb8825f480211a7f05c79755d80a6fadaa77fbad92eaa70eb462d5670` | `SB6_TEMPLATE_2026-12-19_m46-recorder-bench-closeout_grokbot.md` (INDEX row 326) | `cfab5086ba93d47174ec22b3586e26f4a93cfcdedae7113ed3396410b1cb6ee8` |

Each public-form copy adds a one-line header naming its original and replaces local paths, folder names, volume names and private sealed-set file names with placeholders (`[local-repo]`, `[operator-staging]`, `[capped-test-volume]`, `[private-sealed-dir]`, `[sealed held-back set, private]`). Nothing else is changed.

### 1.4 Journals

| File | SHA-256 | Note |
|---|---|---|
| `journals/JOURNAL_2026-12-12_operator-deep-journal.md` | `ec3680880795741db4f6de7c6f0f41b017331786fe5b6fad7ac9c2f9d4f914e6` | Byte-identical to the local original |
| `journals/JOURNAL_2026-12-14_operator-deep-journal-public.md` | `97ea7e9175294eb1156531e9fb8fa4f8fb054500d2ee9f4ecbbe14a2fddb5694` | Byte-identical to the local original |
| `journals/PUBLIC_JOURNAL_2026-12-18_deep-reflection-live-timeline.md` | `b40f3909faf39104166a7fffdcac1c16ae8a1886172d9e152aa3cc3ae9152bf2` | Public-form copy of `PUBLIC_JOURNAL_2026-12-18_m46-deep-reflection-live-timeline_grokbot.md`, SHA-256 `cc862e434ec77e284779ec55dd03fb0b331c2c61441a9065af6f2551ff73de87`; one sealed-set file name replaced, plus the one-line header |

## 2. Records cited by hash only (not published)

| Local record | Full SHA-256 | Why it stays local |
|---|---|---|
| Frozen QA plan v0.34, `QAPLAN_2026-12-17_m45-m46-frozen-qa-plan_v0.34-DRAFT_grokbot.md` | `9be828d1000bb7a38aa051420465def49385c42b7044db8be0df792b3d8358f4` | Combined Module 4.5 + 4.6 working plan (8,099 lines); carries local paths and sealed-set file names; cited by hash in the records |
| Counted-run `SUMMARY.json` | `6c88087e5c47af618463c5a7048fa9e3e8682f1668900d72cf395f9a23f63497` | The byte original carries many local paths; its observed results are published in the report and evidence record |
| Local project logbook after entry 64, `LOGBOOK_2026-12-10_m46-project-logbook_grokbot.md` | `56d2f8eba18511ca3d7179a91e48e0a7307572c167b7819fc60f5896f3904790` | Internal diary record; carries local paths and private-folder references |
| Counted-run `transcript.txt` | `774293023e22d20b3e5a59ec0ff4ee19c0a730b0521d399169535f29a534bafe` | Run transcript; stays local |

## 3. Not in this repository

- The Module 4.5 Governor code (not built yet; held, as stated in `afterstring-reachability-governor-c3`).
- The sealed held-back set, its answer key and its tag files, and any private receipt about them.
- The 19 December diary journal and the local logbook.
- Any local path to private folders, model weights, keys or credentials.

## 4. SB-6

Every SB-6 sign-off field stays `[EMPTY — PADDY ONLY]`. Nothing in this repository signs, scores or closes any gate.
