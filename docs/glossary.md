<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/sections/00-foundations-dark.png">
  <img src="../assets/sections/00-foundations-light.png" alt="Foundations" width="100%">
</picture>
</p>

<p>
  <a href="../paths/explorer/README.md"><img src="../assets/badges/level-explorer.svg" alt="Explorer" height="28"></a>
</p>

# Glossary

<p><strong>You are here:</strong> Glossary · <a href="../paths/explorer/README.md">Explorer</a><br>
<strong>Next:</strong> <a href="00-foundations/what-is-an-agent.md">What is an agent</a></p>


Short definitions in the sense this guide uses them. A **per post** row is vocabulary that arrived in a cited post.

| <img src="../assets/native/path.svg" width="17" alt=""> Path | Explorer |
| :--- | :--- |
| <img src="../assets/native/time.svg" width="17" alt=""> Time | Dip in as you read |
| <img src="../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | Nothing |

### A2A / agent-to-agent

Agent-to-agent describes delegation in general. [A2A](02-tools-mcp/tools-and-mcp.md#agent-to-agent-beside-tools) is a specific protocol for exchanging messages and managing tasks. Its Agent Card describes a service interface. The exercise below uses the same words for a human worksheet.

### Agent

In this guide, a system that delegates some next-step decisions to a model and acts on feedback toward a goal. [Agency and autonomy](00-foundations/what-is-an-agent.md#how-much-choice-does-the-job-need) can vary independently.

### Agent card

A one-page sketch of an agent you might run: the six parts, a stop rule, and one traced task. The exercise is [your first agent](09-playbooks/first-agent.md).

### Agent host

The application a person uses: an IDE, a terminal, a chat product, a script.

### Agent loop

Perceive, plan, act, observe, remember, then stop or continue. See [the loop](00-foundations/the-agent-loop.md).

### AES-256-GCM

An established authenticated encryption mode. The OmniRoute post claims local API keys are encrypted with it (**per post**).

### Checkpoint

Saved execution state from which work can resume. [Check external effects](01-agent-patterns/harness-engineering.md#resume-without-repeating-a-write) before retrying.

### Compaction

Summarizing a context window that is about to fill, then continuing from that summary. It is a property of a long run, not a gateway that shortens a request before it is sent. The summary must not be the only copy of the decision. See [how agents remember](01-agent-patterns/how-agents-remember.md).

### Context window

The text the model can see on one call. It is finite. Anything that must outlive the call has to be stored elsewhere. In the memory split this guide uses, the window is working memory.

### Context compression

Shortening input by selecting, rewriting or removing information. A gateway can do this before dispatch. Compaction summarizes accumulated history to continue a run.

### Episodic memory

A stored trace of what happened: steps, tool results, and reflections on those runs. It lives outside the window, in a log or a note the next run can search. See [how agents remember](01-agent-patterns/how-agents-remember.md).

### Eval

A repeatable check that an agent still does the job. Task success, trajectory quality, and cost per success are the three this guide starts with. See [evals](06-evals/index.md).

### Execution harness

The runtime around a foundation model: observation, context, control, action, state, and verification. The model proposes. The harness decides what it sees, what it may do, and whether the run holds. See [harness engineering](01-agent-patterns/harness-engineering.md).

### Fallback

Routing the same request to the next model or provider after an error or an empty quota. HTTP 429 (Too Many Requests) is the status the OmniRoute post names.

### Gateway

A local or remote service that exposes one API and forwards calls to many model providers. See [gateways](02-tools-mcp/gateways-and-routing.md).

### Groundedness

Whether a claim is supported by the cited evidence. An outdated document can support an inaccurate answer.

### Hybrid retrieval

Combining lexical matches with semantic similarity. A reranker reorders the shortlist against the question. See [retrieval diagnosis](01-agent-patterns/how-agents-remember.md#locate-missing-evidence).

### Harness engineering

Designing the runtime as a first-class object, matched to the task, rather than treating agent quality as a property of the model alone. The four eras and the six parts are [harness engineering](01-agent-patterns/harness-engineering.md).

### Hosted agent

A service that runs some or all of the harness for you: the computer, the memory, and the approval gate. The current reading is [hosted agents](10-hosted-agents/index.md).

### Human review gate

A person accepts a change before it lands. Central to the [security loop](07-security/find-fix-retest.md).

### Idempotency

Repeating the same operation has the same intended effect as performing it once. A timeout alone says nothing about that property.

### Lead agent

The agent that writes the plan and later combines results. Worker agents do slices of that plan. **Per post** for Claude Managed Agents ([@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655)); the pattern itself is taught as synthesis on top of that report.

### Managed runtime

A service that operates the environment where a worker runs. Some services also provide the decision loop. Compare [frameworks and managed runs](10-hosted-agents/agent-runtimes.md).

### MCP (Model Context Protocol)

An open protocol for connecting an agent host to tools and data sources. Established. The OmniRoute post also claims MCP support (**per post**).

### Memory

Information a later decision can use. Working state may include the model input and controller data. Episodes, facts and procedures can be stored in several forms. See [memory](01-agent-patterns/how-agents-remember.md).

### OpenAI-compatible API

An HTTP API that accepts the same kind of chat request a client already sends to OpenAI's API, so the client can change its base URL. Established idea. OmniRoute claims to offer one (**per post**).

### Open-source software

Software whose license permits use, modification and redistribution under the [Open Source Definition](https://opensource.org/osd). Check the [exact component and release](references.md#agent-software).

### Open weights

A model's learned numerical parameters are available to download. The licensing terms and availability of training code or data can vary. [Separate the model from the agent](10-hosted-agents/product-map.md#what-does-open-mean-here).

### pass@k and pass^k

[Repeated trials](06-evals/index.md#one-win-or-every-time) measuring at least one success or all successes respectively, in k attempts at the same task.

### Per post

A claim that comes from a cited post and is not independently verified in this guide. See [how to read](how-to-read.md).

### Phase

A stage in a multi-agent plan. Later phases can read earlier results. The merge happens after the last phase.

### Plan-and-execute

Write a plan, carry out the steps, and revise the plan when an observation surprises you. See [patterns](01-agent-patterns/react-and-plan-execute.md).

### Procedural memory

A stored way of working: a skill, a schema, or a checklist. Reviewed like code, loaded when the job matches. See [how agents remember](01-agent-patterns/how-agents-remember.md).

### Prompt injection

Untrusted text (a web page, a ticket, a file) that tries to steer the model into using its tools. Named here as a threat, without procedures. See [threat model](07-security/threat-model.md).

### RAG

Retrieval-augmented generation: fetch passages and put them in the context window for this call. The index can persist even if no new conclusion is stored. See [how agents remember](01-agent-patterns/how-agents-remember.md).

### Raw source

Material kept as it arrived. In a research wiki, the `raw/` folder. In this guide, the original post, linked from the page that uses it.

### ReAct

The established pattern of interleaving a bit of reasoning with an action and an observation, associated with the ReAct line of work. See [patterns](01-agent-patterns/react-and-plan-execute.md).

### Reflection

A judgment about a run, stored where the next run will see it before repeating the mistake. A critique that no later step reads is not one. See [how agents remember](01-agent-patterns/how-agents-remember.md).

### Schema

An explicit contract. A tool schema describes fields and types. A wiki schema gives maintainers rules for edits and evidence. Neither proves factual correctness.

### Self-hosted agent

You operate the worker on a machine you control. It may still use a remote model or tool. [Trace a request](10-hosted-agents/open-assistants.md#follow-a-single-message).

### Semantic memory

A maintained statement of what is true, with a source, and an explicit gap when you do not know. In this guide, a wiki page. See [how agents remember](01-agent-patterns/how-agents-remember.md).

### Skill

A packaged procedure the agent can load: steps, checks, and sometimes code. A skill is narrower than a system prompt and easier to review. See [prompts and skills](03-prompting-skills/prompts-and-skills.md).

### Stop condition

The rule that ends the loop: the goal is met, the budget is spent, a person takes over, or a step has failed twice.

### Tool

A function the model may call: search, read a file, run a test, open a ticket. Tools have a name, a schema, a result, required permissions and possible side effects.

### Verification and governance

The harness part that checks and constrains a run: tests, approval gates, sandboxes, rollback, budgets, and an audit trail. A prompt that says "be careful" is not this part. See [harness engineering](01-agent-patterns/harness-engineering.md) and the [threat model](07-security/threat-model.md).

### Trajectory

The sequence of steps an agent took, not only the final answer. Evals that read trajectories catch lucky answers.

### Workflow

A sequence whose control paths are defined in code. It can include model calls and bounded agent steps. See [foundations](00-foundations/what-is-an-agent.md).

### Weight update

A training step that changes learned model parameters. Prompts, retrieved notes and external skill files can change behavior with fixed weights. See [learning](03-prompting-skills/prompts-and-skills.md#what-actually-learned).

### Wiki

Maintained, linked pages. Searched before raw sources. Updated before the run ends.

### Working memory

The context window for this call. Rebuilt every time. If a fact has to survive, it does not live only here. See [how agents remember](01-agent-patterns/how-agents-remember.md).

### Write-back

Saving a conclusion outside the window so a later run can open it without the transcript. Retrieval can use existing memory without changing it.

## Continue

- [What is an agent](00-foundations/what-is-an-agent.md)
- [Evidence and sources](references.md)

---

[Map](README.md) | [Paths](learning-paths.md) | [Glossary](glossary.md) | [References](references.md)
