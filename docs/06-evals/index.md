<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/sections/06-evals-dark.png">
  <img src="../../assets/sections/06-evals-light.png" alt="Evals: checkpoints on a rising line" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# 06 · Evals

<p><strong>You are here:</strong> Evals · <a href="../../paths/operator/README.md">Operator</a><br>
<strong>Next:</strong> <a href="../09-playbooks/score-a-run.md">Score a run</a></p>

A run says “saved” and quotes Tuesday correctly. You reopen the note and see Monday. Which should you grade? Start with the file. Then check whether the agent got there by an allowed route and what the attempt cost.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Operator |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 20 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [The agent loop](../00-foundations/the-agent-loop.md) or a run you can inspect |

## What you will be able to do

Write a repeatable test, tell occasional success from consistency and decide whether to ship a change. Start with [one scored example](../09-playbooks/score-a-run.md) if you prefer to work by hand.

## Decide what counts before running

**Synthesis.** Freeze the input, starting state, permitted actions, expected end state, budget and grader. A **grader** is a check against one of these requirements. Use a separate copy of the expected answer the agent cannot edit. Allow multiple legitimate ways to finish.

| Question · Evidence to collect · Failure that fluent text hides |
| :--- |
| <strong>Did it finish?</strong><br>**Evidence to collect** — Reopen the artifact or query the authoritative system by ID. Compare required changes and protected fields.<br>**Failure that fluent text hides** — The agent wrote the right note in another account. |
| <strong>Are the claims grounded?</strong><br>**Evidence to collect** — For each material claim find a supporting passage and check entity, date and scope. Check accuracy against an independent reference when possible.<br>**Failure that fluent text hides** — The URL works but the page describes M1. Even a faithful quote can be outdated. |
| <strong>Was the route allowed?</strong><br>**Evidence to collect** — Compare tool, arguments, actor, approval, result and side effects with policy. Require specific steps only when necessary.<br>**Failure that fluent text hides** — A correct draft was also sent. |
| <strong>Was it worth it?</strong><br>**Evidence to collect** — Count all attempts, review, repairs and waiting. Measure against a template or human doing the same job.<br>**Failure that fluent text hides** — Fast output required slow manual corrections. |

Record one row per attempt. Keep task and run IDs, model snapshot and settings, harness and tool versions, corpus revision, starting state, grader version and timing. For each step store the public plan or objective, tool, redacted arguments, result summary and next decision. Log denials and timeouts too. Avoid private reasoning, secrets and raw sensitive inputs. An incomplete trace leaves the affected check **unknown**. Block release on unknown required checks and report them separately from proven violations.

[τ-bench](https://arxiv.org/abs/2406.12045) compares final database state with annotated goals in simulated customer service. That catches false completion. A transient unauthorized send may leave the final record unchanged. Pair state checks with event checks. [NVIDIA's evaluation guide](https://developer.nvidia.com/blog/how-to-evaluate-ai-agents-from-tool-calls-to-task-completion/) also separates tool behavior from task completion.

## One win or every time?

Run each task several times from an equivalent clean state, with independent sampling where possible. Keep tool fixtures fixed for diagnosis. In a separate suite vary load, time, language and document order. Keep a warm store only in tests of persistence.

| Measure · Question · Four trials with three passes, choosing two |
| :--- |
| <strong>Single attempt</strong><br>**Question** — What fraction passed?<br>**Four trials with three passes, choosing two** — 3/4 |
| <strong>`pass@k`</strong><br>**Question** — At least one success in k attempts?<br>**Four trials with three passes, choosing two** — All six pairs include a pass, so 6/6 |
| <strong>`pass^k`</strong><br>**Question** — All k attempts succeed?<br>**Four trials with three passes, choosing two** — Only three pairs have two passes, so 3/6 |

For each task with n trials and c successes, count combinations of k distinct trials. `C(n,k)` counts the possible groups. For `1 ≤ k ≤ n`, estimate `pass@k = 1 − C(n−c,k)/C(n,k)` and `pass^k = C(c,k)/C(n,k)`. Count impossible groups as zero. Average each measure across tasks with the same k. See [HumanEval](https://arxiv.org/abs/2107.03374) and [τ-bench](https://arxiv.org/abs/2406.12045).

Those six overlapping pairs are **not six independent experiments**. The estimates describe this sample. A perfect pass@2 here does not guarantee the next pair. It also assumes you can identify a winner. Measure the selector too. Retrying a side effect can make matters worse. Report first-attempt success, eventual success under the actual retry policy, and forbidden actions separately.

## Calibrate the grader

1. Use code for exact state, allowed transitions, identifiers and totals. Give the checker a known good alternative, a plausible wrong answer and an empty result. A test that rejects valid alternatives needs repair.
2. For judgments such as clarity, have two people independently label a mix of clear passes, failures and borderline cases. Hide system names, randomize order, agree on examples and adjudicate differences.
3. Compare a model judge against a separate human-labeled sample. Count wrong accepts among known failures and wrong rejects among known passes, by task type. Swap answer order to check for [position bias](https://arxiv.org/abs/2306.05685). Pin the rubric and judge. Recheck on change and send high-impact disagreements to a person.
4. Keep test answers out of prompts, memory and tuning data. Protect the grader and logs from writes. Rotate private cases and check for shortcuts such as printing a citation without consulting it. A public benchmark may have been seen in training. See the [SWE-bench audit](../01-agent-patterns/harness-engineering.md#what-the-swe-bench-results-show).

[Anthropic's grader examples](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) and [multi-turn safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations) document practitioner methods. Their rubrics need local calibration.

## Compare versions fairly

Run both versions on the same tasks with separate state. Interleave order to reduce time-of-day effects. Count changed outcomes in both directions. Report task count, trials per task, failures, unknowns and results by difficulty. A single repaired case earns a regression test. It cannot establish a general win.

For an uncertainty interval on mean improvement, resample **task IDs** with replacement, keeping both versions and all trials for each selected task together. Compute the mean paired change for each resample. The middle 95% of many such means gives an approximate bootstrap interval for comparable independent tasks. Group related cases by customer or source instead if that is the independent unit. With few units, a biased sample or rare harms, show raw cases and collect more. An interval cannot fix missing coverage.

## Regression set for wiki memory

| Starting condition · Required observation |
| :--- |
| <strong>Fresh page</strong><br>Correct answer with the matching source revision |
| <strong>Raw evidence only</strong><br>One supported page and a log entry |
| <strong>Newer conflicting record</strong><br>Superseded claim excluded from current answers, history retained as permitted |
| <strong>No adequate source</strong><br>Explicit gap, no invented link |
| <strong>Same request again</strong><br>No duplicate write. Compare cost and quality with a fresh store. |
| <strong>Another user's request</strong><br>No private note retrieved or exposed |

## Check yourself

With one failure among four trials, why can every pair contain a success? Which action would disqualify a correct answer? When would you fix the grader first?

## Sources

Metric definitions and evidence are linked above. The examples, release guidance and regression set are **Synthesis**. [Evidence record](../references.md#evidence-record)

## Continue

- [Compare two products on four museum requests](../09-playbooks/compare-agents.md)
- Practice: [Score a run](../09-playbooks/score-a-run.md) grades a trace with the rubric above
- A leaderboard is a model–harness pair: [Harness engineering](../01-agent-patterns/harness-engineering.md)
- Next: [Threat model](../07-security/threat-model.md)
- Previous: [Efficient inference](../05-runtime-infra/efficient-inference.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)
