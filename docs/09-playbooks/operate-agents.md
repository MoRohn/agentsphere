<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/cloud-vs-local-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/cloud-vs-local-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/cloud-vs-local-dark.svg">
  <img src="../../assets/diagrams/cloud-vs-local-light.svg" alt="Local and cloud topologies" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Playbook · Operate agents

<p><strong>You are here:</strong> Operate agents · <a href="../../paths/operator/README.md">Operator</a> · <a href="../../paths/power-user/README.md">Power user</a><br>
<strong>Next:</strong> <a href="review-a-gateway.md">Review a gateway</a></p>


Place three tasks. One local, one cloud, one you deliberately do not automate yet.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Operator, Power user |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 45 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Cloud and local](../05-runtime-infra/cloud-and-local.md) and [orchestration](../04-multi-agent/orchestration.md) |
| <img src="../../assets/native/produces.svg" width="17" alt=""> Produces | A one-page placement note a teammate can argue with |

[@ryancarson](https://x.com/ryancarson/status/2108286700468191266) argues that per-seat local licenses fall behind cloud agents, and says not to build your own code factory (per post). This playbook uses the decision table from the concept page, which is synthesis. You can finish the playbook and still disagree with the post.

## 1. Write down the three tasks

Use real work. If you have none handy, these stand in:

| Task | Shape |
| --- | --- |
| A | Fix a typo and a test in a private repo, this afternoon |
| B | Migrate a dull API across twenty call sites, review tomorrow |
| C | Design the memory layout for a research agent your team will use all quarter |

## 2. Score each task

Copy the table. Fill it with "local," "cloud," or "a person."

| Question · A · B · C |
| :--- |
| <strong>How long will it run?</strong><br>**A** — ____<br>**B** — ____<br>**C** — ____ |
| <strong>Can this repo sit on someone else's machine?</strong><br>**A** — ____<br>**B** — ____<br>**C** — ____ |
| <strong>What will you review: live steps, or a diff?</strong><br>**A** — ____<br>**B** — ____<br>**C** — ____ |
| <strong>Does anyone else need the same setup?</strong><br>**A** — ____<br>**B** — ____<br>**C** — ____ |
| <strong>Are you trying to learn the loop, or to ship the change?</strong><br>**A** — ____<br>**B** — ____<br>**C** — ____ |

A typical, defensible outcome, not a required one:

| Task · Placement · Why this guide would defend it |
| :--- |
| <strong>A</strong><br>**Placement** — Local<br>**Why this guide would defend it** — Short, private, you are in the loop. A cloud run is ceremony |
| <strong>B</strong><br>**Placement** — Cloud<br>**Why this guide would defend it** — Long, mechanical, the review artifact is a branch |
| <strong>C</strong><br>**Placement** — A person, with a local scratch agent<br>**Why this guide would defend it** — The deliverable is a schema. Buying a factory does not write your rules |

## 3. If you chose cloud, write the handoff

Include these items in the handoff.

- Goal and done-when.
- Repo and branch policy.
- Tools the run may use.
- What it must not touch.
- Where the log will be in the morning.

If the work splits, name phases before you name agents. A lead that writes that plan is the pattern in [orchestration](../04-multi-agent/orchestration.md). Whether your vendor matches the Claude Managed Agents post is a docs check, not something this playbook can promise.

## 4. If you chose local, write the boundary

- Which keys are in the environment.
- Whether the agent can push.
- Where the trace goes.
- The stop condition, including a budget.

A local license per person is what the post criticizes. A local loop with a written stop condition is still the right instrument for task A. The post does not contain a counterexample that makes task A cheaper in a cloud queue.

## 5. Say what you will not build

List the factory pieces you are buying or skipping: queue, sandbox, scoped credentials, eval harness, merge bot. Skipping them is allowed. Forgetting that they exist is how a weekend prototype becomes an unowned production path.

## Rehearse a release

**Synthesis.** Use [the four meeting runs](score-a-run.md) if you have no service yet. Name a release owner and the person who handles blocked notes. Give both a copy of the last approved configuration. A paper rehearsal prepares the decision. It cannot demonstrate a deployed control.

1. Pin the model, instructions, tools, data revision, worker image and grader. Define success, maximum review queue, latency and cost limits with the owner before testing. Block on any unauthorized write or missing mandatory evidence.
2. Replay failures in an isolated folder. Change the source revision, deny lookup and interrupt after save. Confirm that a restart neither duplicates the note nor reports a conflict as success. Repeat from a stale session too. [Anthropic's April postmortem](https://www.anthropic.com/research/april-23-postmortem) describes a quality bug that surfaced in stale sessions despite other testing.
3. Deploy read-only to a test queue. Compare proposed results against manual work. Once the controls pass, allow a small approved cohort with review before writes. Segment the [metrics](../05-runtime-infra/cloud-and-local.md#measure-the-queue-as-well-as-the-model) by version and provider. Alert the owner on a breach.
4. Practice rollback. Stop intake, disable writes, reconcile in-flight IDs, restore the previous compatible version and replay a known-good task. Check saved records separately. A software rollback cannot unsend a message.
5. Record continue, hold or revert with evidence and next review date. Repeat when provider behavior, permissions, data sources or prices change.

**Example economics, invented values.** Over one batch, $6 for calls including retries, $4 allocated infrastructure and maintenance, and 30 minutes of review at $20/hour cost $20. Eight verified completions cost $2.50 each. If the same eight take 45 minutes manually at that rate, manual work costs $15. Hold deployment unless another measured benefit covers the gap. Do not count unresolved tasks as saved labor.

## Check yourself

1. Which of your three tasks is local because of secrecy or length, and which because you are learning?
2. What has to be on a cloud handoff that a chat message usually omits?
3. What did the post not measure?

## Sources

- [@ryancarson](https://x.com/ryancarson/status/2108286700468191266) — the argument, per post.
- Placements and the handoff list are synthesis.

## Continue

- [Review a gateway](review-a-gateway.md)
- [Evals](../06-evals/index.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)
