<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/operator-route-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/operator-route-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/operator-route-dark.svg">
    <img src="../../assets/diagrams/operator-route-light.svg" alt="Run it for a team: place the run, orchestrate, score outcome trace and cost, and put a person before the write." width="100%">
  </picture>
</p>

<p>
  <a href="README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# Operator

<p><strong>You are here:</strong> Operator · <a href="README.md">Operator</a><br>
<strong>Next:</strong> <a href="../../docs/05-runtime-infra/cloud-and-local.md">Cloud and local</a></p>


You run agents for other people. This path is the practical side: where a job runs, how several agents share a plan, how you notice the work got worse, what a success costs, and what you will not let the agent do alone. A score here is a written pass or fail, not a feeling.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Operator |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | A few sittings. The placement note and the score sheet are the artifacts |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | A [Builder](../builder/README.md) agent, a hosted product, or the synthetic practice runs below |

A score that names only the model is unfinished. The harness is part of the result: what the run could see, which tools it could call, and which checks ran.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-operator-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-operator-wide.svg">
  <img src="../../assets/native/flow-operator-wide.svg" alt="Place · Orchestrate · Score · Secure" width="100%">
</picture>

## First shift

No team yet? Use the [four practice runs](../../docs/09-playbooks/score-a-run.md). Grade them blind, calculate total cost per success and write a release decision. Then practice the [rollout drill](../../docs/09-playbooks/operate-agents.md#rehearse-a-release). These cases include an unchecked write. Keep the candidate in a private test folder until the gate blocks it. Record the failed task even when a guard worked correctly.

For your own service, start with a queue owner, an approved data boundary and a manual way to finish. Compare against that manual baseline. Verify a stop and a rollback before granting writes. Continue to Power user when another person can reproduce your grade and exercise the stop without you.

## Who this is for

People who keep agents running. You care about a teammate who was not in the room: they should be able to read your placement note and your score sheet and argue with them. Tuning a stuck loop one edit at a time, and designing a custom multi-agent workflow, is the [Power user](../power-user/README.md) guide. Here you put the run somewhere, watch it, and gate it.

## What you will be able to do

- Place a real task on cloud, local, or a named hosted product, and say which harness part it will stress.
- Draw a lead, three phases, and a merge.
- Score one trajectory on outcome, the steps, and cost.
- Read a trace as the observation you actually have: plan line, tool name, result, next decision.
- Name the threats in your own stack, and point at the human gate before a write lands.

## Further practice

| Order · Open · You can leave when |
| :--- |
| <strong>1</strong><br>**Open** — [Harness engineering](../../docs/01-agent-patterns/harness-engineering.md)<br>**You can leave when** — You can say which part a task will stress, and read a SWE-bench line as a model–harness pair |
| <strong>2</strong><br>**Open** — [Cloud and local](../../docs/05-runtime-infra/cloud-and-local.md)<br>**You can leave when** — You can place a task and defend the side you chose |
| <strong>3</strong><br>**Open** — [Hosted agents](../../docs/10-hosted-agents/index.md)<br>**You can leave when** — One real task sits on a named product, with the stressed part written down |
| <strong>4</strong><br>**Open** — [Orchestration](../../docs/04-multi-agent/orchestration.md)<br>**You can leave when** — You can draw a lead, phases, and a merge |
| <strong>5</strong><br>**Open** — [Efficient inference](../../docs/05-runtime-infra/efficient-inference.md)<br>**You can leave when** — You can separate a paper's claim from a post's retelling, and say why a loop multiplies cost |
| <strong>6</strong><br>**Open** — [Evals](../../docs/06-evals/index.md)<br>**You can leave when** — You can name outcome, trajectory, and cost together |
| <strong>7</strong><br>**Open** — [Threat model](../../docs/07-security/threat-model.md)<br>**You can leave when** — Four threats in your own stack have names |
| <strong>8</strong><br>**Open** — [Find, review, fix, retest](../../docs/07-security/find-fix-retest.md)<br>**You can leave when** — You can point at the human gate |
| <strong>9</strong><br>**Open** — [Gateways and supply chain](../../docs/07-security/gateway-and-supply-chain.md)<br>**You can leave when** — A new proxy or skill has a review list |
| <strong>10</strong><br>**Open** — [Operate agents](../../docs/09-playbooks/operate-agents.md)<br>**You can leave when** — Three real tasks have a placement |
| <strong>11</strong><br>**Open** — [Score a run](../../docs/09-playbooks/score-a-run.md)<br>**You can leave when** — One trajectory has a written pass or fail |
| <strong>12</strong><br>**Open** — [Review a gateway](../../docs/09-playbooks/review-a-gateway.md)<br>**You can leave when** — The decision is use, sandbox only, or do not use |

## What "watch it" means here

A success chart can tell you when a change started. A trace lets you follow one affected job. [Evals](../../docs/06-evals/index.md) asks you to keep, for each step, the plan line, the tool name, a redacted argument summary, a result summary, and the next decision. Secrets are redacted before the trace is saved. When success drops, read failing trajectories before you rewrite the prompt.

Cost sits in the same score. Extra model turns and tool calls can add charges, and [efficient inference](../../docs/05-runtime-infra/efficient-inference.md) is why that bill matters. Report tokens, time, and dollars per pass, together with the outcome. With no successes, report total spend and zero completions. Cost per success is undefined.

## Quick wins

1. Pick one task your team already gives an agent. Choose where it belongs. Run it locally, use cloud infrastructure or a hosted product, or keep it with a person.
2. Open the last run's trace. If you cannot find the tool result the agent claimed to use, that gap is the observation problem.
3. Write the dollar, token, or time figure you would put next to a pass. If you have no figure, the score is not finished. Do not invent one.
4. Name the action that must wait for a person. Sends, purchases, deletes, and credential changes are the usual list. Your stack may add one.

## Hands on

### 1. Three placements

Do [Operate agents](../../docs/09-playbooks/operate-agents.md). One task stays local, one may go to the cloud, one you deliberately do not automate yet. The note should survive a teammate who disagrees.

### 2. One scored trajectory

Do [Score a run](../../docs/09-playbooks/score-a-run.md). Grade outcome, trajectory, and cost on the same sheet. A right answer after a reckless trajectory is not a pass. A careful trajectory that missed the goal is not a pass either.

### 3. The gate

From [Find, review, fix, retest](../../docs/07-security/find-fix-retest.md), point at the step where a person accepts a write. Then run [Review a gateway](../../docs/09-playbooks/review-a-gateway.md) if a proxy sits between you and the model. The result is use, sandbox only, or do not use.

## Checklist for a real deployment

- [ ] Three tasks have a placement, and one of them is "a person."
- [ ] A hosted product, if I use one, is named, with the harness part it stresses.
- [ ] I can draw a lead, phases, and a merge for one job that needs more than one agent.
- [ ] I have a score, repeat trials, a release threshold, a named owner and evidence that rollback works.
- [ ] The trace redacts secrets.
- [ ] I can separate a paper's cost or compression claim from a post's retelling.
- [ ] Four threats in this stack have names.
- [ ] A write that matters waits for a person.
- [ ] A gateway or a new skill has a review outcome: use, sandbox only, or do not use.

## Check yourself

1. Why is "the model got 70%" an unfinished score?
2. What five fields belong in a step of the trace?
3. Which of your three placements did you refuse to automate, and what would have to change before you revisited it?

## Next level

[Power user](../power-user/README.md). Go there when the score sheet and the placement note would survive a teammate who was not in the room. Power user work is the next edit: harness tuning, a custom multi-agent workflow, and a stuck loop changed in one place.

## Sources

This page is a route. Benchmark pairs and the six-part frame stay on [Harness engineering](../../docs/01-agent-patterns/harness-engineering.md), from Guo, Hao, Wang, and colleagues, [From Question Answering to Task Completion](https://arxiv.org/abs/2606.20683). Product limits stay on [Hosted agents](../../docs/10-hosted-agents/index.md). Eval method on this path is the primer in [Evals](../../docs/06-evals/index.md): a synthesis with links to the underlying methods.

## Continue

- [Trace an open assistant](../../docs/10-hosted-agents/open-assistants.md) or [recover a missing receipt](../../docs/10-hosted-agents/agent-runtimes.md).
- [Cloud and local](../../docs/05-runtime-infra/cloud-and-local.md)
- [Evals](../../docs/06-evals/index.md)
- [Score a run](../../docs/09-playbooks/score-a-run.md)

---

[Map](../../docs/README.md) | [Paths](../../docs/learning-paths.md) | [Glossary](../../docs/glossary.md) | [References](../../docs/references.md)
