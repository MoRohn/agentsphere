<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-dark.png">
    <img src="../assets/banner-light.png" alt="Agentsphere. AI agents repository." width="100%">
  </picture>
</p>

<p>
  <a href="../paths/explorer/README.md"><img src="../assets/badges/level-explorer.svg" alt="Explorer" height="28"></a>
  &nbsp;
  <a href="../paths/builder/README.md"><img src="../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
  &nbsp;
  <a href="../paths/operator/README.md"><img src="../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
  &nbsp;
  <a href="../paths/power-user/README.md"><img src="../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Guide map

Start with a persona guide — [Explorer](../paths/explorer/README.md), [Builder](../paths/builder/README.md), [Operator](../paths/operator/README.md), or [Power user](../paths/power-user/README.md) — or with the [harness](01-agent-patterns/harness-engineering.md), a [learning path](learning-paths.md), or the section that matches the job in front of you. The posts, articles, and repositories behind the pages are in [Evidence and sources](references.md).

Each card is a link. The pill is who that section is written for.

<p>
<a href="00-foundations/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/foundations-dark.svg">
  <img alt="Foundations. What an agent is, in everyday words. Explorer." src="../assets/map/foundations-light.svg" width="400">
</picture></a>
<a href="01-agent-patterns/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/patterns-dark.svg">
  <img alt="Agent patterns. How an agent chooses its next step. Builder." src="../assets/map/patterns-light.svg" width="400">
</picture></a>
</p>

<p>
<a href="02-tools-mcp/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/tools-dark.svg">
  <img alt="Tools. How it connects to apps, files, and the web. Builder." src="../assets/map/tools-light.svg" width="400">
</picture></a>
<a href="03-prompting-skills/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/skills-dark.svg">
  <img alt="Prompting and skills. Instructions you write once and reuse. Builder." src="../assets/map/skills-light.svg" width="400">
</picture></a>
</p>

<p>
<a href="04-multi-agent/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/multi-dark.svg">
  <img alt="Multi-agent. Several helpers sharing one job. Operator." src="../assets/map/multi-light.svg" width="400">
</picture></a>
<a href="05-runtime-infra/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/runtime-dark.svg">
  <img alt="Runtime. On your laptop, or on a cloud computer. Operator." src="../assets/map/runtime-light.svg" width="400">
</picture></a>
</p>

<p>
<a href="06-evals/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/evals-dark.svg">
  <img alt="Evals. How you tell the work is actually finished. Operator." src="../assets/map/evals-light.svg" width="400">
</picture></a>
<a href="07-security/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/security-dark.svg">
  <img alt="Security. What it may do, and what you should check. Operator." src="../assets/map/security-light.svg" width="400">
</picture></a>
</p>

<p>
<a href="08-case-studies/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/stories-dark.svg">
  <img alt="Case studies. Compare claims with evidence. Power user." src="../assets/map/stories-light.svg" width="400">
</picture></a>
<a href="09-playbooks/index.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/playbooks-dark.svg">
  <img alt="Playbooks. Exercises you can follow in one sitting. All levels." src="../assets/map/playbooks-light.svg" width="400">
</picture></a>
</p>

<p>
<a href="10-hosted-agents/product-map.md"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/map/hosted-dark.svg">
  <img alt="Agent products. Compare hosted services, open tools and frameworks. All levels." src="../assets/map/hosted-light.svg" width="400">
</picture></a>
</p>

| Starting point · Suggested reading |
| :--- |
| <strong>Five minutes</strong><br>The [harness picture](01-agent-patterns/harness-engineering.md): name the model, then one other part |
| <strong>New here</strong><br>[How to read a claim](how-to-read.md), [what is an agent](00-foundations/what-is-an-agent.md), then the harness |
| <strong>Building</strong><br>[Harness engineering](01-agent-patterns/harness-engineering.md), [wiki memory](01-agent-patterns/wiki-memory.md), and the [research playbook](09-playbooks/research-agent.md) |
| <strong>Operating</strong><br>[Harness engineering](01-agent-patterns/harness-engineering.md), [cloud and local](05-runtime-infra/cloud-and-local.md), and [security](07-security/index.md) |
| <strong>Stuck</strong><br>[Unstick a loop](09-playbooks/unstick-a-loop.md), then [score a run](09-playbooks/score-a-run.md) |

## Sections

### [00 · Foundations](00-foundations/index.md)

What an agent is, the loop, and how memory, tools, and planning share the work.

