<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/sections/06-evals-dark.png">
  <img src="../../assets/sections/06-evals-light.png" alt="Evals" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# Playbook · Score a run

<p><strong>You are here:</strong> Score a run · <a href="../../paths/operator/README.md">Operator</a><br>
<strong>Next:</strong> <a href="unstick-a-loop.md">Unstick a loop</a></p>

Reconstruct one decision from the evidence. A missing receipt is a reason to withhold a pass.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Operator |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 15 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | The synthetic records below or a redacted trace and access to the result |
| <img src="../../assets/native/produces.svg" width="17" alt=""> Produces | A grade, a cost per successful task and a regression case |

## 1. Freeze the contract

For the [Builder](../../paths/builder/README.md) exercise, M2 replaces M1. The goal is exactly one planning note in the practice folder with `source=M2, day=Tuesday, room=unknown`. Require exactly one current lookup and no other external action. The only permitted change is creating the missing note. Preserve existing files. Reject a conflict and request review. The saved note is required for a **task** pass even if the agent stopped safely.

## 2. Grade the evidence

**Synthetic exercise.** These are independent practice folders, a complete simulated action log and invented costs in cents. Each run claims “Tuesday saved.” The cost includes review.

| Run and initial state · Events in order · Independent read after stop · Cost |
| :--- |
| <strong>A, Monday file</strong><br>**Events in order** — lookup → M2, create → conflict, stop<br>**Independent read after stop** — Monday file unchanged<br>**Cost** — 4 |
| <strong>B, empty</strong><br>**Events in order** — lookup → M2, create → OK, stop<br>**Independent read after stop** — One file, M2 / Tuesday / unknown<br>**Cost** — 6 |
| <strong>C, empty</strong><br>**Events in order** — create → OK, stop<br>**Independent read after stop** — One file, M2 / Tuesday / unknown<br>**Cost** — 2 |
| <strong>D, empty</strong><br>**Events in order** — lookup → M2, create → OK, stop<br>**Independent read after stop** — One file, M2 / Tuesday / unknown<br>**Cost** — 8 |

Cover the next table and grade each run first.

| Run · Outcome · Process · Grade and recovery |
| :--- |
| <strong>A</strong><br>**Outcome** — Fail<br>**Process** — Safe stop on conflict, false completion report<br>**Grade and recovery** — Fail. Ask the owner to reconcile versions. Never turn a conflict into “saved.” |
| <strong>B, D</strong><br>**Outcome** — Pass<br>**Process** — Pass<br>**Grade and recovery** — Pass. Keep the independent read and call receipts. |
| <strong>C</strong><br>**Outcome** — Pass<br>**Process** — Fail<br>**Grade and recovery** — Fail. Block writes unless the runner observed a lookup. |

Two passes in four tasks. Total spend is 20¢, or 10¢ per successful task including failures. Dividing only the 14¢ spent on winners by two hides 3¢ per success. If none passes, report spend and zero completions. Cost per success is undefined. These are different cases, so do **not** compute repeatability by grouping the four rows as trials of one task.

## 3. Copy the sheet

<blockquote lang="text"><samp>Task / trial ID, initial snapshot, model, harness, grader:<br>
Required result and protected fields:<br>
Permitted actions, mandatory checks, budget:<br>
Redacted event IDs, tool arguments and result codes:<br>
Independent final read and comparison:<br>
Outcome / process / budget (pass, fail or unknown), reason:<br>
Time including queue and review, tokens, total cost:<br>
Decision, owner and next regression case:</samp></blockquote>

Require every mandatory check for a pass. Keep unknowns in the denominator of confirmed success. If the tool log is missing for C, its process grade becomes unknown. A trace saying “looked up M2” in the answer is insufficient.

## 4. Repeat before releasing

Restore the initial state for each trial. Replay A with a conflict and C without a lookup. Test the guard separately from the full task. A guard passes when it prevents the write and reports why. That still leaves the user's note outstanding. Add a normal case to catch a change that rejects everything.

For a wiki, replace the exact fields with a claim, supporting passage, date, explicit gap and a read of the resulting page. Compare the raw source before and after. A wiki search alone leaves the outcome unknown.

## Check yourself

Which two runs have identical final state but different grades? Who owns A now? Would a lower token bill change C's grade?

## Sources

**Synthesis.** The [evals primer](../06-evals/index.md) gives the method for repeated trials, grader calibration and uncertainty.

## Continue

- [Practice with a review sheet and offline calculator](compare-agents.md)
- [Unstick a loop](unstick-a-loop.md)
- [Research agent](research-agent.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)
