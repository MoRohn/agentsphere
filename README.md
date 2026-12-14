<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img src="assets/banner-light.png" alt="Agentsphere. AI agents repository." width="100%">
  </picture>
</p>

<p align="center" data-agentsphere="github-only">
  <a href="https://morohn.github.io/agentsphere/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badges/read-online-dark.svg"><img alt="Read the guide online" src="assets/badges/read-online-light.svg" height="28"></picture></a>
</p>

<p align="center">
  <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badges/version-dark.svg"><img alt="version 0.6.0" src="assets/badges/version-light.svg" height="28"></picture></a>
  &nbsp;
  <a href="docs/learning-paths.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badges/paths-dark.svg"><img alt="four learning paths" src="assets/badges/paths-light.svg" height="28"></picture></a>
  &nbsp;
  <a href="docs/references.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badges/references-dark.svg"><img alt="Evidence and sources" src="assets/badges/references-light.svg" height="28"></picture></a>
</p>

# agentsphere

**A field guide to AI agents.** Learn how agents choose their next step, what can go wrong and how to check the result. No code required to start.

## Choose a level

<p align="center">
<a href="paths/explorer/README.md"><img src="assets/native/level-explorer.svg" alt="Explorer · Check a draft against its sources." width="390"></a>
<a href="paths/builder/README.md"><img src="assets/native/level-builder.svg" alt="Builder · Build a helper that verifies a saved note." width="390"></a>
<a href="paths/operator/README.md"><img src="assets/native/level-operator.svg" alt="Operator · Score reliability and rehearse a rollback." width="390"></a>
<a href="paths/power-user/README.md"><img src="assets/native/level-power-user.svg" alt="Power user · Test one change against a baseline." width="390"></a>
</p>

[All four paths](docs/learning-paths.md) · [Guide map](docs/README.md) · [Glossary](docs/glossary.md) · [What changed in 0.6.0](CHANGELOG.md)

## Which agent fits the job?

