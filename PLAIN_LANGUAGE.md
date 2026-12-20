# Plain language: the Module 4.6 flight recorder

## What Module 4.6 is

In an aircraft, the flight recorder does not fly the plane. It writes down what happened, so that afterwards anyone can rebuild events from the record instead of from memory. Module 4.6 is that recorder for the Afterstring Governor. It writes each decision as one line, and each line is linked to the line before it. If a line is changed, removed or moved, the link breaks and the break can be seen.

On a factory line, it is the batch record and the inspection stamp: the part is not released on someone's word, but on a record that can be checked later.

## What passed on the bench

On 19 December 2026 the recorder was put through one counted bench run on the Mac. The recorder process was killed without warning, with a real `SIGKILL`, at 12 points, 3 times each: all 36 crash-kill runs were met, and the repeats were identical. Tamper checks, chain checks and the save-to-disk checks listed in the records were met. Four checks ran PARTIAL, and one checkpoint-copy check was recorded as not met against an earlier expectation, for Paddy to rule on. The full table is in [`records/REPORT_step2-counted-run.md`](records/REPORT_step2-counted-run.md).

In aviation terms: the recorder has passed its bench certification.

## Why Module 4.5 comes next

The Governor (Module 4.5) is the flight-control computer: it decides whether an action is allowed, blocked or flagged. The recorder writes down those decisions. The Governor is not built yet. So the checks that need a real gate, and the live coupling between gate and recorder, wait until Module 4.5 is built and wired to the recorder.

Bench-certifying the recorder before building the Governor is the right order: the Governor is never tested without a proven recorder underneath.

## Why the 66 sealed cases stay sealed

The 66 sealed held-back cases were written as one road test for the Governor and the recorder together. Every answer in the sealed set is a gate decision: allowed, blocked or flagged. Running them on the recorder alone would need a stand-in gate or guesswork, and would use up a one-shot test. So all 66 stay sealed, marked `NOT RUN — real Module 4.5 gate absent`, until Module 4.5 exists.

## What is not signed

The SB-6 sign-off block is blank. Only Paddy signs it. This release says: **Bench-Certified With Named Known Limits; SB-6 not yet signed.**

Let it stay →∞❤️
