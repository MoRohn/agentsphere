<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/harness-hero-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/harness-hero-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/harness-hero-dark.svg">
  <img src="../../assets/diagrams/harness-hero-light.svg" alt="The model proposes. The harness decides. Six parts orbit the model." width="100%">
</picture>
</p>

<p>
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
  &nbsp;
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# Harness engineering

<p><strong>You are here:</strong> Harness engineering · <a href="../../paths/builder/README.md">Builder</a> · <a href="../../paths/operator/README.md">Operator</a><br>
<strong>Next:</strong> <a href="how-agents-remember.md">How agents remember</a></p>


An agent is a model plus the system around it. The model suggests the next step. The system decides what the model sees, which actions are allowed, where notes live, and how a failure is caught. This guide calls that system the **harness**. [What is an agent](../00-foundations/what-is-an-agent.md) uses a different list of six: the pieces you can point at in a product. The six on this page are what that system does.

**Why it matters.** Swapping the model does not add a missing file or a missing check. The [Builder guide](../../paths/builder/README.md) builds a small harness you can run: a loop, one tool, a notes file, a skill, and a check. This page names the six jobs that system is doing.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder, then Operator |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 25 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [The agent loop](../00-foundations/the-agent-loop.md) and [how agents remember](how-agents-remember.md) |

