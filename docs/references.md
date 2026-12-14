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

| <img src="../assets/native/path.svg" width="17" alt=""> Path | Any path, when you want the original |
| :--- | :--- |
| <img src="../assets/native/time.svg" width="17" alt=""> Time | Browse |
| <img src="../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | Nothing |

## Evidence record

Research cutoff **13 December 2026**. Dates below are publication or revision dates. For papers with revisions the version follows the date. **Living** means the source did not provide a stable publication date or snapshot for this comparison. These pages were consulted on 14 December 2026. They document behavior to recheck, with no guarantee of exact availability on the cutoff date.

**Established** is scoped to what a source shows. A vendor report describes its own system. A study describes the tested tasks. Neither establishes transfer. Exercises and recommendations are **Synthesis**. The [label guide](how-to-read.md) explains when to retain **Per post**.

### Decisions and failure modes

| Source and date · Finding and boundary · Used in |
| :--- |
| <strong>[Anthropic](https://www.anthropic.com/engineering/building-effective-agents), 2024-12-19</strong><br>**Finding and boundary** — Practitioner distinction between prescribed and model-directed paths. Terminology varies.<br>**Used in** — [Foundations](00-foundations/what-is-an-agent.md) |
| <strong>[Verified release](https://openai.com/index/introducing-swe-bench-verified/), 2024-08-13 and [OpenAI audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), 2026-02-23</strong><br>**Finding and boundary** — Human review did not eliminate test defects or exposure. Audit sample enriched for failures.<br>**Used in** — [Harness](01-agent-patterns/harness-engineering.md), [evals](06-evals/index.md) |
| <strong>[AWS](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/), [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) and [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts), living</strong><br>**Finding and boundary** — Service design and framework semantics. Node replay can repeat work before an interrupt. Check the service's separate deduplication contract.<br>**Used in** — [Recovery](01-agent-patterns/harness-engineering.md#resume-without-repeating-a-write) |
| <strong>[Contextual retrieval](https://www.anthropic.com/news/contextual-retrieval), 2024-09-19 and [memory experiments](https://www.anthropic.com/research/components-of-agent-memory), 2026-11-06</strong><br>**Finding and boundary** — Vendor experiments. Retrieval quality and wiki benefits depend on corpus, task and model.<br>**Used in** — [Memory](01-agent-patterns/how-agents-remember.md) |
| <strong>[Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), 2026-04-04</strong><br>**Finding and boundary** — Author design note for raw sources, schema and wiki. No controlled comparison.<br>**Used in** — [Wiki](01-agent-patterns/wiki-memory.md), [case](08-case-studies/compounding-wiki.md) |
| <strong>[Huang et al.](https://arxiv.org/abs/2310.01798), 2024-03-14 v2 and [Snell et al.](https://arxiv.org/abs/2408.03314), 2024-08-06 v1</strong><br>**Finding and boundary** — Unaided revision can degrade reasoning. Verifier-guided search depends on difficulty. Distinct study settings.<br>**Used in** — [Planning](01-agent-patterns/react-and-plan-execute.md) |
| <strong>[Anthropic Research deployment](https://www.anthropic.com/engineering/multi-agent-research-system), 2025-06-13, [Kim et al.](https://arxiv.org/abs/2512.08296), 2026-04-08 v3 and [MAST](https://arxiv.org/abs/2503.13657), 2025-10-26 v3</strong><br>**Finding and boundary** — Production report, comparative experiments and trace study. Coordination can help parallel work but fail sequential tasks.<br>**Used in** — [Orchestration](04-multi-agent/orchestration.md) |
| <strong>[Voyager](https://arxiv.org/abs/2305.16291), 2023-10-19 v2 and [GEPA](https://arxiv.org/abs/2507.19457), 2026-02-14 v2</strong><br>**Finding and boundary** — Game skill library and feedback-driven prompt optimization. Bounded experiments with external artifacts.<br>**Used in** — [Learning](03-prompting-skills/prompts-and-skills.md#what-actually-learned) |
| <strong>[SWE-Gym](https://arxiv.org/abs/2412.21139), 2025-06-06 v2 and [R2E-Gym](https://arxiv.org/abs/2504.07164), 2025-04-09 v1</strong><br>**Finding and boundary** — Training agents and verifiers, including synthetic tasks. Software environments with executable checks.<br>**Used in** — [Learning](03-prompting-skills/prompts-and-skills.md#what-actually-learned) |
| <strong>[Arctic-SWE](https://arxiv.org/abs/2610.24914), 2026-10-17 and [SWE-Gym audit](https://arxiv.org/abs/2611.30207), 2026-11-23, both v1</strong><br>**Finding and boundary** — Preliminary training studies. Infrastructure and wrong reward labels confound algorithm comparisons.<br>**Used in** — [Learning](03-prompting-skills/prompts-and-skills.md#what-actually-learned) |
| <strong>[HumanEval](https://arxiv.org/abs/2107.03374), 2021-07-14 v2 and [τ-bench](https://arxiv.org/abs/2406.12045), 2024-06-17 v1</strong><br>**Finding and boundary** — At least one pass versus all passes. Code generation and simulated service tasks use different graders.<br>**Used in** — [Evals](06-evals/index.md), [score sheet](09-playbooks/score-a-run.md) |
| <strong>[MT-Bench](https://arxiv.org/abs/2306.05685), 2023-12-24 v4</strong><br>**Finding and boundary** — Position and verbosity bias in assistant judging. Calibrate on local tasks.<br>**Used in** — [Grading](06-evals/index.md#calibrate-the-grader) |
| <strong>[Anthropic evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), 2026-01-09, [NVIDIA](https://developer.nvidia.com/blog/how-to-evaluate-ai-agents-from-tool-calls-to-task-completion/), 2026-09-21 and [safety evaluations](https://www.anthropic.com/research/building-strong-safety-evaluations), 2026-11-13</strong><br>**Finding and boundary** — Practitioner methods for tool, outcome and conversation checks. No universal release threshold.<br>**Used in** — [Evals](06-evals/index.md) |
| <strong>[OpenAI design note](https://openai.com/index/designing-agents-to-resist-prompt-injection/), 2026-03-11 and [Claude Code postmortem](https://www.anthropic.com/research/april-23-postmortem), 2026-04-23</strong><br>**Finding and boundary** — Vendor design and incident reports. Limit consequences and exercise stale sessions. No guarantee against recurrence.<br>**Used in** — [Threat model](07-security/threat-model.md), [operations](09-playbooks/operate-agents.md) |

### Protocols

| Source and version · What it establishes · Used in |
| :--- |
| <strong>[MCP](https://modelcontextprotocol.io/specification/2026-07-28), [changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog), [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), 2026-07-28</strong><br>**What it establishes** — Normative request metadata, discovery and transport rules. Verify implementation versions separately.<br>**Used in** — [Tools](02-tools-mcp/tools-and-mcp.md) |
| <strong>[A2A](https://a2a-protocol.org/v1.0.1/specification/), [v1.0.1 release](https://github.com/a2aproject/A2A/releases/tag/v1.0.1), 2026-05-26</strong><br>**What it establishes** — Agent Card, message and task semantics. A service advertisement cannot establish trust.<br>**Used in** — [Handoffs](02-tools-mcp/tools-and-mcp.md#agent-to-agent-beside-tools) |
| <strong>[Agent Skills](https://agentskills.io/specification), living</strong><br>**What it establishes** — Required metadata for the file format. Host behavior varies.<br>**Used in** — [Skills](03-prompting-skills/prompts-and-skills.md), [template](09-playbooks/write-a-skill.md) |

## Posts

These historical leads come from the October edition. Their wording, access and shortened destinations were not independently verified in this revision.

| Date · Author · What it opened · Where it shows up |
| :--- |
| <strong>2026-10-10</strong><br>**Author** — [@oliviscusAI](https://x.com/oliviscusAI/status/2108786434991923251)<br>**What it opened** — bitnet.cpp and 1-bit inference<br>**Where it shows up** — [Efficient inference](05-runtime-infra/efficient-inference.md), [case study](08-case-studies/local-inference.md) |
| <strong>2026-10-09</strong><br>**Author** — [@fleyta88](https://x.com/fleyta88/status/2108619644399415565) · [related post](https://twitter.com/gippp69/status/2106744347836153989)<br>**What it opened** — A research agent that writes a wiki<br>**Where it shows up** — [Wiki memory](01-agent-patterns/wiki-memory.md), [how agents remember](01-agent-patterns/how-agents-remember.md), [patterns](01-agent-patterns/react-and-plan-execute.md), [research playbook](09-playbooks/research-agent.md), [case study](08-case-studies/compounding-wiki.md) |
| <strong>2026-10-10</strong><br>**Author** — [@ai_explorer25](https://x.com/ai_explorer25/status/2108746842620014807)<br>**What it opened** — Accounts to follow<br>**Where it shows up** — [Community](community.md) |
| <strong>2026-10-09</strong><br>**Author** — [@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655)<br>**What it opened** — Managed multi-agent workflows<br>**Where it shows up** — [Orchestration](04-multi-agent/orchestration.md), [case study](08-case-studies/managed-workflows.md) |
| <strong>2026-10-09</strong><br>**Author** — [@himanshubuildss](https://x.com/himanshubuildss/status/2108540618553356666)<br>**What it opened** — Libraries for building sites with an agent<br>**Where it shows up** — [Creative toolkits](03-prompting-skills/creative-toolkits.md), [case study](08-case-studies/motion-and-web-stacks.md) |
| <strong>2026-10-08</strong><br>**Author** — [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) · [related post](https://twitter.com/bober_smart/status/2103462864870686848)<br>**What it opened** — OmniRoute, a local model gateway<br>**Where it shows up** — [Gateways](02-tools-mcp/gateways-and-routing.md), [MCP](02-tools-mcp/tools-and-mcp.md), [supply chain](07-security/gateway-and-supply-chain.md), [review playbook](09-playbooks/review-a-gateway.md), [case study](08-case-studies/local-gateway.md) |
| <strong>2026-10-08</strong><br>**Author** — [@antigenco](https://x.com/antigenco/status/2108334286978113634)<br>**What it opened** — Antigen, a security agent<br>**Where it shows up** — [Find, review, fix, retest](07-security/find-fix-retest.md), [case study](08-case-studies/offensive-security-agent.md) |
| <strong>2026-10-08</strong><br>**Author** — [@thesupermannx](https://x.com/thesupermannx/status/2108098865073410484)<br>**What it opened** — LittleBit, sub-1-bit compression<br>**Where it shows up** — [Efficient inference](05-runtime-infra/efficient-inference.md), [case study](08-case-studies/local-inference.md) |
| <strong>2026-10-08</strong><br>**Author** — [@N01ennn](https://x.com/N01ennn/status/2108182955671580771) · [related post](https://twitter.com/n01ennn/status/2107826459804840072)<br>**What it opened** — Motion-design skill repositories<br>**Where it shows up** — [Creative toolkits](03-prompting-skills/creative-toolkits.md), [skills](03-prompting-skills/prompts-and-skills.md), [supply chain](07-security/gateway-and-supply-chain.md), [case study](08-case-studies/motion-and-web-stacks.md) |
| <strong>2026-10-08</strong><br>**Author** — [@ryancarson](https://x.com/ryancarson/status/2108286700468191266)<br>**What it opened** — Cloud agents and local licenses<br>**Where it shows up** — [Cloud and local](05-runtime-infra/cloud-and-local.md), [operate playbook](09-playbooks/operate-agents.md) |
| <strong>2026-10-10</strong><br>**Author** — [@undefinedKi](https://x.com/undefinedKi/status/2109020007103332636)<br>**What it opened** — Points at a survey of agent harness design. Quotes [an earlier post the same day](https://x.com/undefinedKi/status/2108911763257254302)<br>**Where it shows up** — [Harness engineering](01-agent-patterns/harness-engineering.md) |

## Papers and repositories

The foundational list complements the evidence record. For [local inference](08-case-studies/local-inference.md), BitNet v2 (2024-10-23) and its living README report CPU measurements. LittleBit v5 (2026-02-05) and the Samsung write-up distinguish storage from kernel timing. These are project results, without local reproduction. Guo et al. (2026-06-14 v1) synthesize prior harness work. Their comparisons do not isolate a causal effect.

| Work · Link · Cited from |
| :--- |
| <strong>bitnet.cpp</strong><br>**Link** — [microsoft/BitNet](https://github.com/microsoft/BitNet), [paper](https://arxiv.org/abs/2410.16144)<br>**Cited from** — [Efficient inference](05-runtime-infra/efficient-inference.md), [case](08-case-studies/local-inference.md) |
| <strong>LittleBit</strong><br>**Link** — [paper](https://arxiv.org/abs/2506.13771), [SamsungLabs/LittleBit](https://github.com/SamsungLabs/LittleBit), [Samsung Research](https://research.samsung.com/blog/LittleBit-Ultra-Low-Bit-Quantization-via-Latent-Factorization)<br>**Cited from** — [Efficient inference](05-runtime-infra/efficient-inference.md), [case](08-case-studies/local-inference.md) |
| <strong>claude-motion</strong><br>**Link** — [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion)<br>**Cited from** — [Creative toolkits](03-prompting-skills/creative-toolkits.md), [case](08-case-studies/motion-and-web-stacks.md), [playbook](09-playbooks/skills-and-craft.md) |
| <strong>Scrolltide</strong><br>**Link** — [scrolltide.co](https://scrolltide.co)<br>**Cited from** — [Creative toolkits](03-prompting-skills/creative-toolkits.md), [case](08-case-studies/motion-and-web-stacks.md), [playbook](09-playbooks/skills-and-craft.md) |
| <strong>CoALA</strong><br>**Link** — [paper](https://arxiv.org/abs/2309.02427)<br>**Cited from** — [How agents remember](01-agent-patterns/how-agents-remember.md) |
| <strong>Lost in the Middle</strong><br>**Link** — [paper](https://arxiv.org/abs/2307.03172)<br>**Cited from** — [How agents remember](01-agent-patterns/how-agents-remember.md) |
| <strong>Retrieval-augmented generation</strong><br>**Link** — [paper](https://arxiv.org/abs/2005.11401)<br>**Cited from** — [How agents remember](01-agent-patterns/how-agents-remember.md) |
| <strong>MemGPT</strong><br>**Link** — [paper](https://arxiv.org/abs/2310.08560)<br>**Cited from** — [How agents remember](01-agent-patterns/how-agents-remember.md) |
| <strong>ReAct</strong><br>**Link** — [paper](https://arxiv.org/abs/2210.03629)<br>**Cited from** — [How agents remember](01-agent-patterns/how-agents-remember.md), [patterns](01-agent-patterns/react-and-plan-execute.md) |
| <strong>Reflexion</strong><br>**Link** — [paper](https://arxiv.org/abs/2303.11366)<br>**Cited from** — [How agents remember](01-agent-patterns/how-agents-remember.md), [planning](01-agent-patterns/react-and-plan-execute.md) |
| <strong>Generative Agents</strong><br>**Link** — [paper](https://arxiv.org/abs/2304.03442)<br>**Cited from** — [How agents remember](01-agent-patterns/how-agents-remember.md) |
| <strong>Context engineering</strong><br>**Link** — [Anthropic, 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)<br>**Cited from** — [How agents remember](01-agent-patterns/how-agents-remember.md) |
| <strong>[Original SWE-bench](https://arxiv.org/abs/2310.06770)</strong><br>**Link** — 2023 benchmark design, distinct from Verified<br>**Cited from** — [Harness](01-agent-patterns/harness-engineering.md) |
| <strong>Agent system and harness design</strong><br>**Link** — [paper](https://arxiv.org/abs/2606.20683), [Awesome-Agent-Engineering](https://github.com/ggjy/Awesome-Agent-Engineering)<br>**Cited from** — [Harness engineering](01-agent-patterns/harness-engineering.md), [home](../README.md), [Operator](../paths/operator/README.md), [Power user](../paths/power-user/README.md) |

## Agent SDKs

[Builder](../paths/builder/README.md) uses the following pins. Both SDK examples made a tool call and handled a subsequent response against a local synthetic endpoint. A matching proposal passed, a stale room failed. This checks the integration path only. Account permissions, live model behavior, cost and service compatibility were not tested.

| Release · Interface and scope |
| :--- |
| <strong>[Python 0.27.0](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0), 2026-12-09</strong><br>[Quickstart](https://openai.github.io/openai-agents-python/quickstart/), Python 3.12.12. Runner, function tool, checked file. |
| <strong>[JS 0.23.2](https://github.com/openai/openai-agents-js/releases/tag/v0.23.2), 2026-12-09</strong><br>[Quickstart](https://openai.github.io/openai-agents-js/guides/quickstart/), [tools](https://openai.github.io/openai-agents-js/guides/tools/), Node 26.13.0, Zod 4.6.7. Proposal only. |

## Hosted products

Vendor documentation for [Hosted agents](10-hosted-agents/index.md). The prices, features and eligibility of a particular account require a fresh check. Dates distinguish historical announcements from mutable help pages.

| Source and date · Supported scope and limit |
| :--- |
| <strong>Grok Bot [overview](https://docs.grok.com/grok-bot/overview) and [FAQ](https://docs.grok.com/grok-bot/faq), living</strong><br>Shared computer and usage pools. Legacy contracts differ. |
| <strong>Meta [Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/), 2026-09-08, [EU expansion](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/), 2026-12-07 and [approvals](https://www.meta.com/help/superintelligence/1385290430137537/), living</strong><br>Dedicated VM, approval guidance and regional offer. No independent privacy assessment. |
| <strong>OpenAI [Dots](https://openai.com/index/introducing-dots/), 2026-09-29 with 2026-11-03 update, [help](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot), living</strong><br>Cloud runtime and changing setup options. Check workspace role. |
| <strong>Anthropic [Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) and [desktop use](https://claude.com/resources/articles/dispatch-and-computer-use), living</strong><br>Cloud and screen execution have distinct prerequisites. |
| <strong>Microsoft [computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use), updated 2026-12-04</strong><br>Machine credentials and per-step credits. Contract costs vary. |
| <strong>[smolagents](https://huggingface.co/docs/smolagents/main/reference/agents), main, living</strong><br>Framework configuration options. Check the installed package. |
| <strong>[Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/workflow-runs), living</strong><br>Background execution and events for [managed workflows](08-case-studies/managed-workflows.md). No performance comparison. |
| <strong>Google [Gemini agent for business](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/), 2026-12-09</strong><br>Workspace rollout and preview of minis with distinct identities. Check tenant and preview access. |
| <strong>Salesforce [Service Assistant release notes](https://help.salesforce.com/s/articleView?id=release-notes.rn_sra_builder.htm&language=en_US&release=264&type=5), effective 2026-12-02</strong><br>Agentforce Builder transition, conditions and versions. Existing deployments can differ. |
| <strong>Google [third-party access pilot](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/), 2026-12-09</strong><br>Eligible personal AI Ultra users and clients through 2027-01-09 as announced. Verify current allowance. |
| <strong>Anthropic [Claude Code](https://code.claude.com/docs/en/overview) and [terms overview](https://code.claude.com/docs/en/legal-and-compliance), living</strong><br>Supported clients and applicable terms depend on how the product is used. |
| <strong>[GitHub Copilot](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github) and [Codex Cloud](https://learn.chatgpt.com/docs/cloud), living</strong><br>Session and environment choices. Repository and organization settings can narrow access. |
| <strong>[Cursor cloud subagents](https://cursor.com/changelog/cloud-in-agents-window), 2026-06-17</strong><br>Version 3.7 snapshot setup and delegation. No claim about speed or availability today. |
| <strong>[Amazon Bedrock AgentCore Runtime](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agents-tools-runtime.html) and [Claude Managed Agents overview](https://platform.claude.com/docs/en/managed-agents/overview), living</strong><br>Framework hosting and managed harness options. Neither proves an external write succeeded. |
| <strong>Google [managed agents announcement](https://blog.google/innovation-and-ai/technology/developers-tools/managed-agents-gemini-api/), 2026-05-19 and [Gemini API](https://ai.google.dev/gemini-api/docs), living</strong><br>Antigravity sandbox and files. Check the current API before reusing a launch example. |

## Agent software

The [product map](10-hosted-agents/product-map.md) uses the [Open Source Definition](https://opensource.org/osd) for software. The links below pin code and root licenses to project tags. Dates use the release publication time in UTC. Check dependencies, separately packaged components, model terms and hosting agreements before reuse.

Use this record alongside [open-source assistants](10-hosted-agents/open-assistants.md), [coding agents](10-hosted-agents/coding-agents.md) and [frameworks and managed runs](10-hosted-agents/agent-runtimes.md). **Established** here means the project documents a feature or publishes a license. No independent performance or security review is implied.

| Release · Published · Code and scope |
| :--- |
| <strong>[Qwen Code v0.30.0](https://github.com/QwenLM/qwen-code/releases/tag/v0.30.0)</strong><br>**Published** — 2026-12-13<br>**Code and scope** — [Project](https://github.com/QwenLM/qwen-code/tree/v0.30.0) · [Apache-2.0](https://github.com/QwenLM/qwen-code/blob/v0.30.0/LICENSE). CLI release with multiple providers. Desktop and SDK tags are separate. |
| <strong>[Codex CLI v0.177.4](https://github.com/openai/codex/releases/tag/rust-v0.177.4)</strong><br>**Published** — 2026-12-12<br>**Code and scope** — [Project](https://github.com/openai/codex/tree/rust-v0.177.4) · [Apache-2.0](https://github.com/openai/codex/blob/rust-v0.177.4/LICENSE). Local coding client. Cloud environments have separate controls. |
| <strong>[Hermes Agent v1.0.3](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.3)</strong><br>**Published** — 2026-12-12<br>**Code and scope** — [Project](https://github.com/NousResearch/hermes-agent/tree/v1.0.3) · [MIT](https://github.com/NousResearch/hermes-agent/blob/v1.0.3/LICENSE). Memory and skill creation. The license file also covers the limits on credential reuse. |
| <strong>[LangGraph 1.3.3](https://github.com/langchain-ai/langgraph/releases/tag/1.3.3)</strong><br>**Published** — 2026-12-12<br>**Code and scope** — [Project](https://github.com/langchain-ai/langgraph/tree/1.3.3) · [MIT](https://github.com/langchain-ai/langgraph/blob/1.3.3/LICENSE). Stateful workflows. The application still needs durable storage. |
| <strong>[OpenClaw v2026.12.10](https://github.com/openclaw/openclaw/releases/tag/v2026.12.10)</strong><br>**Published** — 2026-12-12<br>**Code and scope** — [Project](https://github.com/openclaw/openclaw/tree/v2026.12.10) · [MIT](https://github.com/openclaw/openclaw/blob/v2026.12.10/LICENSE). Gateway, channels and model plugins. The tag and publication dates differ. |
| <strong>[OpenHands v1.54.0](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0)</strong><br>**Published** — 2026-12-12<br>**Code and scope** — [Project](https://github.com/OpenHands/OpenHands/tree/v1.54.0) · [MIT](https://github.com/OpenHands/OpenHands/blob/v1.54.0/LICENSE). Agent Canvas and backend selection. Check each connected worker separately. |
| <strong>[Claude Code v2.1.346](https://github.com/anthropics/claude-code/releases/tag/v2.1.346)</strong><br>**Published** — 2026-12-11<br>**Code and scope** — Release notes and product documentation. A public changelog gives no open-source grant for the client. |
| <strong>[goose v1.63.0](https://github.com/aaif-goose/goose/releases/tag/v1.63.0)</strong><br>**Published** — 2026-12-10<br>**Code and scope** — [Project](https://github.com/aaif-goose/goose/tree/v1.63.0) · [Apache-2.0](https://github.com/aaif-goose/goose/blob/v1.63.0/LICENSE). Desktop and command line. The included oi-kit has its own maturity limits. |
| <strong>[Kimi Code CLI 2.10.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.10.0)</strong><br>**Published** — 2026-12-10<br>**Code and scope** — [Project](https://github.com/MoonshotAI/kimi-code/tree/%40moonshot-ai/kimi-code%402.10.0) · [MIT](https://github.com/MoonshotAI/kimi-code/blob/%40moonshot-ai/kimi-code%402.10.0/LICENSE). Terminal client. The [previous Python project](https://github.com/MoonshotAI/kimi-cli) is archived. |
| <strong>[Google ADK for Python v2.16.1](https://github.com/google/adk-python/releases/tag/v2.16.1)</strong><br>**Published** — 2026-12-09<br>**Code and scope** — [Project](https://github.com/google/adk-python/tree/v2.16.1) · [Apache-2.0](https://github.com/google/adk-python/blob/v2.16.1/LICENSE). Workflow runtime. This pin covers the Python project. |
| <strong>[OpenAI Agents SDK v0.27.0](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0)</strong><br>**Published** — 2026-12-09<br>**Code and scope** — [Project](https://github.com/openai/openai-agents-python/tree/v0.27.0) · [MIT](https://github.com/openai/openai-agents-python/blob/v0.27.0/LICENSE). Python handoffs and tools. See the separate SDK test record above. |
| <strong>[OpenCode v2.5.1](https://github.com/anomalyco/opencode/releases/tag/v2.5.1)</strong><br>**Published** — 2026-12-09<br>**Code and scope** — [Project](https://github.com/anomalyco/opencode/tree/v2.5.1) · [MIT](https://github.com/anomalyco/opencode/blob/v2.5.1/LICENSE). Plan and build modes. This tag covers the application, not a daemon release. |
| <strong>[Browser Use 1.0.12](https://github.com/browser-use/browser-use/releases/tag/1.0.12)</strong><br>**Published** — 2026-12-08<br>**Code and scope** — [Project](https://github.com/browser-use/browser-use/tree/1.0.12) · [MIT](https://github.com/browser-use/browser-use/blob/1.0.12/LICENSE). Browser control from Python. Cloud services are separate. |

## Continue

- [How to read a claim](how-to-read.md)
- [Guide map](README.md)

---

[Map](README.md) | [Paths](learning-paths.md) | [Glossary](glossary.md) | [References](references.md)