- [What is an agent](00-foundations/what-is-an-agent.md)
- [The agent loop](00-foundations/the-agent-loop.md)
- [Memory, tools, and planning](00-foundations/memory-tools-planning.md)

### [01 · Agent patterns](01-agent-patterns/index.md)

The harness is the frame. The other pages are ways of stressing one part of it.

- [Harness engineering](01-agent-patterns/harness-engineering.md)
- [ReAct and plan-and-execute](01-agent-patterns/react-and-plan-execute.md)
- [Wiki memory](01-agent-patterns/wiki-memory.md)
- [How agents remember](01-agent-patterns/how-agents-remember.md)

### [02 · Tools and MCP](02-tools-mcp/index.md)

How an agent touches the world, and how one API can front many models.

- [Tools and MCP](02-tools-mcp/tools-and-mcp.md)
- [Gateways and routing](02-tools-mcp/gateways-and-routing.md)

### [03 · Prompting and skills](03-prompting-skills/index.md)

What belongs in a prompt, what belongs in a skill, and two creative stacks.

- [Prompts and skills](03-prompting-skills/prompts-and-skills.md) and [what changes during learning](03-prompting-skills/prompts-and-skills.md#what-actually-learned)
- [Creative toolkits](03-prompting-skills/creative-toolkits.md)

### [04 · Multi-agent](04-multi-agent/index.md)

- [Orchestration](04-multi-agent/orchestration.md)

### [05 · Runtime and infra](05-runtime-infra/index.md)

- [Cloud and local](05-runtime-infra/cloud-and-local.md)
- [Efficient inference](05-runtime-infra/efficient-inference.md)

### [06 · Evals](06-evals/index.md)

Grade the final state and the route, compare [repeatability](06-evals/index.md#one-win-or-every-time) and calibrate your grader.

### [07 · Security](07-security/index.md)

- [Threat model](07-security/threat-model.md)
- [Find, review, fix, retest](07-security/find-fix-retest.md)
- [Gateways and supply chain](07-security/gateway-and-supply-chain.md)

### [08 · Case studies](08-case-studies/index.md)

One distillation for each cluster of posts.

### [09 · Playbooks](09-playbooks/index.md)

Hands-on recipes. Start with [your first agent](09-playbooks/first-agent.md) if the sections above are still vocabulary.

- [Your first agent](09-playbooks/first-agent.md)
- [Research agent](09-playbooks/research-agent.md)
- [Write a skill](09-playbooks/write-a-skill.md)
- [Skills and craft](09-playbooks/skills-and-craft.md)
- [Operate agents](09-playbooks/operate-agents.md)
- [Review a gateway](09-playbooks/review-a-gateway.md)
- [Score a run](09-playbooks/score-a-run.md)
- [Unstick a loop](09-playbooks/unstick-a-loop.md)
- [Compare two agents](09-playbooks/compare-agents.md)

### [10 · Agent products](10-hosted-agents/product-map.md)

Follow a museum booking from the first visitor request to a verified receipt. Compare what you can inspect, what runs elsewhere and which account can change a record.

- [Choose an agent product](10-hosted-agents/product-map.md) and [check the December changes](10-hosted-agents/product-map.md#what-changed-in-december-2026)
- [Hosted agents](10-hosted-agents/index.md) for personal work and shared queues
- [Open-source assistants](10-hosted-agents/open-assistants.md) for messaging, memory and browser tasks
- [Coding agents](10-hosted-agents/coding-agents.md) for a reproducible patch
- [Frameworks and managed runs](10-hosted-agents/agent-runtimes.md) for a workflow that can recover

## Reference

| Page · Use it for |
| :--- |
| <strong>[Learning paths](learning-paths.md)</strong><br>A sequence and a readiness check |
| <strong>[Glossary](glossary.md)</strong><br>A term in one or two sentences |
| <strong>[How to read](how-to-read.md)</strong><br>The three claim labels |
| <strong>[Community](community.md)</strong><br>The account list from [@ai_explorer25](https://x.com/ai_explorer25/status/2108746842620014807) |
| <strong>[Diagram atlas](diagrams.md)</strong><br>Every SVG and its Mermaid twin |
| <strong>[Style guide](style-guide.md)</strong><br>Palette, page anatomy, GitHub rendering |
| <strong>[Evidence and sources](references.md)</strong><br>[Evidence record](references.md#evidence-record), limitations and source links |

---

[Paths](learning-paths.md) | [Glossary](glossary.md) | [References](references.md) | [Contributing](../CONTRIBUTING.md)