The source for this page is Guo, Hao, Wang, Fan, Luo, Li, Gao, Mei, Peng, Xu, Dong, Wu, Zheng, Han, Wang, Xu, and Wang, [From Question Answering to Task Completion: A Survey on Agent System and Harness Design](https://arxiv.org/abs/2606.20683) (arXiv:2606.20683, 2026). A shelf of the papers it discusses is [ggjy/Awesome-Agent-Engineering](https://github.com/ggjy/Awesome-Agent-Engineering). An X post by [@undefinedKi](https://x.com/undefinedKi/status/2109020007103332636) pointed this guide at the survey.

## What you will be able to do

- Separate the model from the harness, and name the six runtime parts.
- Place a task's pressure on the part that will actually fail.
- Read a benchmark score as a model–harness pair, including the SWE-bench Verified comparisons the survey reports.
- Write a harness checklist before you add another tool.

## The model is necessary, and it is not the whole agent

At the functional level, an agent perceives an environment, keeps state, decides, acts, and adapts from feedback. That loop is older than language models. At the implementation level, an LLM agent is the model coupled to an execution harness. The survey writes that as a model plus six runtime responsibilities: observation, context, control, action, state, and verification/governance.

The model supplies language, planning, and action proposals. It does not, by itself, define the observations, the permissions, the store, the check, or the recovery. A proposal is not yet an executed action. The harness validates, dispatches, observes, and sometimes rejects it.

> [!TIP]
> **Established.** Guo et al. treat agent performance as a property of the model–harness pairing. The same model under a different runtime is a different system. The post's wording of that claim is a pointer. The argument below follows the paper.

## Six parts, one runtime

<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/harness-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/harness-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/harness-dark.svg">
  <img src="../../assets/diagrams/harness-light.svg" alt="Six harness cards: observation, context, control, action, state, and verification, around the model." width="100%">
</picture>
</p>

The figure is the implementation view. Read it as a coupled loop. Improving one part moves pressure onto another: a richer observation costs context, a wider action needs a stronger check, and a longer memory can feed the model a stale fact.

| Part · The job · The tradeoff the survey names · Where this guide already teaches it |
| :--- |
| <strong>**Observation**</strong><br>**The job** — Turn the environment into something the next decision can use: a diff, a log, a page, a DOM<br>**The tradeoff the survey names** — Richer views ground the model, and they add noise and cost<br>**Where this guide already teaches it** — The observe step of [the loop](../00-foundations/the-agent-loop.md) |
| <strong>**Context**</strong><br>**The job** — Choose what enters this call, and in what form<br>**The tradeoff the survey names** — A raw history keeps detail and does not scale. A summary is cheaper and can drop the decision<br>**Where this guide already teaches it** — [How agents remember](how-agents-remember.md) |
| <strong>**Control**</strong><br>**The job** — Advance the run: plan, act, retry, delegate, hand off, or stop<br>**The tradeoff the survey names** — A freer loop adapts, and it drifts. A tighter plan is stable, and it can overconstrain<br>**Where this guide already teaches it** — [ReAct](react-and-plan-execute.md) and [orchestration](../04-multi-agent/orchestration.md) |
| <strong>**Action**</strong><br>**The job** — Map a proposal onto a real operation, with a schema and a permission<br>**The tradeoff the survey names** — Low-level tools are general and brittle. Higher-level tools narrow the choices but can hide side effects<br>**Where this guide already teaches it** — [Tools and MCP](../02-tools-mcp/tools-and-mcp.md) |
| <strong>**State**</strong><br>**The job** — Persist plans, checkpoints, diffs, logs, and artifacts past the window<br>**The tradeoff the survey names** — Storing more helps the next step, until the store is stale or impossible to search<br>**Where this guide already teaches it** — [Wiki memory](wiki-memory.md) |
| <strong>**Verification**</strong><br>**The job** — Test, constrain, and repair: assertions, sandboxes, approval, rollback, budget, audit<br>**The tradeoff the survey names** — Looser limits explore further. Tighter limits block harm, and they can block the task<br>**Where this guide already teaches it** — [Threat model](../07-security/threat-model.md) and [the review gate](../07-security/find-fix-retest.md) |

The mapping from the functional loop to these parts is many-to-many. Perception needs both the observation interface and the context manager. Feedback needs the check, the control decision, and a state update. Memory in the abstract becomes, in a real system, context selection plus an artifact store.

Four design principles recur in the survey's account of this phase:

| Principle · What to build |
| :--- |
| <strong>**Legibility**</strong><br>Expose the right state, at a level the next decision can use |
| <strong>**Mechanical enforcement**</strong><br>Put safety and reproducibility in the runtime. A prompt that says "be careful" is not a gate |
| <strong>**Verification in the loop**</strong><br>A long run without an intermediate check is brittle |
| <strong>**Explicit artifacts**</strong><br>Plans, logs, diffs, and summaries exist as objects a later step, or a person, can open |

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-harness-engineering-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-harness-engineering-wide.svg">
  <img src="../../assets/native/flow-harness-engineering-wide.svg" alt="1 Observation · 2 Context · Foundation model · 3 Control · 4 Action · 5 State and artifacts · 6 Verification" width="100%">
</picture>

The SVG is the designed figure. This block is the same cycle in a form you can edit.

## Four eras, all still in use

The survey organizes the literature as four paradigms. Each one answered a limit of the one before it. They are a lens, not a calendar. A prompt, a context policy, a harness, and a trained model can all be present in one system.

<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/harness-eras-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/harness-eras-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/harness-eras-dark.svg">
  <img src="../../assets/diagrams/harness-eras-light.svg" alt="Four eras: prompt, context, harness, and co-evolution. Later eras do not retire earlier ones." width="100%">
</picture>
</p>

| Era · The question it answers · Where it stops |
| :--- |
| <strong>**Prompt engineering**</strong><br>**The question it answers** — How do I ask so the model uses a capability it already has?<br>**Where it stops** — It does not supply missing knowledge, hold changing state, or recover from a bad action |
| <strong>**Workflows and context engineering**</strong><br>**The question it answers** — What information, tools, and artifacts should this step see?<br>**Where it stops** — The input can be excellent and the run can still drift, with no structural check |
| <strong>**Harness engineering**</strong><br>**The question it answers** — How does the runtime keep the whole trajectory on track?<br>**Where it stops** — Hand-built policies still have to be designed, searched, or edited |
| <strong>**Agent-native training and co-evolution**</strong><br>**The question it answers** — Which behaviors move into the model, and how do model and harness improve together?<br>**Where it stops** — Training does not remove the runtime. Access, state, and safety stay outside the weights |

Inside the harness era, the survey marks two further moves. A multi-model harness routes different models to plan, act, or check. A learnable harness treats those runtime policies as objects you can edit or search, with the base model held fixed. Co-evolution is the later question: when the model, the harness, and the improvement loop are updated from traces, under verification and a budget.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-harness-engineering-2-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-harness-engineering-2-wide.svg">
  <img src="../../assets/native/flow-harness-engineering-2-wide.svg" alt="1 Prompt · 2 Context · 3 Harness · 4 Co-evolve" width="100%">
</picture>

## Match the harness to the task

A domain label is a weak description. The survey asks which runtime part absorbs the failure budget. Horizon stresses context, state, and control. The environment stresses observation, action, and the safety boundary. Autonomy stresses verification, logging, and recovery.

The coarsest cut is how long the task is. The survey's levels:

| Level · Shape · Primary bottleneck |
| :--- |
| <strong>L1</strong><br>**Shape** — One step<br>**Primary bottleneck** — Context, and a local check |
| <strong>L2</strong><br>**Shape** — A few steps<br>**Primary bottleneck** — Action, state, verification |
| <strong>L3</strong><br>**Shape** — Long horizon<br>**Primary bottleneck** — Context, state, control |
| <strong>L4</strong><br>**Shape** — Open-ended<br>**Primary bottleneck** — Verification, control, and a stop |

The transition the survey calls the consequential one is L2 to L3. A short task can live in one window. A long one needs plans, failed attempts, and partial results to survive that window.

Across domains, the survey's bottleneck migration is: verification in software engineering, observation and action in web and GUI work, context and state in research, verification again in medicine because the constraint is safety, and the control loop in embodied settings. The reusable rules sit under the domain names.

| If the task has · The failure you should expect · Build this |
| :--- |
| <strong>A long horizon</strong><br>**The failure you should expect** — State drift<br>**Build this** — Checkpoints, summaries, and artifacts. Design context and the store together |
| <strong>Partial observability</strong><br>**The failure you should expect** — The model acts on a guess about hidden state<br>**Build this** — Structured observations, at the level of the next action |
| <strong>A strong oracle</strong><br>**The failure you should expect** — You can tell pass from fail mechanically<br>**Build this** — A verifier loop and a repair cycle. Coding tests are the clear case |
| <strong>A weak or delayed oracle</strong><br>**The failure you should expect** — A fluent ending that nobody can check<br>**Build this** — Provenance, intermediate review, and a person who accepts the write |
| <strong>Irreversible actions</strong><br>**The failure you should expect** — A side effect you cannot undo<br>**Build this** — A sandbox, a permission gate, and rollback where rollback exists |
| <strong>High autonomy</strong><br>**The failure you should expect** — No one is watching the next step<br>**Build this** — Logs, a budget, and a rule for when to stop or escalate |

Report the pressure with the score. A benchmark is informative when it stresses the same part your deployment will stress. A leaderboard that names only the model has left out the harness.

## What the SWE-bench results show

The [original SWE-bench](https://arxiv.org/abs/2310.06770) tests software fixes. The [2024 Verified release](https://openai.com/index/introducing-swe-bench-verified/) selected 500 human-reviewed problems. Section 7.3 of Guo et al. compares public results across model and harness pairings. Treat those comparisons as clues. A change of reasoning budget, model snapshot, tests or retry count can move the result too.

In its [2026 audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), OpenAI reported tests rejecting valid alternatives in a subset selected for frequent failures, plus evidence of exposure to benchmark material. The error fraction from that subset cannot be projected onto all problems. Human screening improved the selection process without making each test infallible. A passing patch may exploit a narrow test and a failing one may still solve the issue.

**Synthesis.** Before attributing a gain, freeze the task snapshot, environment, evaluator and spend limit. Run the old and new harness on the same model, then try a second model on each if the budget permits. Compare outcomes within each pair and inspect disagreements. A gain that disappears with a different model suggests an interaction. [Evals](../06-evals/index.md) explains how to report it.

## Resume without repeating a write

A checkpoint is a durable record of where to restart. A transcript alone cannot tell you whether a remote service committed a write. Here is a **conceptual** control loop for one approved update.

1. Persist the job ID, owner, goal, source revision, plan cursor, completed result IDs, remaining budget and expiry. Keep credentials out. Take a lease so two workers cannot both own the same step. Reject commits from expired owners.
2. Before each step check cancellation, elapsed time, turns, tool calls and spend. Reserve a share for verification. Validate the proposed operation and its arguments against policy. Pause for approval of the exact destination and content if required.
3. Save the intended change and a stable operation ID **before** calling the service. An idempotent operation has the same intended effect when repeated. Where supported, have the service bind that ID to one caller and payload, recording the result atomically with the change.
4. If the worker dies after the service saves the note, the checkpoint still says pending. On restart recheck access, approval and versions. Query by operation ID. If confirmed, read back and advance. Retry only under a documented duplicate-suppression guarantee still in force, with the same ID and intent. Otherwise stop for reconciliation.
5. Persist the verified result and next cursor. If a newer invitation invalidates the plan, discard dependent steps, revise the plan and obtain fresh approval. Never reset the budget just because the worker restarted.

**Try the boundary.** Simulate a crash before dispatch, after dispatch and after commit. Require at most one change, a truthful final status and no replay of an expired approval. Also test cancellation during a call. Stopping future steps cannot undo an action in flight.

[LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) describes thread checkpoints. Its [interrupt documentation](https://docs.langchain.com/oss/python/langgraph/interrupts) says the interrupted node restarts from its beginning. [AWS's idempotency discussion](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) explains client request IDs and late arrivals. These are separate guarantees. Storage, version migration and reconciliation add work. For a short read-only job, restarting from fresh inputs can be cheaper.

## Patterns worth copying

| Pattern · Use it when · Leave it when |
| :--- |
| <strong>**Name the pair**</strong><br>**Use it when** — You are comparing two agents or two scores<br>**Leave it when** — You only changed a prompt and you already know which runtime you held fixed |
| <strong>**Observation co-designed with action**</strong><br>**Use it when** — The model keeps missing the state it needs in order to act<br>**Leave it when** — The environment is already a clean API with a schema |
| <strong>**Externalize the long horizon**</strong><br>**Use it when** — The task is L3 or L4<br>**Leave it when** — The whole job fits in one call |
| <strong>**Verifier loop**</strong><br>**Use it when** — A test, a build, or a checker can fail the step<br>**Leave it when** — The only judge is a fluent paragraph |
| <strong>**Provenance instead of a fake oracle**</strong><br>**Use it when** — The task is research, synthesis, or a weak check<br>**Leave it when** — You already have a mechanical pass/fail |
| <strong>**Gate the irreversible step**</strong><br>**Use it when** — The action sends, deletes, pays, or writes to a shared system<br>**Leave it when** — The action is a read in a sandbox |
| <strong>**Small harness, sharp interface**</strong><br>**Use it when** — You are tempted to add a framework before the observation is legible<br>**Leave it when** — The missing piece is a real permission or a real check, and the small loop cannot express it |

## Checklist

- [ ] The model and the harness are named separately.
- [ ] The task level is written: L1, L2, L3, or L4.
- [ ] The bottleneck part is named: observation, context, control, action, state, or verification.
- [ ] Observation shows the state the next decision needs, and it leaves the rest out.
- [ ] Context is assembled for this step. The transcript is not the only copy of the decision.
- [ ] Control has a stop, a retry limit, and a rule for delegation.
- [ ] Every action has a schema, a permission, and a result the next step can read.
- [ ] State that must outlive the window is an artifact: a page, a diff, a checkpoint, or a log.
- [ ] Checks that matter are enforced by the runtime. A sentence in the prompt is not a gate.
- [ ] A reported score names the harness and the reasoning setting, not only the model.

## Worked example

Task: a hypothetical research agent for this guide. The job is L3. The oracle is weak, because a page can sound finished and still invent a source. The survey's configuration for that pressure is provenance, intermediate review, and artifacts. This mapping is the guide's, laid onto the six parts.

| Part · Proposed contract |
| :--- |
| <strong>Observation</strong><br>The raw source, left intact, plus the page the last run wrote |
| <strong>Context</strong><br>The question, the skill, and the one page that matches. The corpus stays on disk |
| <strong>Control</strong><br>Search notes, then sources, then write back, then stop. One retry on a failed fetch |
| <strong>Action</strong><br>Read a URL. Write a page. No send, no delete |
| <strong>State</strong><br>`raw/` for the source, a wiki page for the conclusion, a log line for the change |
| <strong>Verification</strong><br>The page has an answer, a URL, and a gap. A person accepts a write that would leave the repo |

A fail is a confident paragraph whose repository name is in neither the notes nor the source. That failure is a verification miss, not a reason to swap the model first. Grade it with [score a run](../09-playbooks/score-a-run.md). If the same miss happens twice, [unstick the loop](../09-playbooks/unstick-a-loop.md) at the first failed step.

## Check yourself

1. Which six runtime parts sit around the model?
2. Why can two runs of the same model resolve different shares of SWE-bench Verified?
3. A research task has no unit test. Which harness response does the survey recommend instead of a verifier loop?

## Sources

- [From Question Answering to Task Completion: A Survey on Agent System and Harness Design](https://arxiv.org/abs/2606.20683) — Guo et al., arXiv:2606.20683, 2026. The model-plus-harness thesis, the six components, the four paradigms, the task-to-harness mapping, and the SWE-bench Verified synthesis in Section 7.3.
- [Awesome-Agent-Engineering](https://github.com/ggjy/Awesome-Agent-Engineering) — the survey's collection of related papers and systems.
- [SWE-bench](https://arxiv.org/abs/2310.06770) — Jimenez et al., 2023. The benchmark the survey's Section 7.3 reads.
- [@undefinedKi](https://x.com/undefinedKi/status/2109020007103332636) — 2026-10-10. The post that pointed this guide at the survey. It quotes [an earlier post the same day](https://x.com/undefinedKi/status/2108911763257254302). The survey supplies the framework.

The checklist, the pattern table, and the worked example are this guide's organization of the survey.

## Continue

- [Compare products by the parts you control](../10-hosted-agents/product-map.md)
- Memory, as the context manager and the state store: [How agents remember](how-agents-remember.md) and [wiki memory](wiki-memory.md)
- Tools, as the action interface: [Tools and MCP](../02-tools-mcp/tools-and-mcp.md)
- Several models in one control loop: [Orchestration](../04-multi-agent/orchestration.md)
- Practice: [Research agent](../09-playbooks/research-agent.md)
- The same six parts, rented: [Hosted agents](../10-hosted-agents/index.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)
