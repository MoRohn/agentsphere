<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/orchestration-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/orchestration-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/orchestration-dark.svg">
  <img src="../../assets/diagrams/orchestration-light.svg" alt="A lead agent writes a plan. Three phases each contain workers. Results combine at the end." width="100%">
</picture>
</p>

<p>
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# Orchestration

<p><strong>You are here:</strong> Orchestration · <a href="../../paths/operator/README.md">Operator</a><br>
<strong>Next:</strong> <a href="../01-agent-patterns/harness-engineering.md">Harness engineering</a></p>


One agent writes the plan. Other agents do slices of it. Something combines the slices into one result. That is the whole pattern. The rest is discipline.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Operator |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 20 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [ReAct and plan-and-execute](../01-agent-patterns/react-and-plan-execute.md) |

## What you will be able to do

- Compare a pipeline, a fan-out, and a lead/worker plan.
- Restate the Claude Managed Agents claim without adding features the post did not state.
- List what you need to see in the logs before you trust a multi-agent run.

## Three shapes

| Shape · How work moves · Use it when |
| :--- |
| <strong>**Pipeline**</strong><br>**How work moves** — A, then B, then C. Each reads the previous artifact.<br>**Use it when** — The steps are different jobs: research, then draft, then review |
| <strong>**Fan-out**</strong><br>**How work moves** — Several agents take independent slices, then a merge<br>**Use it when** — The slices do not need each other |
| <strong>**Lead / worker**</strong><br>**How work moves** — A lead writes a phased plan. Workers run inside phases. The lead merges.<br>**Use it when** — The plan itself is a decision, and later phases depend on earlier ones |

Fan-out inside a phase, and a pipeline across phases, is the picture in the diagram. Worker names on that diagram are illustrative. They are not a product's roster.

A lead, a phase, and a merge are a control-loop choice. The survey's name for that runtime, and for the five parts around it, is [harness engineering](../01-agent-patterns/harness-engineering.md).

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-orchestration-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-orchestration-wide.svg">
  <img src="../../assets/native/flow-orchestration-wide.svg" alt="Lead agent writes the plan · Phase 1: map · Worker A: billing · Worker B: access · Phase 3: check · Combine the results" width="100%">
</picture>

## What the post actually says

[@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655) announced that Claude Managed Agents dynamic workflows were available in public beta (per post, 2026-10-09). The post's description of the mechanism is one sentence: a lead agent writes a plan that runs across many agents in phases, combining the results at the end.

For the independently located product documentation and a pause that can look like completion, see [Managed workflows](../08-case-studies/managed-workflows.md).

> [!NOTE]
> **Per post.** "Public beta" is the post's maturity label. Treat the feature as something to read in current product docs before you depend on it. The pattern (lead, phases, merge) is what this page teaches. The product is one reported implementation.

## What has to be true for the pattern to work

| Requirement · If it is missing |
| :--- |
| <strong>The plan is visible</strong><br>You cannot tell a thoughtful phase from a swarm |
| <strong>Each phase has an input and an output artifact</strong><br>Workers overwrite each other in prose |
| <strong>Later phases can read earlier artifacts</strong><br>The check phase argues from memory of a chat it did not see |
| <strong>The merge is a step with an owner</strong><br>Two drafts remain two drafts |
| <strong>Contradictions are in the merge notes</strong><br>The final voice averages them into a confident error |
| <strong>Each worker has a narrow tool set</strong><br>A "research" worker can still delete the repo |
| <strong>The trajectory is kept per worker</strong><br>A wrong final answer has no author |

## Does the split pay for itself?

[Anthropic's production report](https://www.anthropic.com/engineering/multi-agent-research-system) describes parallel searches for broad research questions with substantial token overhead. [Kim et al.](https://arxiv.org/abs/2512.08296) found different effects on decomposable reasoning and sequential planning. [MAST](https://arxiv.org/abs/2503.13657) documents coordination and verification failures in annotated traces. These findings can coexist. Independent searches can overlap in time. Workers waiting for the same missing decision cannot.

**Synthesis.** Try a single agent first, then parallel tool calls with one decision maker. Add specialist loops only when each branch needs its own sequence of choices. Give each worker a question, allowed sources, private scratch space, deadline and a return format such as claim, passage, revision and uncertainty. Share a read-only task snapshot and a total budget. Put one owner in charge of writes.

For example, two workers can independently check a product's billing page and its access policy. If both cite the same announcement, count one source. On a conflict, compare dates and plan scope. If a branch times out, mark the gap. Let the supervisor dispatch another worker only for a named missing fact with time left. Measure supported claims, duplicate reads, unresolved conflicts, elapsed time including merge, and spend against the simpler runs.

## What to ask of a hosted version

If a vendor offers this shape, the questions are about visibility:

- Can you read the plan the lead wrote, before the workers run?
- Can you see each phase boundary and each worker's artifact?
- Can you stop between phases?
- Is the merge a diff you can review?
- What is the budget, and which agent spent it?

A final answer alone makes it difficult to locate a bad handoff.

## Check yourself

1. What does the lead do, and what does it hand off?
2. Which sentence in the post is the entire mechanism?
3. Why keep a trajectory per worker?

## Sources

- [@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655) — 2026-10-09. Public beta, lead agent, phases, combined results. Per post.
- Synthesis: the pipeline / fan-out / lead table, and the visibility questions. They are this guide's reading of the pattern, not extra product claims.

## Continue

- The runtime this plan sits in: [Harness engineering](../01-agent-patterns/harness-engineering.md)
- Case study: [Managed workflows](../08-case-studies/managed-workflows.md)
- Next: [Cloud and local](../05-runtime-infra/cloud-and-local.md)
- Previous: [Creative toolkits](../03-prompting-skills/creative-toolkits.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)
