# Claims and limits: Module 4.6 flight recorder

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

Status: **Bench-Certified With Named Known Limits; SB-6 not yet signed.** Observed results only; scoring and the verdict are Paddy's in SB-6.

## Shown on the bench (one counted Mac run, 19 Dec 2026)

| Claim | Evidence |
|---|---|
| All 36 real `SIGKILL` crash-kill runs (`K1` to `K12`, 3 repeats each) MET, repeats identical | `records/REPORT_step2-counted-run.md`, counted results table |
| All 8 `P-A` checks MET | same table, row 4 |
| `RC-38`, `BF-13` (vs `F4`), `RC-40`, `RC-41`, `T0` to `T5b`, `T8`, `T6` MET | same table |
| The run finished with status COMPLETED and no `EV-X` stop; baselines unchanged after the run | `records/REPORT_step2-counted-run.md`, "EV-X stops", "Baselines after the run" |
| The promoted recorder is `cand2`, sha256 `858f63f6…45b9`; the verifier is `25a6cf92…81b9` | `records/SB6_TEMPLATE.md`, section 1 |

## Recorded, but not a clean MET

| Item | State |
|---|---|
| `T1c`, `T6b`, `T13`, `RC-39` | PARTIAL, as in practice; caveats recorded beside each row; live gate coupling waits on Module 4.5 |
| `RC-18` missing last checkpoint copy (`F4` / `RC-42` note) | NOT MET against the prior-recorder self-test expectation; recorded for Paddy's disposition |

## Not claimed yet

| Item | Why it waits |
|---|---|
| A combined Module 4.5 + Module 4.6 pass | Module 4.5 is not built |
| The 66 sealed held-back cases (`HD1` to `HD11`) | `NOT RUN — real Module 4.5 gate absent`; kept unburned |
| `RC-1`, `RC-2`, `RC-37` | Module 4.5 gate checks |
| `RC-14` second witness SSD | needs real hardware |
| `RC-18` 100 GB disk-full floor | NOT RUN; never a pass |
| `T7` hardware signing | deferred to the later signing slice |
| SB-6 sign-off | not yet signed; every field `[EMPTY — PADDY ONLY]` |
| Independence | one person, Paddy, is both the author and the decider; not claimed |

Nothing here is a safety guarantee or a rate. It is what one counted bench run showed on this build.