[Explore the December product guide](docs/10-hosted-agents/product-map.md) · [See what changed](docs/10-hosted-agents/product-map.md#what-changed-in-december-2026)

<picture>
  <source media="(max-width: 660px)" srcset="assets/native/flow-product-map-phone.svg">
  <source media="(min-width: 661px)" srcset="assets/native/flow-product-map-wide.svg">
  <img src="assets/native/flow-product-map-wide.svg" alt="Choose a product by the responsibility you want to keep. Review a hosted result, operate an open assistant or build the rules yourself." width="100%">
</picture>

- **Personal and team tasks** · Compare [hosted products](docs/10-hosted-agents/index.md) with [open-source assistants](docs/10-hosted-agents/open-assistants.md) such as OpenClaw and Hermes Agent.
- **Software work** · Give [coding agents](docs/10-hosted-agents/coding-agents.md) the same bug, from Claude Code and Copilot to Codex CLI, OpenCode and Qwen Code.
- **Building your own** · Compare [frameworks and managed runs](docs/10-hosted-agents/agent-runtimes.md) by tracing a booking receipt that went missing.

**Try it on paper.** [Grade four museum requests](docs/09-playbooks/compare-agents.md) and see when the more expensive agent costs less per accepted reply.

## Would you accept this draft?

An organizer replaces “Monday in Room 3” with “Tuesday, location pending.” Your agent drafts **Tuesday in Room 3** and cites the update.

<details>
<summary>Check the answer</summary>

Reject the room. The update supports Tuesday and says nothing about keeping the old location. Write **Tuesday, room unknown**. A source can be genuine and still fail to support the claim beside it.

[Try the ten-minute exercise](paths/explorer/README.md) or [run the check in Python](paths/builder/README.md#rehearse-the-loop).

</details>

## Inside an agent

The model proposes a step. The **harness** is the software around it that chooses what the model sees, controls its tools and checks what happened. Follow [one trip through the loop](docs/00-foundations/the-agent-loop.md) or explore [the six responsibilities](docs/01-agent-patterns/harness-engineering.md) from [Guo et al.](https://arxiv.org/abs/2606.20683).

<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="assets/native/harness-hero-phone.svg">
  <source media="(min-width: 661px)" srcset="assets/native/harness-hero-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/harness-hero-dark.svg">
  <img src="assets/diagrams/harness-hero-light.svg" alt="A model inside a six-part harness: observation, context, control, action, state, and verification." width="100%">
</picture>
</p>

<details>
<summary>The six parts, in one screen</summary>

| Part · In everyday words · Read |
| :--- |
| <strong>Observation</strong><br>**In everyday words** — What it is allowed to look at<br>**Read** — [The loop](docs/00-foundations/the-agent-loop.md) |
| <strong>Context</strong><br>**In everyday words** — What you put in front of it for this step<br>**Read** — [How agents remember](docs/01-agent-patterns/how-agents-remember.md) |
| <strong>Control</strong><br>**In everyday words** — Whether it plans, acts, retries, or stops<br>**Read** — [ReAct](docs/01-agent-patterns/react-and-plan-execute.md), [several agents](docs/04-multi-agent/orchestration.md) |
| <strong>Action</strong><br>**In everyday words** — The move it is allowed to make<br>**Read** — [Tools](docs/02-tools-mcp/tools-and-mcp.md) |
| <strong>State</strong><br>**In everyday words** — What is still there tomorrow<br>**Read** — [Wiki memory](docs/01-agent-patterns/wiki-memory.md) |
| <strong>Verification</strong><br>**In everyday words** — The check before the result counts<br>**Read** — [Threat model](docs/07-security/threat-model.md) |

</details>

## Follow a decision

| If the question is… · Start here |
| :--- |
| <strong>Does this need an agent?</strong><br>[A script, workflow or delegated decision](docs/00-foundations/what-is-an-agent.md#how-much-choice-does-the-job-need) |
| <strong>What should survive the next call?</strong><br>[Memory and retrieval](docs/01-agent-patterns/how-agents-remember.md#locate-missing-evidence) |
| <strong>Is it learning when I correct it?</strong><br>[Prompts, skills and training](docs/03-prompting-skills/prompts-and-skills.md#what-actually-learned) |
| <strong>Should I run several agents?</strong><br>[Compare with a single worker](docs/04-multi-agent/orchestration.md#does-the-split-pay-for-itself) |
| <strong>What if the worker crashes after saving?</strong><br>[Safe resumption](docs/01-agent-patterns/harness-engineering.md#resume-without-repeating-a-write) |
| <strong>Can I count on it every time?</strong><br>[Repeated trials](docs/06-evals/index.md#one-win-or-every-time) |
| <strong>Which hosted product fits?</strong><br>[Access, cost and operating limits](docs/10-hosted-agents/index.md) |
| <strong>What should wait for approval?</strong><br>[Permission boundaries](docs/07-security/threat-model.md#test-the-boundary) |

## Map

<details>
<summary>Browse all eleven sections by topic and level</summary>

<p>
<a href="docs/00-foundations/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/foundations-dark.svg">
  <img alt="Foundations. What an agent is, in everyday words. Explorer." src="assets/map/foundations-light.svg" width="400">
</picture></a>
<a href="docs/01-agent-patterns/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/patterns-dark.svg">
  <img alt="Agent patterns. How an agent chooses its next step. Builder." src="assets/map/patterns-light.svg" width="400">
</picture></a>
</p>

<p>
<a href="docs/02-tools-mcp/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/tools-dark.svg">
  <img alt="Tools. How it connects to apps, files, and the web. Builder." src="assets/map/tools-light.svg" width="400">
</picture></a>
<a href="docs/03-prompting-skills/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/skills-dark.svg">
  <img alt="Prompting and skills. Instructions you write once and reuse. Builder." src="assets/map/skills-light.svg" width="400">
</picture></a>
</p>

<p>
<a href="docs/04-multi-agent/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/multi-dark.svg">
  <img alt="Multi-agent. Several helpers sharing one job. Operator." src="assets/map/multi-light.svg" width="400">
</picture></a>
<a href="docs/05-runtime-infra/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/runtime-dark.svg">
  <img alt="Runtime. On your laptop, or on a cloud computer. Operator." src="assets/map/runtime-light.svg" width="400">
</picture></a>
</p>

<p>
<a href="docs/06-evals/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/evals-dark.svg">
  <img alt="Evals. How you tell the work is actually finished. Operator." src="assets/map/evals-light.svg" width="400">
</picture></a>
<a href="docs/07-security/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/security-dark.svg">
  <img alt="Security. What it may do, and what you should check. Operator." src="assets/map/security-light.svg" width="400">
</picture></a>
</p>

<p>
<a href="docs/08-case-studies/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/stories-dark.svg">
  <img alt="Case studies. Compare claims with evidence. Power user." src="assets/map/stories-light.svg" width="400">
</picture></a>
<a href="docs/09-playbooks/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/playbooks-dark.svg">
  <img alt="Playbooks. Exercises you can follow in one sitting. All levels." src="assets/map/playbooks-light.svg" width="400">
</picture></a>
</p>

<p>
<a href="docs/10-hosted-agents/product-map.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/map/hosted-dark.svg">
  <img alt="Agent products. Compare hosted services, open tools and frameworks. All levels." src="assets/map/hosted-light.svg" width="400">
</picture></a>
</p>

</details>

Prefer text? [Open the guide index](docs/README.md#sections) or [choose a hands-on playbook](docs/09-playbooks/index.md).

## How claims are marked

Research cutoff **13 December 2026**. The [evidence record](docs/references.md#evidence-record) links the findings, versions and limits behind this edition.

| Label · Meaning |
| :--- |
| <strong>**Established**</strong><br>A bounded finding or specification, with the conditions that support it |
| <strong>**Per post**</strong><br>A linked claim awaiting independent verification |
| <strong>**Synthesis**</strong><br>Guidance or an exercise developed for this guide |

[How to read a claim](docs/how-to-read.md) · [Diagram atlas](docs/diagrams.md) · [Contribute a correction](CONTRIBUTING.md)
