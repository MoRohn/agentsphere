<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/cloud-vs-local-dark.svg">
  <img src="../../assets/diagrams/cloud-vs-local-light.svg" alt="Local agents share your machine. Cloud agents run the task in a remote environment." width="100%">
</picture>
</p>

<p>
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# Cloud and local

<p><strong>You are here:</strong> Cloud and local · <a href="../../paths/operator/README.md">Operator</a><br>
<strong>Next:</strong> <a href="efficient-inference.md">Efficient inference</a></p>


A local agent shares your machine. A cloud agent takes a task and runs it somewhere else, then hands you an artifact. One post is a strong argument for the second, aimed at teams still buying a license per seat.

| | |
| --- | --- |
| Path | Operator |
| Time | About 20 minutes |
| You need | [The agent loop](../00-foundations/the-agent-loop.md) |

## What you will be able to do

- Draw both topologies.
- Restate Ryan Carson's argument as an argument.
- Place a task using a small decision table this guide owns, separate from the post.

## Two topologies

| | Local | Cloud |
| --- | --- | --- |
| Where the loop is | Your process, IDE, or terminal | A remote environment |
| Review | Inspect local edits and tool events | Demand a reviewable artifact and event trail |
| Availability | Depends on the local worker and power | Depends on service limits and job lifetime |
| Data boundary | Check remote inference, connectors and logs | Check tenants, region, credentials and retention |

```mermaid
flowchart LR
  subgraph localRun [Local]
    You["You"] --> IDE["IDE or terminal"]
    IDE --> LocalAgent["Agent on the machine"]
  end
  subgraph cloudRun [Cloud]
    Task["Task"] --> Remote["Remote environment"]
    Remote --> Artifact["Branch, checks, review"]
  end
  %% route Local | You/account-outline IDE/console LocalAgent/robot-outline |
  %% route Cloud | Task/clipboard-list-outline Remote/cloud-outline Artifact/source-branch |
```

These are execution locations. Either can run unattended or wait for review. In a hybrid setup a local process may send excerpts to a hosted model. Map the worker, model endpoint, tools, state and telemetry separately. If material must stay offline, verify every destination, including fallback paths, before processing it.

## The argument in the post

[@ryancarson](https://x.com/ryancarson/status/2108286700468191266) writes that a company where everyone has their own Codex or Claude Code license will fall behind teams using cloud-based agents (per post). The post tells the reader to pay for something like Devin, Amp, or Factory, and not to build their own "code factory." It credits Dale Spoonemore and HelloUntangle as an example of a team doing this. The comparison in the post is vivid and insulting toward local development. This page keeps the claim and drops the insult.

What the post is asserting, stripped to propositions:

| Proposition | Status |
| --- | --- |
| Per-seat local coding agents leave a team behind cloud-agent teams | Per post. An argument, not a measurement in the post |
| Named cloud options include Devin, Amp, and Factory | Per post, as examples |
| Building your own "code factory" is the wrong project | Per post, as advice |
| A named team is offered as a sighting | Per post |

> [!NOTE]
> **Per post.** There is no benchmark, cost table, or definition of "code factory" in the post. Quote the post as a position. Do not quote it as an outcome study.

## A decision this guide will own

**Synthesis.** Use the post as a prompt to choose on purpose. These questions are the guide's, not the post's:

| Question | Lean local | Lean cloud |
| --- | --- | --- |
| How long is the task? | Minutes, you are pairing | Long enough that you will context-switch away |
| How secret is the repo? | Keys, unpublished data, a machine that must stay offline | A repo the platform is allowed to see |
| What do you review? | The steps, live | A branch and a log |
| Who else needs the same agent? | Just you, learning | A team that should share one way of working |
| Are you building infrastructure? | You are studying how a loop works | You want the product, not the queue, sandbox, and auth project |

"Do not build your own code factory" is compatible with still understanding the pieces. A factory, in the ordinary sense of the phrase, is a queue of tasks, an isolated environment, credentials, logs, and a way to merge results. Buying that is a reasonable default when your business is the product, not the agent platform. Building a small local loop is still how you learn the rest of this guide.

The [operate playbook](../09-playbooks/operate-agents.md) walks three concrete tasks through the table.

## Measure the queue as well as the model

**Synthesis.** Benchmark a small, representative workload on each permitted configuration. Compare first-token time with time to a verified outcome. Include queue delay, tools, retries and approval waits. Report the median and 95th percentile with sample size and timeouts. A fast median can hide a backlog. Break out interactive and overnight jobs.

Start with a bounded queue, per-tenant concurrency caps and a deadline. Raise concurrency in steps until wait time, throttling or error rates climb. Cap retries across the whole job to avoid a retry storm. Under pressure defer optional research or hand off a draft. Never skip verification to drain the queue.

Divide model and tool bills, allocated infrastructure and maintenance, and labor for review and corrections by **verified tasks**. Include failed runs. Compare with the same volume and quality of manual work. A local accelerator still costs money when idle. A hosted worker can cost more if repeated context dominates. [Operate agents](../09-playbooks/operate-agents.md) turns this into a release decision.

## Check yourself

1. Name one thing that is true of the topology diagram even if you reject the post's advice.
2. Which product names are in the post, and which features did the post not list?
3. When is a local loop the point, even on a team that otherwise buys cloud agents?

## Sources

- [@ryancarson](https://x.com/ryancarson/status/2108286700468191266) — 2026-10-08. The argument and the product names, per post.
- Established distinction between an agent on the developer machine and an agent in a remote environment. The decision table is synthesis.

## Continue

- Next: [Efficient inference](efficient-inference.md)
- Products that already chose a computer: [Hosted agents](../10-hosted-agents/index.md)
- Practice: [Operate agents](../09-playbooks/operate-agents.md)
- Previous: [Orchestration](../04-multi-agent/orchestration.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)
