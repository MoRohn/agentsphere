<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/sections/08-case-studies-dark.png">
  <img src="../assets/sections/08-case-studies-light.png" alt="Evidence and sources" width="100%">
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

# Evidence and sources

<p><strong>You are here:</strong> Evidence and sources · <a href="learning-paths.md">Every level</a><br>
<strong>Next:</strong> <a href="how-to-read.md">How to read a claim</a></p>


Use this record to check a claim against the original study, specification or product documentation. Each entry links back to the lesson where the evidence matters.

| | |
| --- | --- |
| Path | Any path, when you want the original |
| Time | Browse |
| You need | Nothing |

## Evidence record

Research cutoff **13 December 2026**. Dates below are publication or revision dates. For papers with revisions the version follows the date. **Living** means the source did not provide a stable publication date or snapshot for this comparison. These pages were consulted on 14 December 2026. They document behavior to recheck, with no guarantee of exact availability on the cutoff date.

**Established** is scoped to what a source shows. A vendor report describes its own system. A study describes the tested tasks. Neither establishes transfer. Exercises and recommendations are **Synthesis**. The [label guide](how-to-read.md) explains when to retain **Per post**.

### Decisions and failure modes

| Source and date | Finding and boundary | Used in |
| --- | --- | --- |
| [Anthropic](https://www.anthropic.com/engineering/building-effective-agents), 2024-12-19 | Practitioner distinction between prescribed and model-directed paths. Terminology varies. | [Foundations](00-foundations/what-is-an-agent.md) |
| [Verified release](https://openai.com/index/introducing-swe-bench-verified/), 2024-08-13 and [OpenAI audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), 2026-02-23 | Human review did not eliminate test defects or exposure. Audit sample enriched for failures. | [Harness](01-agent-patterns/harness-engineering.md), [evals](06-evals/index.md) |
| [AWS](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/), [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) and [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts), living | Service design and framework semantics. Node replay can repeat work before an interrupt. Check the service's separate deduplication contract. | [Recovery](01-agent-patterns/harness-engineering.md#resume-without-repeating-a-write) |
| [Contextual retrieval](https://www.anthropic.com/news/contextual-retrieval), 2024-09-19 and [memory experiments](https://www.anthropic.com/research/components-of-agent-memory), 2026-11-06 | Vendor experiments. Retrieval quality and wiki benefits depend on corpus, task and model. | [Memory](01-agent-patterns/how-agents-remember.md) |
| [Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), 2026-04-04 | Author design note for raw sources, schema and wiki. No controlled comparison. | [Wiki](01-agent-patterns/wiki-memory.md), [case](08-case-studies/compounding-wiki.md) |
| [Huang et al.](https://arxiv.org/abs/2310.01798), 2024-03-14 v2 and [Snell et al.](https://arxiv.org/abs/2408.03314), 2024-08-06 v1 | Unaided revision can degrade reasoning. Verifier-guided search depends on difficulty. Distinct study settings. | [Planning](01-agent-patterns/react-and-plan-execute.md) |
| [Anthropic Research deployment](https://www.anthropic.com/engineering/multi-agent-research-system), 2025-06-13, [Kim et al.](https://arxiv.org/abs/2512.08296), 2026-04-08 v3 and [MAST](https://arxiv.org/abs/2503.13657), 2025-10-26 v3 | Production report, comparative experiments and trace study. Coordination can help parallel work but fail sequential tasks. | [Orchestration](04-multi-agent/orchestration.md) |
| [Voyager](https://arxiv.org/abs/2305.16291), 2023-10-19 v2 and [GEPA](https://arxiv.org/abs/2507.19457), 2026-02-14 v2 | Game skill library and feedback-driven prompt optimization. Bounded experiments with external artifacts. | [Learning](03-prompting-skills/prompts-and-skills.md#what-actually-learned) |
| [SWE-Gym](https://arxiv.org/abs/2412.21139), 2025-06-06 v2 and [R2E-Gym](https://arxiv.org/abs/2504.07164), 2025-04-09 v1 | Training agents and verifiers, including synthetic tasks. Software environments with executable checks. | [Learning](03-prompting-skills/prompts-and-skills.md#what-actually-learned) |
| [Arctic-SWE](https://arxiv.org/abs/2610.24914), 2026-10-17 and [SWE-Gym audit](https://arxiv.org/abs/2611.30207), 2026-11-23, both v1 | Preliminary training studies. Infrastructure and wrong reward labels confound algorithm comparisons. | [Learning](03-prompting-skills/prompts-and-skills.md#what-actually-learned) |
| [HumanEval](https://arxiv.org/abs/2107.03374), 2021-07-14 v2 and [τ-bench](https://arxiv.org/abs/2406.12045), 2024-06-17 v1 | At least one pass versus all passes. Code generation and simulated service tasks use different graders. | [Evals](06-evals/index.md), [score sheet](09-playbooks/score-a-run.md) |
| [MT-Bench](https://arxiv.org/abs/2306.05685), 2023-12-24 v4 | Position and verbosity bias in assistant judging. Calibrate on local tasks. | [Grading](06-evals/index.md#calibrate-the-grader) |
| [Anthropic evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), 2026-01-09, [NVIDIA](https://developer.nvidia.com/blog/how-to-evaluate-ai-agents-from-tool-calls-to-task-completion/), 2026-09-21 and [safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations), 2026-11-13 | Practitioner methods for tool, outcome and conversation checks. No universal release threshold. | [Evals](06-evals/index.md) |
| [OpenAI design note](https://openai.com/index/designing-agents-to-resist-prompt-injection/), 2026-03-11 and [Claude Code postmortem](https://www.anthropic.com/research/april-23-postmortem), 2026-04-23 | Vendor design and incident reports. Limit consequences and exercise stale sessions. No guarantee against recurrence. | [Threat model](07-security/threat-model.md), [operations](09-playbooks/operate-agents.md) |

### Protocols

| Source and version | What it establishes | Used in |
| --- | --- | --- |
| [MCP](https://modelcontextprotocol.io/specification/2026-07-28), [changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog), [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), 2026-07-28 | Normative request metadata, discovery and transport rules. Verify implementation versions separately. | [Tools](02-tools-mcp/tools-and-mcp.md) |
| [A2A](https://a2a-protocol.org/v1.0.1/specification/), [v1.0.1 release](https://github.com/a2aproject/A2A/releases/tag/v1.0.1), 2026-05-26 | Agent Card, message and task semantics. A service advertisement cannot establish trust. | [Handoffs](02-tools-mcp/tools-and-mcp.md#agent-to-agent-beside-tools) |
| [Agent Skills](https://agentskills.io/specification), living | Required metadata for the file format. Host behavior varies. | [Skills](03-prompting-skills/prompts-and-skills.md), [template](09-playbooks/write-a-skill.md) |

## Posts

These historical leads come from the October edition. Their wording, access and shortened destinations were not independently verified in this revision.

| Date | Author | What it opened | Where it shows up |
| --- | --- | --- | --- |
| 2026-10-10 | [@oliviscusAI](https://x.com/oliviscusAI/status/2108786434991923251) | bitnet.cpp and 1-bit inference | [Efficient inference](05-runtime-infra/efficient-inference.md), [case study](08-case-studies/local-inference.md) |
| 2026-10-09 | [@fleyta88](https://x.com/fleyta88/status/2108619644399415565) · [related post](https://twitter.com/gippp69/status/2106744347836153989) | A research agent that writes a wiki | [Wiki memory](01-agent-patterns/wiki-memory.md), [how agents remember](01-agent-patterns/how-agents-remember.md), [patterns](01-agent-patterns/react-and-plan-execute.md), [research playbook](09-playbooks/research-agent.md), [case study](08-case-studies/compounding-wiki.md) |
| 2026-10-10 | [@ai_explorer25](https://x.com/ai_explorer25/status/2108746842620014807) | Accounts to follow | [Community](community.md) |
| 2026-10-09 | [@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655) | Managed multi-agent workflows | [Orchestration](04-multi-agent/orchestration.md), [case study](08-case-studies/managed-workflows.md) |
| 2026-10-09 | [@himanshubuildss](https://x.com/himanshubuildss/status/2108540618553356666) | Libraries for building sites with an agent | [Creative toolkits](03-prompting-skills/creative-toolkits.md), [case study](08-case-studies/motion-and-web-stacks.md) |
| 2026-10-08 | [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) · [related post](https://twitter.com/bober_smart/status/2103462864870686848) | OmniRoute, a local model gateway | [Gateways](02-tools-mcp/gateways-and-routing.md), [MCP](02-tools-mcp/tools-and-mcp.md), [supply chain](07-security/gateway-and-supply-chain.md), [review playbook](09-playbooks/review-a-gateway.md), [case study](08-case-studies/local-gateway.md) |
| 2026-10-08 | [@antigenco](https://x.com/antigenco/status/2108334286978113634) | Antigen, a security agent | [Find, review, fix, retest](07-security/find-fix-retest.md), [case study](08-case-studies/offensive-security-agent.md) |
| 2026-10-08 | [@thesupermannx](https://x.com/thesupermannx/status/2108098865073410484) | LittleBit, sub-1-bit compression | [Efficient inference](05-runtime-infra/efficient-inference.md), [case study](08-case-studies/local-inference.md) |
| 2026-10-08 | [@N01ennn](https://x.com/N01ennn/status/2108182955671580771) · [related post](https://twitter.com/n01ennn/status/2107826459804840072) | Motion-design skill repositories | [Creative toolkits](03-prompting-skills/creative-toolkits.md), [skills](03-prompting-skills/prompts-and-skills.md), [supply chain](07-security/gateway-and-supply-chain.md), [case study](08-case-studies/motion-and-web-stacks.md) |
| 2026-10-08 | [@ryancarson](https://x.com/ryancarson/status/2108286700468191266) | Cloud agents and local licenses | [Cloud and local](05-runtime-infra/cloud-and-local.md), [operate playbook](09-playbooks/operate-agents.md) |
| 2026-10-10 | [@undefinedKi](https://x.com/undefinedKi/status/2109020007103332636) | Points at a survey of agent harness design. Quotes [an earlier post the same day](https://x.com/undefinedKi/status/2108911763257254302) | [Harness engineering](01-agent-patterns/harness-engineering.md) |

## Papers and repositories

The foundational list complements the evidence record. For [local inference](08-case-studies/local-inference.md), BitNet v2 (2024-10-23) and its living README report CPU measurements. LittleBit v5 (2026-02-05) and the Samsung write-up distinguish storage from kernel timing. These are project results, without local reproduction. Guo et al. (2026-06-14 v1) synthesize prior harness work. Their comparisons do not isolate a causal effect.

| Work | Link | Cited from |
| --- | --- | --- |
| bitnet.cpp | [microsoft/BitNet](https://github.com/microsoft/BitNet), [paper](https://arxiv.org/abs/2410.16144) | [Efficient inference](05-runtime-infra/efficient-inference.md), [case](08-case-studies/local-inference.md) |
| LittleBit | [paper](https://arxiv.org/abs/2506.13771), [SamsungLabs/LittleBit](https://github.com/SamsungLabs/LittleBit), [Samsung Research](https://research.samsung.com/blog/LittleBit-Ultra-Low-Bit-Quantization-via-Latent-Factorization) | [Efficient inference](05-runtime-infra/efficient-inference.md), [case](08-case-studies/local-inference.md) |
| claude-motion | [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion) | [Creative toolkits](03-prompting-skills/creative-toolkits.md), [case](08-case-studies/motion-and-web-stacks.md), [playbook](09-playbooks/skills-and-craft.md) |
| Scrolltide | [scrolltide.co](https://scrolltide.co) | [Creative toolkits](03-prompting-skills/creative-toolkits.md), [case](08-case-studies/motion-and-web-stacks.md), [playbook](09-playbooks/skills-and-craft.md) |
| CoALA | [paper](https://arxiv.org/abs/2309.02427) | [How agents remember](01-agent-patterns/how-agents-remember.md) |
| Lost in the Middle | [paper](https://arxiv.org/abs/2307.03172) | [How agents remember](01-agent-patterns/how-agents-remember.md) |
| Retrieval-augmented generation | [paper](https://arxiv.org/abs/2005.11401) | [How agents remember](01-agent-patterns/how-agents-remember.md) |
| MemGPT | [paper](https://arxiv.org/abs/2310.08560) | [How agents remember](01-agent-patterns/how-agents-remember.md) |
| ReAct | [paper](https://arxiv.org/abs/2210.03629) | [How agents remember](01-agent-patterns/how-agents-remember.md), [patterns](01-agent-patterns/react-and-plan-execute.md) |
| Reflexion | [paper](https://arxiv.org/abs/2303.11366) | [How agents remember](01-agent-patterns/how-agents-remember.md), [planning](01-agent-patterns/react-and-plan-execute.md) |
| Generative Agents | [paper](https://arxiv.org/abs/2304.03442) | [How agents remember](01-agent-patterns/how-agents-remember.md) |
| Context engineering | [Anthropic, 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | [How agents remember](01-agent-patterns/how-agents-remember.md) |
| [Original SWE-bench](https://arxiv.org/abs/2310.06770) | 2023 benchmark design, distinct from Verified | [Harness](01-agent-patterns/harness-engineering.md) |
| Agent system and harness design | [paper](https://arxiv.org/abs/2606.20683), [Awesome-Agent-Engineering](https://github.com/ggjy/Awesome-Agent-Engineering) | [Harness engineering](01-agent-patterns/harness-engineering.md), [home](../README.md), [Operator](../paths/operator/README.md), [Power user](../paths/power-user/README.md) |

## Agent SDKs

[Builder](../paths/builder/README.md) uses the following pins. Both SDK examples made a tool call and handled a subsequent response against a local synthetic endpoint. A matching proposal passed, a stale room failed. This checks the integration path only. Account permissions, live model behavior, cost and service compatibility were not tested.

| Release | Interface and scope |
| --- | --- |
| [Python 0.27.0](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0), 2026-12-09 | [Quickstart](https://openai.github.io/openai-agents-python/quickstart/), Python 3.12.12. Runner, function tool, checked file. |
| [JS 0.23.2](https://github.com/openai/openai-agents-js/releases/tag/v0.23.2), 2026-12-09 | [Quickstart](https://openai.github.io/openai-agents-js/guides/quickstart/), [tools](https://openai.github.io/openai-agents-js/guides/tools/), Node 26.13.0, Zod 4.6.7. Proposal only. |

## Hosted products

Vendor documentation for [Hosted agents](10-hosted-agents/index.md). The prices, features and eligibility of a particular account require a fresh check. Dates distinguish historical announcements from mutable help pages.

| Source and date | Supported scope and limit |
| --- | --- |
| Grok Bot [overview](https://docs.grok.com/grok-bot/overview) and [FAQ](https://docs.grok.com/grok-bot/faq), living | Shared computer and usage pools. Legacy contracts differ. |
| Meta [Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/), 2026-09-08, [EU expansion](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/), 2026-12-07 and [approvals](https://www.meta.com/help/superintelligence/1385290430137537/), living | Dedicated VM, approval guidance and regional offer. No independent privacy assessment. |
| OpenAI [Dots](https://openai.com/index/introducing-dots/), 2026-09-29 with 2026-11-03 update, [help](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), living | Cloud runtime and changing setup options. Check workspace role. |
| Anthropic [Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) and [desktop use](https://claude.com/resources/articles/dispatch-and-computer-use), living | Cloud and screen execution have distinct prerequisites. |
| Microsoft [computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use), updated 2026-12-04 | Machine credentials and per-step credits. Contract costs vary. |
| [smolagents](https://huggingface.co/docs/smolagents/main/reference/agents), main, living | Framework configuration options. Check the installed package. |
| [Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/workflow-runs), living | Background execution and events for [managed workflows](08-case-studies/managed-workflows.md). No performance comparison. |

## Continue

- [How to read a claim](how-to-read.md)
- [Guide map](README.md)

---

[Map](README.md) | [Paths](learning-paths.md) | [Glossary](glossary.md) | [References](references.md)
