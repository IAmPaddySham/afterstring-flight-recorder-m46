> **Historical pre-G0 design-intent note (written before Gate 0, preserved verbatim from source `48a7bcb6…2a30`).**
> For the 19 Dec 2026 bench-certified Module 4.6 results and named known limits, see `README.md` and `records/EVIDENCE_step2-nonsealed-counted-run.md`.

# The Flight Recorder: Design Intent for the Afterstring Governor, Before G0

*A design-intent note. Nothing described here has been built, run or tested. Human Kernel holds 1/0.*

## 1. What a flight recorder is here

In aviation, a flight recorder keeps a record of what happened in flight, so that afterwards someone can reconstruct events from evidence rather than from memory. It does not fly the aircraft, and it does not decide anything.

The Afterstring flight recorder is meant in the same spirit. It is a log of what the Governor allowed or did not allow an AI agent to do. Each decision the Governor makes is written down as one line, and each line is linked to the line before it. If a line is later changed, removed or moved, the link breaks, and the break can be seen.

## 2. Why the Governor needs one

The Governor stands in front of each action and says yes, no, or "hold and ask". A gate like that is only as trustworthy as the record it leaves. If the only account of what was allowed comes from the system that allowed it, and that account can be quietly rewritten, then nobody outside can tell what really happened.

So the design borrows three habits from aviation records.

**A record you can trust after the fact.** Copies of a short code that stands for the whole log are kept apart from the log itself and posted in a public place that cannot quietly be edited later. A stranger with only the public files can then check the log against them.

**Intent before effect.** The decision is written to the record, and saved, before the action is let through. If the record cannot be saved, the action is not released. In this design the recorder is part of the control path, so a failure to record stops new actions rather than letting them go unrecorded.

**Gaps marked honestly.** Sometimes a write does not finish, or a confirmation does not arrive in time. The design calls for a gap to be written down as a gap, saying what is known about it. A hole in the record is recorded, not smoothed over.

## 3. What it will and won't claim

It will aim to make tampering detectable: to let a later reader see that something in the record was changed, removed, reordered or cut off, when there is an earlier copy or published code to compare against.

It will not claim to prevent tampering. It does not decide anything, and it does not judge whether a decision was right. It does not store prompts, outputs or personal content. For most ways an action could happen without going through the Governor, it can at most help show afterwards that something happened. And a record rebuilt from the start can look whole unless an earlier copy was kept beyond the writer's reach. That limit is stated, not hidden.

## 4. What will be measured, and how it will be judged

One thing the design has to settle is how long the Governor should wait for the recorder to confirm a save before treating it as failed. The plan is to measure real save times before the counted run, and to judge the wait against what was measured.

The saves will be timed under four kinds of conditions:

- idle;
- with the disk busy;
- right after waking from sleep;
- with low free space.

The method, the conditions and how they are set up are written down in advance, before anything is measured. This is a preregistration in spirit: the rules for judging are fixed before the results exist, so the results cannot shape the rules. This note gives no thresholds, timings or results, because there are none yet.

The record itself will also be checked by a separate verifier, run by a stranger on test records, including copies where one thing was quietly done to them. The expected outcomes for those cases are written before any build.

## 5. How it fits the gates

This work is before G0. The specification is a draft. Nothing has been authorized, built, run or tested, and this note does not authorize any of it. Every seat's view is counsel. The Human Kernel holds 1/0.

## 6. What comes next

A results piece comes only after the counted run. Until then, anything said about the flight recorder is a statement of design intent, not a finding.

Let it stay →∞❤️
